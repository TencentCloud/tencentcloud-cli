# encoding: utf-8
from tccli.plugins.sso import configs

_lang = configs.DEFAULT_LANG

texts = {
    "zh-CN": {
        "invalid_auth_url": "输入的 url 不合法: %s",
        "auth_url_not_configured": "尚未配置 sso url, 使用 `tccli sso configure %s--url https://your-login-domain.com` 来进行配置",
        "configure_succeed": "url 已配置为 '%s', 接下来可以使用 `tccli sso login` 进行登陆",
        "invalid_duration": "duration 需在 1800~43200 秒（30min~12h）之间, 当前值: %s",
        "try_login_with_url": "在浏览器中转到以下链接, 并根据提示完成登录:",
        "account_select_prompt": "登录成功, 请选择您的用户: ",
        "role_select_prompt": "请选择您的角色: ",
        "login_success": "登录成功, 密钥凭证已被写入: %s",
        "logout_success": "登出成功, 密钥凭证已被删除: %s",
        "no_account": "未找到成员账号, 请确认是否同步过 CAM 角色",
        "no_role": "当前成员账号不存在授权角色",
        "specified_uin_not_found": "未找到指定的 uin，uin=%s，all=[%s]",
        "specified_role_not_found": "未找到指定的 role, role=%s, all=[%s]",
        "using_cached_session": "检测到有效的本地 SSO 登录会话缓存，跳过浏览器登录",
        "cached_session_expired": "本地 SSO 登录会话缓存已失效并已清除，请重新执行 tccli sso login 登录",
        "logout_cache_cleared": "共享 SSO 登录会话缓存已清除，关联 Profile 的现有临时凭证在过期后将不再自动刷新",
        "list_no_account": "当前登录态下未找到成员账号, 请确认是否已经完成 CIC 账号同步",
        "invalid_uin": "无效的 uin: %s, 应为纯数字",
        "uin_required_when_not_terminal": "stdin 不是终端时无法交互选择账号, 请通过 --uin 指定",
        "list_login_expired": "登录态已失效, 请重新执行 tccli sso login 完成浏览器登录",
        "login_token_valid": "复用当前登录态, 无需重新浏览器登录 (剩余有效期约 %d 分钟)",
    },
    "en-US": {
        "invalid_auth_url": "The entered url is invalid: %s",
        "auth_url_not_configured": "sso url is not configured yet, use `tccli sso configure %s--url https://your-login-domain.com` to configure",
        "configure_succeed": "The url has been configured as '%s', use `tccli sso login` to log in",
        "invalid_duration": "duration must be between 1800 and 43200 seconds (30min~12h), current value: %s",
        "try_login_with_url": "Go to the following link in your browser, and complete the sign-in prompts:",
        "account_select_prompt": "Login succeed, choose your account: ",
        "role_select_prompt": "choose your role: ",
        "login_success": "Login succeed, credential has been written to %s",
        "logout_success": "Logout succeed, credential has been removed: %s",
        "no_account": "no account found, please confirm the account is synchronized",
        "no_role": "no role found in current account",
        "specified_uin_not_found": "Specified uin not found, uin=%s, all=[%s]",
        "specified_role_not_found": "Specified role not found, role=%s, all=[%s]",
        "using_cached_session": "Using cached SSO login session, skipping browser sign-in",
        "cached_session_expired": "Cached SSO login session has expired and been cleared, please run `tccli sso login` again",
        "logout_cache_cleared": "Shared SSO login session cache cleared; existing temporary credentials of other profiles will no longer auto-refresh after expiration",
        "list_no_account": "no account found under current login state, please check whether the CIC accounts are synchronized",
        "invalid_uin": "invalid uin: %s, expected digits only",
        "uin_required_when_not_terminal": "cannot pick an account interactively when stdin is not a terminal, pass --uin instead",
        "list_login_expired": "login state expired, run tccli sso login to sign in with browser again",
        "login_token_valid": "reusing current login state, no browser sign-in required (about %d minutes left)",
    }
}


def set_lang(lang):
    global _lang
    _lang = lang


def get(key):
    return texts[_lang][key]
