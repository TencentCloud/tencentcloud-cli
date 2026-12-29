# -*- coding: utf-8 -*-
import hashlib
import json
import sys
import os
import time
import uuid

import requests
from six.moves.urllib.parse import urlparse, urlunparse

import tccli.options_define as options_define
from tccli.utils import Utils

_API_ENDPOINT = "https://cli.cloud.tencent.com"
_CRED_REFRESH_SAFE_DUR = 60 * 5
_CRED_DEFAULT_DUR = 7200
_SKEY_REFRESH_SAFE_DUR = 60 * 5  # SSO 登录会话最短有效剩余时长，低于此值需重新登录
_TOKEN_EXPIRED_MARKER = "TokenExpired"
_TRUTHY_ENV_VALUES = ("1", "true", "yes", "on")


def is_session_cache_enabled():
    """检查是否开启 SSO 共享会话缓存模式（默认关闭，通过 TCCLI_SSO_SESSION_CACHE=1/true 开启）。"""
    return os.environ.get(options_define.ENV_SSO_SESSION_CACHE, "").strip().lower() in _TRUTHY_ENV_VALUES


def resolve_profile_name(parsed_globals):
    """按 --profile > TCCLI_PROFILE 环境变量 > default 解析当前 Profile 名称。"""
    profile = parsed_globals["profile"] if (parsed_globals and "profile" in parsed_globals) else None
    return profile or os.environ.get(options_define.ENV_PROFILE) or "default"


def normalize_auth_url(auth_url):
    """归一化 authUrl（协议/域名小写、去末尾斜杠），避免等价 URL 重复缓存。"""
    raw = (auth_url or "").strip()
    parsed = urlparse(raw)
    if not parsed.scheme or not parsed.netloc:
        return raw.rstrip("/")
    return urlunparse((parsed.scheme.lower(), parsed.netloc.lower(), parsed.path.rstrip("/"),
                       parsed.params, parsed.query, ""))


def sso_cache_dir():
    return os.path.join(os.path.expanduser("~"), ".tccli", "sso", "cache")


def session_cache_path(auth_url):
    """根据归一化 authUrl 的 SHA-1 返回共享会话缓存路径。"""
    digest = hashlib.sha1(normalize_auth_url(auth_url).encode("utf-8")).hexdigest()
    return os.path.join(sso_cache_dir(), digest + ".json")


def load_session_cache(auth_url):
    """读取共享登录态缓存；缺失、损坏或字段不完整时返回 None。"""
    if not auth_url:
        return None
    cache_path = session_cache_path(auth_url)
    if not os.path.exists(cache_path):
        return None
    try:
        with open(cache_path, "r") as cache_file:
            data = json.load(cache_file)
    except Exception:
        return None
    if (isinstance(data, dict)
            and all(k in data and data[k] for k in ("token", "site", "zoneId", "expiresAt"))
            and isinstance(data["expiresAt"], (int, float))):
        return data
    return None


def save_session_cache(auth_url, token, site, zone_id, expires_at):
    """原子保存组织级共享登录态，供同 authUrl 的多 Profile 复用。"""
    cache_path = session_cache_path(auth_url)
    Utils.dump_json_msg(cache_path, {
        "authUrl": normalize_auth_url(auth_url),
        "site": site,
        "zoneId": zone_id,
        "token": token,
        "expiresAt": expires_at,
    })
    return cache_path


def delete_session_cache(auth_url):
    """删除 authUrl 对应的共享缓存文件；删除成功返回 True。"""
    if not auth_url:
        return False
    cache_path = session_cache_path(auth_url)
    if os.path.exists(cache_path):
        os.remove(cache_path)
        return True
    return False


def is_token_expired_error(exc):
    """判断异常是否为服务端返回的 LoginToken 过期错误。"""
    return exc is not None and _TOKEN_EXPIRED_MARKER in ("%r" % (getattr(exc, "args", None) or (exc,),))


