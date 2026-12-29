# coding: utf-8
import json
import os

from tccli import sso
from tccli.plugins.sso import texts, configs


def logout_command_entrypoint(args, parsed_globals):
    """登出当前 Profile 并清除对应 authUrl 的共享会话缓存（其他 Profile 现有临时密钥不受影响，但不再自动刷新）。"""
    language = parsed_globals.get("language")
    if not language:
        language = configs.DEFAULT_LANG
    texts.set_lang(language)

    profile = sso.resolve_profile_name(parsed_globals)

    cred_path = sso.cred_path_of_profile(profile)
    auth_url, is_cache_cred = "", False
    if os.path.exists(cred_path):
        try:
            with open(cred_path, "r") as cred_file:
                cred_data = json.load(cred_file)
            auth_url = cred_data["sso"]["authUrl"]
            is_cache_cred = cred_data["type"] == "sso" and "token" not in cred_data["sso"]
        except Exception:
            pass
        os.remove(cred_path)

    print(texts.get("logout_success") % cred_path)
    if (sso.is_session_cache_enabled() or is_cache_cred) and sso.delete_session_cache(auth_url):
        print(texts.get("logout_cache_cleared"))
