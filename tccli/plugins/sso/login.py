# coding: utf-8
import json
import os.path
import random
import string
import sys
import time
import uuid
import webbrowser

from six.moves.urllib.parse import urlencode

from tccli import sso
from tccli.plugins.sso import texts, terminal, configs
from tccli.plugins.sso.texts import get as _

_DURATION_MIN = 1800
_DURATION_MAX = 43200
_DURATION_DEFAULT = 7200
_SSO_SESSION_DEFAULT_DUR = 3600 * 12



def print_message(msg):
    print(msg)
    sys.stdout.flush()


def login_command_entrypoint(args, parsed_globals):
    language = parsed_globals.get("language")
    if not language:
        language = configs.DEFAULT_LANG
    texts.set_lang(language)

    profile = sso.resolve_profile_name(parsed_globals)

    login(args, profile, language)


def login(args, profile, language):
    duration = args.get("duration", _DURATION_DEFAULT)
    if not (_DURATION_MIN <= duration <= _DURATION_MAX):
        print_message(_("invalid_duration") % duration)
        return

    cred_path = sso.cred_path_of_profile(profile)
    auth_url = ""
    last_uin = ""
    last_role = ""
    if os.path.exists(cred_path):
        with open(cred_path, "r") as cred_file:
            cred_data = json.load(cred_file)
            sso_data = cred_data.get("sso", {})
            auth_url = sso_data.get("authUrl", "")
            last_uin = str(sso_data.get("uin", ""))
            last_role = sso_data.get("roleConfigurationName", "")

    if not auth_url:
        profile_opt = ""
        if profile != "default":
            profile_opt = "--profile %s " % profile
        print_message(_("auth_url_not_configured") % profile_opt)
        return

    characters = string.ascii_letters + string.digits
    state = ''.join(random.choice(characters) for x in range(32))

    token = _get_token(auth_url, state, language)

    if token["State"] != state:
        raise ValueError("invalid state %s" % token["State"])

    print_message("")

    from_cache = "FromCache" in token and bool(token["FromCache"])
    login_token = token["Token"]
    site = token["Site"]
    try:
        accounts = sso.list_accounts_for_access_assignment(login_token, site)
    except Exception as e:
        if from_cache and sso.is_token_expired_error(e):
            sso.delete_session_cache(auth_url)
            print_message(_("cached_session_expired"))
        raise

    if not accounts:
        print_message(_("no_account"))
        return

    specified_uin = args.get("uin", "")
    if specified_uin:
        account = next((x for x in accounts if str(x["Uin"]) == specified_uin), None)
        if not account:
            print_message(_("specified_uin_not_found") % (specified_uin, ",".join(str(x["Uin"]) for x in accounts)))
            return
    else:
        default_idx = next((i for i, x in enumerate(accounts) if str(x["Uin"]) == last_uin), 0)
        idx = terminal.select_from_items(
            _("account_select_prompt"), ["%s:%s" % (x["Name"], x["Uin"]) for x in accounts], 10, default_idx)
        account = accounts[idx]

    print_message("uin: %s" % account["Uin"])
    print_message("username: %s" % account["Name"])

    roles = sso.list_role_configurations_for_account(account["Uin"], login_token, site)
    if not roles:
        print_message(_("no_role"))
        return

    specified_role = args.get("rolename", "")
    if specified_role:
        role = next((x for x in roles if x["RoleConfigurationName"] == specified_role), None)
        if not role:
            print_message(
                _("specified_role_not_found") % (specified_role, ",".join(x["RoleConfigurationName"] for x in roles)))
            return
    else:
        default_idx = 0
        if str(account["Uin"]) == last_uin:
            default_idx = next((i for i, x in enumerate(roles) if x["RoleConfigurationName"] == last_role), 0)
        idx = terminal.select_from_items(
            _("role_select_prompt"), [x["RoleConfigurationName"] for x in roles], 10, default_idx)
        role = roles[idx]

    print_message("role: %s" % role["RoleConfigurationName"])

    saml_resp = sso.gen_saml_response(
        login_token, "RoleSAML", account["Uin"], "", role["RoleConfigurationId"], site)

    cache_enabled = sso.is_session_cache_enabled()
    if from_cache:
        zone_id = token["ZoneId"]
        sso_expires = token["ExpiresAt"]
        duration = min(duration, max(sso._SKEY_REFRESH_SAFE_DUR, int(sso_expires - time.time())))
    else:
        zone_id = sso.verify_login_skey(login_token, site)["ZoneId"]
        sso_expires = int(time.time()) + _SSO_SESSION_DEFAULT_DUR
        if cache_enabled:
            sso.save_session_cache(auth_url, login_token, site, zone_id, sso_expires)

    role_arn = "qcs::cam::uin/%s:roleName/TencentCloudSSO-%s" % (account["Uin"], role["RoleConfigurationName"])
    principal_arn = "qcs::cam::uin/%s:saml-provider/TencentReservedSSO-%s" % (account["Uin"], zone_id)
    cred = sso.assume_role_with_saml(
        saml_resp["SAMLResponse"], principal_arn, role_arn, "ses-%s" % uuid.uuid4(), duration, site)

    sso_info = {
        "uin": account["Uin"],
        "roleConfigurationId": role["RoleConfigurationId"],
        "roleConfigurationName": role["RoleConfigurationName"],
        "zoneId": zone_id,
        "site": site,
        "authUrl": auth_url,
    }
    if not cache_enabled:
        sso_info["token"] = login_token
        sso_info["expiresAt"] = sso_expires
    sso.save_credential(cred, sso_info, profile)

    print_message(_("login_success") % sso.cred_path_of_profile(profile))


def _get_token(auth_url, state, language):
    """获取 SSO LoginToken；开启缓存开关且命中有效缓存时直接返回，否则打开浏览器认证并轮询。"""
    if sso.is_session_cache_enabled():
        cache = sso.load_session_cache(auth_url)
        if cache and int(cache["expiresAt"] - time.time()) >= sso._SKEY_REFRESH_SAFE_DUR:
            print_message(_("using_cached_session"))
            return {
                "State": state,
                "Token": cache["token"],
                "Site": cache["site"],
                "ZoneId": cache["zoneId"],
                "ExpiresAt": cache["expiresAt"],
                "FromCache": True,
            }

    cli_params = {
        "lang": language,
        "site": configs.SITE,
        "state": state,
    }
    cli_query = urlencode(cli_params)
    cli_url = configs.CLI_URL + "?" + cli_query
    url_params = {
        "loginType": "tccli",
        "callback": cli_url,
        "state": state,
    }
    url_query = urlencode(url_params)
    auth_url = auth_url + "?" + url_query

    print_message(_("try_login_with_url"))
    print_message("")
    print_message(auth_url)

    webbrowser.open(auth_url)

    while True:
        time.sleep(1)

        login_state = sso.check_login_state(state)
        if "Error" in login_state:
            raise ValueError(login_state["Error"])

        if login_state["Status"] == "NotFound":
            continue

        if login_state["Status"] == "Finished":
            return login_state["Token"]

        raise ValueError("invalid resp: %s" % login_state)