def maybe_refresh_credential(profile):
    """检查并自动刷新临近过期的 SSO 临时凭证（有内联 token 走老模式，无内联 token 走共享缓存）。"""
    cred_path = cred_path_of_profile(profile)
    try:
        with open(cred_path, "r") as cred_file:
            cred = json.load(cred_file)
    except IOError:
        # file not found, don't check
        return

    if cred.get("type") != "sso":
        return

    using_cache, auth_url = False, ""
    try:
        now = time.time()
        if cred["expiresAt"] - now > _CRED_REFRESH_SAFE_DUR:
            return

        sso_info = cred["sso"]
        site = sso_info["site"]
        auth_url = sso_info["authUrl"]
        using_cache = "token" not in sso_info or not sso_info["token"]
        if using_cache:
            cache = load_session_cache(auth_url)
            if not cache:
                return
            token, sso_expires = cache["token"], cache["expiresAt"]
        else:
            token, sso_expires = sso_info["token"], sso_info["expiresAt"]

        sso_remaining = int(sso_expires - time.time())
        if sso_remaining < _SKEY_REFRESH_SAFE_DUR:
            # sso can't issue a credential with the minimum duration, re-login is required
            return

        saml_resp = gen_saml_response(
            token, "RoleSAML", sso_info["uin"], "", sso_info["roleConfigurationId"], site
        )

        role_arn = "qcs::cam::uin/%s:roleName/TencentCloudSSO-%s" % (sso_info["uin"], sso_info["roleConfigurationName"])
        principal_arn = "qcs::cam::uin/%s:saml-provider/TencentReservedSSO-%s" % (sso_info["uin"], sso_info["zoneId"])
        refresh_dur = min(_CRED_DEFAULT_DUR, sso_remaining)
        new_cred = assume_role_with_saml(
            saml_resp["SAMLResponse"], principal_arn, role_arn, "ses-%s" % uuid.uuid4(), refresh_dur, site)
        save_credential(new_cred, sso_info, profile)

    except KeyError as e:
        sys.stderr.write("failed to refresh credential, your credential file(%s) is corrupted, %s\n" % (cred_path, e))

    except Exception as e:
        if using_cache and is_token_expired_error(e):
            delete_session_cache(auth_url)
        sys.stderr.write("failed to refresh credential, %s\n" % e)


def verify_login_skey(token, site):
    api_endpoint = _API_ENDPOINT + "/api/org/verify_login_skey"

    body = {
        "TraceId": str(uuid.uuid4()),
        "Site": site,
        "LoginSkey": token,
    }
    http_response = requests.post(api_endpoint, json=body)
    try:
        resp = http_response.json()
        if "Error" in resp:
            raise ValueError(http_response.content)
        return resp
    except Exception:
        sys.stderr.write("%s\n" % http_response.content)
        raise


def list_accounts_for_access_assignment(token, site):
    api_endpoint = _API_ENDPOINT + "/api/org/list_accounts_for_access_assignment"
    page_num = 1
    page_size = 20

    accounts = []
    while True:
        body = {
            "TraceId": str(uuid.uuid4()),
            "Site": site,
            "LoginToken": token,
            "PageNum": page_num,
            "PageSize": page_size,
        }
        http_response = requests.post(api_endpoint, json=body)
        resp = http_response.json()
        if "Error" in resp:
            raise ValueError(http_response.content)

        try:
            accounts.extend(resp.get("Accounts", []))
            if resp["TotalCounts"] <= len(accounts):
                break

            page_num += 1
        except Exception:
            sys.stderr.write("%s\n" % http_response.content)
            raise

    return accounts


def list_role_configurations_for_account(uin, token, site):
    api_endpoint = _API_ENDPOINT + "/api/org/list_role_configurations_for_account"
    page_size = 20

    configs = []
    next_token = ""
    while True:
        body = {
            "TraceId": str(uuid.uuid4()),
            "Site": site,
            "TargetUin": uin,
            "LoginToken": token,
            "MaxResults": page_size,
            "NextToken": next_token,
        }
        http_response = requests.post(api_endpoint, json=body)
        try:
            resp = http_response.json()

            if "Error" in resp:
                raise ValueError(http_response.content)

            configs.extend(resp.get("RoleConfigurationsForAccount", []))
            if not resp["IsTruncated"]:
                break

            next_token = resp["NextToken"]
        except Exception:
            sys.stderr.write("%s\n" % http_response.content)
            raise

    return configs


def gen_saml_response(token, login_type, uin, user_id, conf_id, site):
    api_endpoint = _API_ENDPOINT + "/api/org/gen_saml_response"

    body = {
        "TraceId": str(uuid.uuid4()),
        "Site": site,
        "LoginToken": token,
        "LoginType": login_type,
        "TargetUin": uin,
        "UserId": user_id,
        "RoleConfigurationId": conf_id,
    }
    http_response = requests.post(api_endpoint, json=body)
    try:
        resp = http_response.json()
        if "Error" in resp:
            raise ValueError(http_response.content)

        return resp
    except Exception:
        sys.stderr.write("%s\n" % http_response.content)
        raise


def assume_role_with_saml(saml_assertion, principal_arn, role_arn, role_ses_name, dur, site):
    api_endpoint = _API_ENDPOINT + "/api/sts/assume_role_with_saml"

    body = {
        "TraceId": str(uuid.uuid4()),
        "Site": site,
        "SAMLAssertion": saml_assertion,
        "PrincipalArn": principal_arn,
        "RoleArn": role_arn,
        "RoleSessionName": role_ses_name,
        "DurationSeconds": dur,
    }
    http_response = requests.post(api_endpoint, json=body)
    try:
        resp = http_response.json()
        if "Error" in resp:
            raise ValueError(http_response.content)
        return resp
    except Exception:
        sys.stderr.write("%s\n" % http_response.content)
        raise


def save_credential(cred, sso_info, profile):
    """原子保存 Profile 的 STS 临时凭证与 SSO 元数据；共享缓存模式下不包含内联 token/expiresAt。"""
    cred_path = cred_path_of_profile(profile)

    cred = {
        "type": "sso",
        "secretId": cred["Credentials"]["TmpSecretId"],
        "secretKey": cred["Credentials"]["TmpSecretKey"],
        "token": cred["Credentials"]["Token"],
        "expiresAt": cred["ExpiredTime"],
        "sso": {
            "uin": sso_info["uin"],
            "roleConfigurationId": sso_info["roleConfigurationId"],
            "roleConfigurationName": sso_info["roleConfigurationName"],
            "zoneId": sso_info["zoneId"],
            "site": sso_info["site"],
            "authUrl": sso_info["authUrl"],
        },
    }
    if "token" in sso_info and sso_info["token"]:
        cred["sso"]["token"] = sso_info["token"]
        cred["sso"]["expiresAt"] = sso_info["expiresAt"]
    Utils.dump_json_msg(cred_path, cred)


def cred_path_of_profile(profile):
    return os.path.join(os.path.expanduser("~"), ".tccli", profile + ".credential")


def load_login_token(profile):
    """读取凭证内联或共享缓存中的 SSO 登录态，仍可用时返回 dict(token/site/zoneId/expiresAt)，否则返回 None。"""
    cred_path = cred_path_of_profile(profile)
    try:
        with open(cred_path, "r") as cred_file:
            cred = json.load(cred_file)
    except (IOError, OSError, ValueError):
        return None

    if not isinstance(cred, dict) or cred.get("type") != "sso":
        return None

    sso_info = cred.get("sso") or {}
    site = sso_info.get("site", "")
    auth_url = sso_info.get("authUrl", "")
    token = sso_info.get("token")
    expires_at = sso_info.get("expiresAt") or 0
    zone_id = sso_info.get("zoneId", "")

    if not token and auth_url:
        cache = load_session_cache(auth_url)
        if cache:
            token = cache["token"]
            expires_at = cache["expiresAt"]
            site = site or cache.get("site", "")
            zone_id = zone_id or cache.get("zoneId", "")

    if not token or not site:
        return None

    try:
        remaining = float(expires_at) - time.time()
    except (TypeError, ValueError):
        return None
    if remaining < _SKEY_REFRESH_SAFE_DUR:
        return None

    return {"token": token, "site": site, "zoneId": zone_id, "expiresAt": expires_at}


def clear_inline_login_token(profile):
    """清除凭证文件中内联的 SSO 登录态（不影响 STS 密钥字段与共享缓存文件）。"""
    cred_path = cred_path_of_profile(profile)
    try:
        with open(cred_path, "r") as cred_file:
            cred = json.load(cred_file)
    except (IOError, OSError, ValueError):
        return

    if not isinstance(cred, dict) or cred.get("type") != "sso":
        return
    sso_info = cred.get("sso") or {}
    if "token" not in sso_info and "expiresAt" not in sso_info:
        return
    sso_info.pop("token", None)
    sso_info.pop("expiresAt", None)
    cred["sso"] = sso_info
    Utils.dump_json_msg(cred_path, cred)


def check_login_state(state):
    api_endpoint = _API_ENDPOINT + "/api/sso/check_login_state"

    body = {
        "TraceId": str(uuid.uuid4()),
        "State": state,
    }
    http_response = requests.post(api_endpoint, json=body)
    try:
        return http_response.json()
    except Exception:
        sys.stderr.write("%s\n" % http_response.content)
        raise
