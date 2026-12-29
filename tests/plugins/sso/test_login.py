# -*- coding: utf-8 -*-
import json
import os
import shutil
import sys
import tempfile
import time
import unittest

try:
    from unittest import mock
except ImportError:
    import mock

_BUILTINS_MODULE = "__builtin__" if sys.version_info[0] == 2 else "builtins"

from tccli.plugins.sso import login as login_module


def _make_cred_resp():
    """构造 assume_role_with_saml 的模拟返回值。"""
    return {
        "Credentials": {
            "TmpSecretId": "sid",
            "TmpSecretKey": "skey",
            "Token": "tok",
        },
        "ExpiredTime": int(time.time()) + 7200,
    }


_ACCOUNTS = [
    {"Uin": 123, "Name": "a"},
    {"Uin": 456, "Name": "b"},
]
_ROLES = [
    {"RoleConfigurationName": "role-a", "RoleConfigurationId": "rid-a"},
    {"RoleConfigurationName": "role-b", "RoleConfigurationId": "rid-b"},
]


# ---------------------------------------------------------------------------
# TestLoginDuration
# ---------------------------------------------------------------------------

class TestLoginDuration(unittest.TestCase):
    """login.py 单次 duration 参数的解析、校验和传递。"""

    def _run_login(self, args, legacy_duration=None):
        cred_data = {"sso": {"authUrl": "https://example.com"}}
        if legacy_duration is not None:
            cred_data["sso"]["defaultDuration"] = legacy_duration

        login_args = {"uin": "123", "rolename": "rname"}
        login_args.update(args)
        patchers = [
            ("open", mock.patch(_BUILTINS_MODULE + ".open", mock.mock_open(read_data=json.dumps(cred_data)))),
            ("exists", mock.patch.object(login_module.os.path, "exists", return_value=True)),
            ("cred_path", mock.patch.object(
                login_module.sso, "cred_path_of_profile", return_value="/tmp/default.credential")),
            ("get_token", mock.patch.object(
                login_module, "_get_token",
                side_effect=lambda auth_url, state, language, profile: {
                    "State": state, "Token": "login-token", "Site": "ap"
                })),
            ("accounts", mock.patch.object(
                login_module.sso, "list_accounts_for_access_assignment",
                return_value=[{"Uin": 123, "Name": "account"}])),
            ("roles", mock.patch.object(
                login_module.sso, "list_role_configurations_for_account",
                return_value=[{"RoleConfigurationName": "rname", "RoleConfigurationId": "rid"}])),
            ("gen_saml", mock.patch.object(
                login_module.sso, "gen_saml_response", return_value={"SAMLResponse": "saml"})),
            ("verify", mock.patch.object(
                login_module.sso, "verify_login_skey", return_value={"ZoneId": "zone"})),
            ("assume", mock.patch.object(
                login_module.sso, "assume_role_with_saml", return_value=_make_cred_resp())),
            ("save", mock.patch.object(login_module.sso, "save_credential")),
            ("load_cache", mock.patch.object(login_module.sso, "load_session_cache", return_value=None)),
            ("save_cache", mock.patch.object(login_module.sso, "save_session_cache")),
            ("print", mock.patch.object(login_module, "print_message")),
        ]
        mocks = {}
        try:
            for name, patcher in patchers:
                mocks[name] = patcher.start()
            login_module.login(login_args, "default", "zh-CN")
        finally:
            for _, patcher in reversed(patchers):
                patcher.stop()
        return mocks

    def test_cli_duration_is_used_only_for_current_login(self):
        """命令行 duration 传给 STS，但不写入 credential 配置。"""
        mocks = self._run_login({"duration": 34200})
        self.assertEqual(mocks["assume"].call_args[0][4], 34200)
        saved_sso_info = mocks["save"].call_args[0][1]
        self.assertNotIn("defaultDuration", saved_sso_info)

    def test_default_duration_ignores_legacy_persisted_duration(self):
        """未传参数时使用默认值，不读取历史 defaultDuration。"""
        mocks = self._run_login({}, legacy_duration=34200)
        self.assertEqual(mocks["assume"].call_args[0][4], login_module._DURATION_DEFAULT)

    def test_duration_boundaries_are_accepted(self):
        """1800 和 43200 两个边界值均可传给 STS。"""
        for duration in (1800, 43200):
            mocks = self._run_login({"duration": duration})
            self.assertEqual(mocks["assume"].call_args[0][4], duration)

    def test_out_of_range_duration_stops_before_login_flow(self):
        """越界值应在读取凭证、打开浏览器前被拒绝。"""
        for duration in (1799, 43201):
            with mock.patch.object(login_module.sso, "cred_path_of_profile") as cred_path:
                with mock.patch.object(login_module, "_get_token") as get_token:
                    with mock.patch.object(login_module, "print_message") as print_message:
                        login_module.login({"duration": duration}, "default", "zh-CN")
            cred_path.assert_not_called()
            get_token.assert_not_called()
            self.assertIn("duration", print_message.call_args[0][0])


# ---------------------------------------------------------------------------
# TestLoginCredentialReplacement
# ---------------------------------------------------------------------------

class TestLoginCredentialReplacement(unittest.TestCase):
    """SSO 登录失败时保留旧 credential。"""

    def setUp(self):
        self.temp_dir = tempfile.mkdtemp(prefix="tccli_sso_login_test_")
        self.cred_path = os.path.join(self.temp_dir, "default.credential")
        self.old_cred = {
            "type": "cvm-role",
            "secretId": "OLD_ID",
            "sso": {"authUrl": "https://example.com"},
        }
        with open(self.cred_path, "w") as cred_file:
            json.dump(self.old_cred, cred_file)

    def tearDown(self):
        shutil.rmtree(self.temp_dir, ignore_errors=True)

    def test_login_failure_preserves_old_credential(self):
        """SSO 网络登录失败时不保存新凭证，旧 CVM Role 保持不变。"""
        with mock.patch.object(
                login_module.sso, "cred_path_of_profile", return_value=self.cred_path):
            with mock.patch.object(
                    login_module, "_get_token", side_effect=RuntimeError("login failed")):
                with mock.patch.object(login_module.sso, "save_credential") as save_credential:
                    with self.assertRaises(RuntimeError):
                        login_module.login({}, "default", "zh-CN")
        save_credential.assert_not_called()
        with open(self.cred_path, "r") as cred_file:
            self.assertEqual(json.load(cred_file), self.old_cred)


# ---------------------------------------------------------------------------
# TestLoginRememberSelection
# ---------------------------------------------------------------------------

class TestLoginRememberSelection(unittest.TestCase):
    """交互选择时用上次登录的 UIN 和角色作为默认下标。"""

    def _run(self, cred_sso=None, args=None, accounts=None, roles=None, select_returns=None):
        cred_data = {"sso": {"authUrl": "https://example.com"}}
        if cred_sso:
            cred_data["sso"].update(cred_sso)
        if accounts is None:
            accounts = _ACCOUNTS
        if roles is None:
            roles = _ROLES

        if select_returns is None:
            select_patch = mock.patch.object(
                login_module.terminal, "select_from_items", return_value=0)
        else:
            select_patch = mock.patch.object(
                login_module.terminal, "select_from_items", side_effect=select_returns)

        patchers = [
            ("open", mock.patch(
                _BUILTINS_MODULE + ".open", mock.mock_open(read_data=json.dumps(cred_data)))),
            ("exists", mock.patch.object(login_module.os.path, "exists", return_value=True)),
            ("cred_path", mock.patch.object(
                login_module.sso, "cred_path_of_profile", return_value="/tmp/default.credential")),
            ("get_token", mock.patch.object(
                login_module, "_get_token",
                side_effect=lambda auth_url, state, language, profile: {
                    "State": state, "Token": "login-token", "Site": "ap"
                })),
            ("accounts", mock.patch.object(
                login_module.sso, "list_accounts_for_access_assignment", return_value=accounts)),
            ("roles", mock.patch.object(
                login_module.sso, "list_role_configurations_for_account", return_value=roles)),
            ("gen_saml", mock.patch.object(
                login_module.sso, "gen_saml_response", return_value={"SAMLResponse": "saml"})),
            ("verify", mock.patch.object(
                login_module.sso, "verify_login_skey", return_value={"ZoneId": "zone"})),
            ("assume", mock.patch.object(
                login_module.sso, "assume_role_with_saml", return_value=_make_cred_resp())),
            ("save", mock.patch.object(login_module.sso, "save_credential")),
            ("load_cache", mock.patch.object(login_module.sso, "load_session_cache", return_value=None)),
            ("save_cache", mock.patch.object(login_module.sso, "save_session_cache")),
            ("print", mock.patch.object(login_module, "print_message")),
            ("select", select_patch),
        ]
        mocks = {}
        try:
            for name, patcher in patchers:
                mocks[name] = patcher.start()
            login_module.login(args or {}, "default", "zh-CN")
        finally:
            for _, patcher in reversed(patchers):
                patcher.stop()
        return mocks

    def _assert_selector_call(self, call, items, default_idx):
        self.assertEqual(call[0][1], items)
        self.assertEqual(call[0][2], 10)
        self.assertEqual(call[0][3], default_idx)

    def test_interactive_login_focuses_last_uin_and_role(self):
        """凭证里的整数 UIN 和角色名会成为两次选择的默认下标。"""
        mocks = self._run(
            cred_sso={"uin": 456, "roleConfigurationName": "role-b"},
            select_returns=[1, 1])
        calls = mocks["select"].call_args_list
        self.assertEqual(len(calls), 2)
        self._assert_selector_call(calls[0], ["a:123", "b:456"], 1)
        self._assert_selector_call(calls[1], ["role-a", "role-b"], 1)
        saved = mocks["save"].call_args[0][1]
        self.assertEqual(saved["uin"], 456)
        self.assertEqual(saved["roleConfigurationName"], "role-b")

    def test_unknown_last_uin_falls_back_to_first_account_and_role(self):
        """上次 UIN 不在列表中时，账号和角色都从第一项开始。"""
        mocks = self._run(
            cred_sso={"uin": 999, "roleConfigurationName": "role-b"},
            select_returns=[0, 0])
        calls = mocks["select"].call_args_list
        self._assert_selector_call(calls[0], ["a:123", "b:456"], 0)
        self._assert_selector_call(calls[1], ["role-a", "role-b"], 0)

    def test_unknown_last_role_falls_back_to_first_role(self):
        """同一账号下找不到上次角色时，角色选择从第一项开始。"""
        mocks = self._run(
            cred_sso={"uin": 123, "roleConfigurationName": "missing"},
            select_returns=[0, 0])
        calls = mocks["select"].call_args_list
        self._assert_selector_call(calls[0], ["a:123", "b:456"], 0)
        self._assert_selector_call(calls[1], ["role-a", "role-b"], 0)

    def test_role_memory_is_not_applied_to_a_different_account(self):
        """交互切换到其他账号后，不沿用上次账号的角色名。"""
        mocks = self._run(
            cred_sso={"uin": 123, "roleConfigurationName": "role-b"},
            select_returns=[1, 0])
        calls = mocks["select"].call_args_list
        self._assert_selector_call(calls[0], ["a:123", "b:456"], 0)
        self._assert_selector_call(calls[1], ["role-a", "role-b"], 0)
        saved = mocks["save"].call_args[0][1]
        self.assertEqual(saved["uin"], 456)
        self.assertEqual(saved["roleConfigurationName"], "role-a")

    def test_no_history_starts_at_first_item(self):
        """凭证里没有 UIN 和角色时，两次选择的默认下标都是 0。"""
        mocks = self._run(select_returns=[0, 0])
        calls = mocks["select"].call_args_list
        self._assert_selector_call(calls[0], ["a:123", "b:456"], 0)
        self._assert_selector_call(calls[1], ["role-a", "role-b"], 0)

    def test_specified_uin_still_remembers_role_for_that_account(self):
        """传了 uin 且与上次相同、未传 rolename 时，只对角色使用默认下标。"""
        mocks = self._run(
            cred_sso={"uin": 456, "roleConfigurationName": "role-b"},
            args={"uin": "456"},
            select_returns=[1])
        calls = mocks["select"].call_args_list
        self.assertEqual(len(calls), 1)
        self._assert_selector_call(calls[0], ["role-a", "role-b"], 1)

    def test_specified_uin_of_another_account_does_not_reuse_last_role(self):
        """传了与上次不同的 uin 时，角色选择从第一项开始。"""
        mocks = self._run(
            cred_sso={"uin": 456, "roleConfigurationName": "role-b"},
            args={"uin": "123"},
            select_returns=[0])
        calls = mocks["select"].call_args_list
        self.assertEqual(len(calls), 1)
        self._assert_selector_call(calls[0], ["role-a", "role-b"], 0)

    def test_specified_uin_and_role_skip_selector(self):
        """uin 和 rolename 都传入时不进入交互选择。"""
        mocks = self._run(args={"uin": "123", "rolename": "role-a"})
        mocks["select"].assert_not_called()
        saved = mocks["save"].call_args[0][1]
        self.assertEqual(saved["uin"], 123)
        self.assertEqual(saved["roleConfigurationName"], "role-a")


# ---------------------------------------------------------------------------
# TestLoginSessionCacheAndLogout
# ---------------------------------------------------------------------------

class TestLoginSessionCacheAndLogout(unittest.TestCase):
    """共享登录会话缓存复用、TokenExpired 回退及策略 B logout。"""

    def setUp(self):
        self.temp_dir = tempfile.mkdtemp(prefix="tccli_sso_plugin_test_")
        self.tccli_dir = os.path.join(self.temp_dir, ".tccli")
        self.cache_dir = os.path.join(self.tccli_dir, "sso", "cache")
        os.makedirs(self.tccli_dir)
        self.cred_patcher = mock.patch.object(
            login_module.sso, "cred_path_of_profile",
            side_effect=lambda p: os.path.join(self.tccli_dir, p + ".credential"))
        self.cache_patcher = mock.patch.object(
            login_module.sso, "sso_cache_dir", return_value=self.cache_dir)
        self.cred_patcher.start()
        self.cache_patcher.start()

    def tearDown(self):
        self.cache_patcher.stop()
        self.cred_patcher.stop()
        shutil.rmtree(self.temp_dir, ignore_errors=True)

    def _configure_profile(self, profile, auth_url="https://sso.example.com"):
        with open(os.path.join(self.tccli_dir, profile + ".credential"), "w") as f:
            json.dump({"sso": {"authUrl": auth_url}}, f)

    def _run_login_flow(self, profile, args=None, cache_env="1", token_val="tok-1",
                        list_accounts_side_effect=None, select_returns=None):
        env = {"TCCLI_SSO_SESSION_CACHE": cache_env} if cache_env is not None else {}
        patchers = [
            ("browser", mock.patch.object(login_module.webbrowser, "open")),
            ("sleep", mock.patch.object(login_module.time, "sleep")),
            ("check", mock.patch.object(
                login_module.sso, "check_login_state",
                side_effect=lambda st: {"Status": "Finished", "Token": {"State": st, "Token": token_val, "Site": "intl"}})),
            ("verify", mock.patch.object(login_module.sso, "verify_login_skey", return_value={"ZoneId": "z-1"})),
            ("accounts", mock.patch.object(
                login_module.sso, "list_accounts_for_access_assignment",
                side_effect=list_accounts_side_effect,
                return_value=None if list_accounts_side_effect else _ACCOUNTS)),
            ("roles", mock.patch.object(login_module.sso, "list_role_configurations_for_account", return_value=_ROLES)),
            ("saml", mock.patch.object(login_module.sso, "gen_saml_response", return_value={"SAMLResponse": "saml"})),
            ("assume", mock.patch.object(login_module.sso, "assume_role_with_saml", return_value=_make_cred_resp())),
            ("print", mock.patch.object(login_module, "print_message")),
        ]
        if select_returns is not None:
            patchers.append(("select", mock.patch.object(
                login_module.terminal, "select_from_items", side_effect=select_returns)))

        mocks = {}
        with mock.patch.dict(os.environ, env, clear=False):
            if cache_env is None:
                os.environ.pop("TCCLI_SSO_SESSION_CACHE", None)
            try:
                for name, p in patchers:
                    mocks[name] = p.start()
                login_module.login(args or {}, profile, "zh-CN")
            finally:
                for _, p in reversed(patchers):
                    p.stop()
        return mocks

    def test_default_disabled_switch_preserves_legacy_behavior(self):
        """默认未开启开关时，不读写共享缓存，每次走浏览器并内联保存 token。"""
        from tccli.plugins.sso import logout as logout_module

        url = "https://sso.example.com"
        self._configure_profile("p1", url)
        self._configure_profile("p2", url)

        m1 = self._run_login_flow("p1", {"uin": "123", "rolename": "role-a"}, cache_env=None, token_val="tok-legacy")
        m2 = self._run_login_flow("p2", {"uin": "456", "rolename": "role-b"}, cache_env=None, token_val="tok-legacy")
        self.assertEqual(m1["browser"].call_count, 1)
        self.assertEqual(m2["browser"].call_count, 1)
        self.assertIsNone(login_module.sso.load_session_cache(url))

        with open(os.path.join(self.tccli_dir, "p1.credential"), "r") as f:
            p1_cred = json.load(f)
        self.assertEqual(p1_cred["sso"]["token"], "tok-legacy")
        self.assertIn("expiresAt", p1_cred["sso"])

        login_module.sso.save_session_cache(url, "existing", "cn", "z-1", int(time.time()) + 3600)
        with mock.patch.dict(os.environ, {}, clear=False):
            os.environ.pop("TCCLI_SSO_SESSION_CACHE", None)
            logout_module.logout_command_entrypoint({}, {"profile": "p1", "language": "zh-CN"})
        self.assertIsNotNone(login_module.sso.load_session_cache(url))

    def test_second_profile_reuses_cache_without_browser(self):
        """开启开关后，同 authUrl 首次登录写缓存，后续不同 Profile 命中缓存免开浏览器。"""
        self._configure_profile("p1", "https://sso.example.com")
        self._configure_profile("p2", "https://SSO.EXAMPLE.COM/")

        m1 = self._run_login_flow("p1", {"uin": "123", "rolename": "role-a"})
        m2 = self._run_login_flow("p2", {"uin": "456", "rolename": "role-b"})
        self.assertEqual(m1["browser"].call_count, 1)
        self.assertEqual(m1["verify"].call_count, 1)
        self.assertEqual(m2["browser"].call_count, 0)
        self.assertEqual(m2["verify"].call_count, 0)

        with open(os.path.join(self.tccli_dir, "p2.credential"), "r") as f:
            p2_cred = json.load(f)
        self.assertEqual(p2_cred["sso"]["uin"], 456)
        self.assertNotIn("token", p2_cred["sso"])
        self.assertNotIn("expiresAt", p2_cred["sso"])

    def test_cache_hit_without_uin_still_prompts_selector(self):
        """命中缓存但未传 uin/rolename 时，跳过浏览器但保留交互下拉选择。"""
        url = "https://sso.example.com"
        self._configure_profile("p1", url)
        login_module.sso.save_session_cache(url, "cached-tok", "intl", "z-1", int(time.time()) + 3600)

        m = self._run_login_flow("p1", {}, cache_env="true", select_returns=[1, 0])
        m["browser"].assert_not_called()
        self.assertEqual(m["select"].call_count, 2)

    def test_cached_token_expired_on_server_clears_cache_and_raises(self):
        """缓存未到本地过期时间但服务端报 TokenExpired 时，自动清缓存并直接抛错，下次登录可重新弹浏览器。"""
        url = "https://sso.example.com"
        self._configure_profile("p1", url)
        login_module.sso.save_session_cache(url, "stale-tok", "intl", "z-old", int(time.time()) + 3600)

        def fake_accounts(tok, site):
            if tok == "stale-tok":
                raise ValueError(b'{"Error":"FailedOperation.TokenExpired"}')
            return _ACCOUNTS

        with self.assertRaises(ValueError):
            self._run_login_flow("p1", {"uin": "123", "rolename": "role-a"},
                                 token_val="fresh-tok", list_accounts_side_effect=fake_accounts)
        self.assertIsNone(login_module.sso.load_session_cache(url))

        # 坏缓存已清，再次执行 login 正常拉起浏览器重登
        m = self._run_login_flow("p1", {"uin": "123", "rolename": "role-a"},
                                 token_val="fresh-tok", list_accounts_side_effect=fake_accounts)
        m["browser"].assert_called_once()
        self.assertEqual(login_module.sso.load_session_cache(url)["token"], "fresh-tok")

    def test_cached_login_caps_duration_by_remaining_session(self):
        """复用缓存时，STS 临时凭证有效期不超过缓存会话剩余时间。"""
        url = "https://sso.example.com"
        self._configure_profile("p1", url)
        login_module.sso.save_session_cache(url, "cached-tok", "intl", "z-1", int(time.time()) + 3000)

        m = self._run_login_flow("p1", {"uin": "123", "rolename": "role-a", "duration": 7200})
        called_dur = m["assume"].call_args[0][4]
        self.assertLessEqual(called_dur, 3000)
        self.assertGreaterEqual(called_dur, 2990)

    def test_logout_strategy_b_invalidates_cache_and_stops_other_profile_refresh(self):
        """策略 B：p1 logout 删除 p1 凭证与共享缓存，p2 现有临时凭证保留但不再自动刷新。"""
        from tccli.plugins.sso import logout as logout_module

        url = "https://sso.example.com"
        self._configure_profile("p1", url)
        self._configure_profile("p2", url)
        self._run_login_flow("p1", {"uin": "123", "rolename": "role-a"})
        self._run_login_flow("p2", {"uin": "456", "rolename": "role-b"})
        self.assertIsNotNone(login_module.sso.load_session_cache(url))

        with mock.patch.dict(os.environ, {"TCCLI_SSO_SESSION_CACHE": "1"}):
            logout_module.logout_command_entrypoint({}, {"profile": "p1", "language": "zh-CN"})

        self.assertFalse(os.path.exists(os.path.join(self.tccli_dir, "p1.credential")))
        self.assertIsNone(login_module.sso.load_session_cache(url))
        # p2 临时凭证仍存在
        p2_path = os.path.join(self.tccli_dir, "p2.credential")
        self.assertTrue(os.path.exists(p2_path))

        # 模拟 p2 临时凭证临近过期，自动刷新不再触发
        with open(p2_path, "r") as f:
            p2_cred = json.load(f)
        p2_cred["expiresAt"] = int(time.time()) + 10
        with open(p2_path, "w") as f:
            json.dump(p2_cred, f)

        with mock.patch.object(login_module.sso, "gen_saml_response") as gen_saml:
            login_module.sso.maybe_refresh_credential("p2")
        gen_saml.assert_not_called()

    def test_entrypoints_skip_credential_refresh_and_honor_env_profile(self):
        """sso 插件命令通过 _spec 声明跳过前置刷新，并支持 TCCLI_PROFILE 环境变量。"""
        from tccli.plugins import sso as sso_plugin
        from tccli.plugins.sso import configure as configure_module
        from tccli.plugins.sso import logout as logout_module

        for action_name in ("configure", "login", "logout"):
            self.assertTrue(sso_plugin._spec["actions"][action_name].get("skip_credential_refresh"))

        with mock.patch.dict(os.environ, {"TCCLI_PROFILE": "env-prof"}):
            configure_module.configure_command_entrypoint({"url": "https://sso.example.com"}, {})
            self.assertTrue(os.path.exists(os.path.join(self.tccli_dir, "env-prof.credential")))
            logout_module.logout_command_entrypoint({}, {})
            self.assertFalse(os.path.exists(os.path.join(self.tccli_dir, "env-prof.credential")))

    def test_sso_login_command_skips_pre_refresh(self):
        """通过 CLICommand 调用 sso login 不触发前置自动刷新。"""
        from tccli.command import CLICommand
        from tccli.plugins import sso as sso_plugin

        captured = {}

        def fake_login(args, profile, language):
            captured["args"] = args
            captured["profile"] = profile

        sso_plugins = {
            sso_plugin.service_name: {
                sso_plugin.service_version: sso_plugin._spec,
            }
        }
        with mock.patch("tccli.plugin.import_plugins", return_value=sso_plugins), \
            mock.patch.object(login_module, "login", side_effect=fake_login), \
            mock.patch("tccli.credentials.maybe_refresh_credential") as refresh_mock:
            CLICommand()(["sso", "login", "--uin", "123", "--rolename", "role-a"])

        refresh_mock.assert_not_called()
        self.assertEqual(captured["args"]["uin"], "123")
        self.assertEqual(captured["args"]["rolename"], "role-a")


def _run_login_token_reuse(cached, args=None, roles=None, accounts_side_effect=None):
    cred_data = {"type": "sso", "sso": {"authUrl": "https://example.com"}}
    patchers = [
        ("open", mock.patch(
            _BUILTINS_MODULE + ".open", mock.mock_open(read_data=json.dumps(cred_data)))),
        ("exists", mock.patch.object(login_module.os.path, "exists", return_value=True)),
        ("cred_path", mock.patch.object(
            login_module.sso, "cred_path_of_profile", return_value="/tmp/default.credential")),
        ("cached", mock.patch.object(
            login_module.sso, "load_login_token", return_value=cached)),
        ("clear_inline", mock.patch.object(
            login_module.sso, "clear_inline_login_token")),
        ("del_cache", mock.patch.object(
            login_module.sso, "delete_session_cache")),
        ("browser_open", mock.patch.object(login_module.webbrowser, "open")),
        ("sleep", mock.patch.object(login_module.time, "sleep")),
        ("check_state", mock.patch.object(
            login_module.sso, "check_login_state",
            side_effect=lambda state: {
                "Status": "Finished",
                "Token": {"State": state, "Token": "fresh-token", "Site": "ap"},
            })),
        ("accounts", mock.patch.object(
            login_module.sso, "list_accounts_for_access_assignment",
            side_effect=accounts_side_effect, return_value=None if accounts_side_effect else _ACCOUNTS)),
        ("roles", mock.patch.object(
            login_module.sso, "list_role_configurations_for_account", return_value=roles or _ROLES)),
        ("gen_saml", mock.patch.object(
            login_module.sso, "gen_saml_response", return_value={"SAMLResponse": "saml"})),
        ("verify", mock.patch.object(
            login_module.sso, "verify_login_skey", return_value={"ZoneId": "zone"})),
        ("assume", mock.patch.object(
            login_module.sso, "assume_role_with_saml", return_value=_make_cred_resp())),
        ("save", mock.patch.object(login_module.sso, "save_credential")),
        ("print", mock.patch.object(login_module, "print_message")),
    ]
    mocks = {}
    try:
        with mock.patch.dict(os.environ, {"TCCLI_SSO_SESSION_CACHE": "0"}):
            for name, patcher in patchers:
                mocks[name] = patcher.start()
            login_module.login(args or {"uin": "123", "rolename": "role-a"}, "default", "zh-CN")
    finally:
        for _, patcher in reversed(patchers):
            patcher.stop()
    return mocks


# ---------------------------------------------------------------------------
# TestLoginTokenReuse
# ---------------------------------------------------------------------------

class TestLoginTokenReuse(unittest.TestCase):
    """Reuse a cached SSO login token without opening the browser; fall back to browser when absent."""

    def _run(self, cached, args=None, roles=None, accounts_side_effect=None):
        return _run_login_token_reuse(cached, args=args, roles=roles, accounts_side_effect=accounts_side_effect)

    def test_cached_token_skips_browser_login(self):
        cached = {"token": "cached-token", "site": "cn", "expiresAt": time.time() + 3600}
        mocks = self._run(cached)
        mocks["browser_open"].assert_not_called()
        mocks["check_state"].assert_not_called()
        self.assertEqual(mocks["accounts"].call_args[0][0], "cached-token")
        self.assertEqual(mocks["accounts"].call_args[0][1], "cn")
        self.assertEqual(mocks["save"].call_args[0][1]["token"], "cached-token")

    def test_expired_token_falls_back_to_browser_login(self):
        mocks = self._run(None)
        mocks["browser_open"].assert_called_once()
        mocks["check_state"].assert_called_once()
        self.assertEqual(mocks["accounts"].call_args[0][0], "fresh-token")

    def test_cached_login_state_expiry_is_preserved(self):
        expires_at = time.time() + 600
        mocks = self._run({"token": "cached-token", "site": "cn", "expiresAt": expires_at})
        saved_sso_info = mocks["save"].call_args[0][1]
        self.assertEqual(saved_sso_info["expiresAt"], expires_at)

    def test_login_reports_selected_role_id(self):
        mocks = self._run(None, args={"uin": "123", "rolename": "role-a"})
        printed = [c[0][0] for c in mocks["print"].call_args_list]
        self.assertIn("role id: rid-a", printed)

    def test_login_state_expiry_falls_back_to_default(self):
        mocks = self._run(None)
        saved_expires_at = mocks["save"].call_args[0][1]["expiresAt"]
        self.assertLessEqual(saved_expires_at, int(time.time()) + 3600 * 12 + 5)
        self.assertGreaterEqual(saved_expires_at, int(time.time()) + 3600 * 12 - 5)

    def test_revoked_cached_token_clears_inline_token_and_raises(self):
        def raise_expired(token, site):
            raise ValueError(b'{"Error":"FailedOperation.TokenExpired"}')

        cached = {"token": "cached-token", "site": "cn", "expiresAt": time.time() + 3600}
        with mock.patch.object(login_module.sso, "delete_session_cache") as del_cache, \
                mock.patch.object(login_module.sso, "clear_inline_login_token") as clear_inline, \
                mock.patch(_BUILTINS_MODULE + ".open", mock.mock_open(
                    read_data=json.dumps({"type": "sso", "sso": {"authUrl": "https://example.com"}}))), \
                mock.patch.object(login_module.os.path, "exists", return_value=True), \
                mock.patch.object(login_module.sso, "cred_path_of_profile", return_value="/tmp/default.credential"), \
                mock.patch.object(login_module.sso, "load_login_token", return_value=cached), \
                mock.patch.object(login_module.sso, "list_accounts_for_access_assignment", side_effect=raise_expired), \
                mock.patch.object(login_module, "print_message"):
            with self.assertRaises(ValueError):
                login_module.login({"uin": "123", "rolename": "role-a"}, "default", "zh-CN")
            clear_inline.assert_called_once_with("default")
            del_cache.assert_called_once_with("https://example.com")


# ---------------------------------------------------------------------------
# TestLoginSpecifyRoleId
# ---------------------------------------------------------------------------

class TestLoginSpecifyRoleId(unittest.TestCase):
    """--roleid takes precedence over --rolename to disambiguate roles across accounts."""

    def _run(self, args):
        return _run_login_token_reuse(None, args=args)

    def test_role_id_selects_role_without_selector(self):
        mocks = self._run({"uin": "456", "roleid": "rid-b"})
        saved = mocks["save"].call_args[0][1]
        self.assertEqual(saved["roleConfigurationId"], "rid-b")
        self.assertEqual(saved["roleConfigurationName"], "role-b")

    def test_role_id_takes_precedence_over_rolename(self):
        mocks = self._run({"uin": "456", "rolename": "role-a", "roleid": "rid-b"})
        saved = mocks["save"].call_args[0][1]
        self.assertEqual(saved["roleConfigurationId"], "rid-b")

    def test_unknown_role_id_stops_before_saving(self):
        mocks = self._run({"uin": "456", "roleid": "missing"})
        mocks["save"].assert_not_called()
        self.assertIn("missing", mocks["print"].call_args[0][0])


# ---------------------------------------------------------------------------
# TestLoginCliParameterPassing
# ---------------------------------------------------------------------------

def _build_login_command(action_caller):
    from tccli.command import ActionCommand
    from tccli.loaders import Loader
    from tccli.plugins.sso import _spec

    class _SpecLoader(object):
        def get_param_info(self, service, version, action):
            objects = _spec["objects"]
            return Loader()._get_param_info(
                objects["loginRequest"]["members"], objects)

    cmd = ActionCommand(
        service_name="sso",
        version="2024-10-14",
        action_name="login",
        action_model=_spec["actions"]["login"],
        action_caller=action_caller,
    )
    cmd._cli_data = _SpecLoader()
    return cmd


class TestLoginCliParameterPassing(unittest.TestCase):

    def _parse(self, argv):
        import argparse

        captured = {}

        def caller(action_parameters, parsed_globals):
            captured.update(action_parameters)

        caller.skip_credential_refresh = True

        cmd = _build_login_command(caller)
        cmd(argv, argparse.Namespace(profile="default"))
        return captured

    def test_roleid_reaches_action_caller(self):
        params = self._parse(["--uin", "456", "--roleid", "rid-b"])
        self.assertEqual(params, {"uin": "456", "roleid": "rid-b"})

    def test_rolename_still_reaches_action_caller(self):
        params = self._parse(["--uin", "456", "--rolename", "role-a"])
        self.assertEqual(params, {"uin": "456", "rolename": "role-a"})

    def test_roleid_skips_role_selector_end_to_end(self):
        import argparse
        from tccli.command import credentials as command_credentials
        from tccli.plugins.sso import login_command_entrypoint

        cred_data = {"type": "sso", "sso": {"authUrl": "https://example.com"}}
        tmpdir = tempfile.mkdtemp(prefix="tccli_sso_e2e_")
        cred_path = os.path.join(tmpdir, "default.credential")
        with open(cred_path, "w") as f:
            json.dump(cred_data, f)
        patchers = [
            ("refresh", mock.patch.object(command_credentials, "maybe_refresh_credential")),
            ("cred_path", mock.patch.object(
                login_module.sso, "cred_path_of_profile", return_value=cred_path)),
            ("cached", mock.patch.object(
                login_module.sso, "load_login_token",
                return_value={"token": "cached-token", "site": "cn",
                              "expiresAt": time.time() + 3600})),
            ("accounts", mock.patch.object(
                login_module.sso, "list_accounts_for_access_assignment",
                return_value=_ACCOUNTS)),
            ("roles", mock.patch.object(
                login_module.sso, "list_role_configurations_for_account",
                return_value=_ROLES)),
            ("gen_saml", mock.patch.object(
                login_module.sso, "gen_saml_response", return_value={"SAMLResponse": "saml"})),
            ("verify", mock.patch.object(
                login_module.sso, "verify_login_skey", return_value={"ZoneId": "zone"})),
            ("assume", mock.patch.object(
                login_module.sso, "assume_role_with_saml", return_value=_make_cred_resp())),
            ("save", mock.patch.object(login_module.sso, "save_credential")),
            ("print", mock.patch.object(login_module, "print_message")),
            ("select", mock.patch.object(login_module.terminal, "select_from_items")),
        ]
        mocks = {}
        try:
            with mock.patch.dict(os.environ, {"TCCLI_SSO_SESSION_CACHE": "0"}):
                for name, patcher in patchers:
                    mocks[name] = patcher.start()
                cmd = _build_login_command(login_command_entrypoint)
                cmd(["--uin", "456", "--roleid", "rid-b"],
                    argparse.Namespace(profile="default"))
        finally:
            for _, patcher in reversed(patchers):
                patcher.stop()
            shutil.rmtree(tmpdir)

        mocks["select"].assert_not_called()
        saved = mocks["save"].call_args[0][1]
        self.assertEqual(saved["roleConfigurationId"], "rid-b")
        self.assertEqual(saved["roleConfigurationName"], "role-b")


# ---------------------------------------------------------------------------
# TestLoginTraversalEndToEnd
# ---------------------------------------------------------------------------

class TestLoginTraversalEndToEnd(unittest.TestCase):
    """One browser login followed by scripted logins across uin/role without reopening browser."""

    def _run_traversal(self, argv_list):
        import argparse
        from tccli.command import credentials as command_credentials
        from tccli.plugins.sso import login_command_entrypoint

        tmpdir = tempfile.mkdtemp(prefix="tccli_sso_traversal_")
        cred_path = os.path.join(tmpdir, "default.credential")
        with open(cred_path, "w") as f:
            json.dump({"type": "sso", "sso": {"authUrl": "https://example.com"}}, f)

        cred_counter = {"n": 0}

        def fake_assume(*args, **kwargs):
            cred_counter["n"] += 1
            return {
                "Credentials": {
                    "TmpSecretId": "sid-%d" % cred_counter["n"],
                    "TmpSecretKey": "skey-%d" % cred_counter["n"],
                    "Token": "tok-%d" % cred_counter["n"],
                },
                "ExpiredTime": int(time.time()) + 7200,
            }

        patchers = [
            ("refresh", mock.patch.object(command_credentials, "maybe_refresh_credential")),
            ("cred_path", mock.patch.object(
                login_module.sso, "cred_path_of_profile", return_value=cred_path)),
            ("browser_open", mock.patch.object(login_module.webbrowser, "open")),
            ("sleep", mock.patch.object(login_module.time, "sleep")),
            ("check_state", mock.patch.object(
                login_module.sso, "check_login_state",
                side_effect=lambda state: {
                    "Status": "Finished",
                    "Token": {"State": state, "Token": "browser-token", "Site": "cn"},
                })),
            ("accounts", mock.patch.object(
                login_module.sso, "list_accounts_for_access_assignment",
                return_value=[{"Uin": 123, "Name": "a"}, {"Uin": 456, "Name": "b"}])),
            ("roles", mock.patch.object(
                login_module.sso, "list_role_configurations_for_account",
                side_effect=lambda uin, token, site: {
                    123: [
                        {"RoleConfigurationName": "role-a", "RoleConfigurationId": "rid-123a"},
                        {"RoleConfigurationName": "role-b", "RoleConfigurationId": "rid-123b"},
                    ],
                    456: [
                        {"RoleConfigurationName": "role-a", "RoleConfigurationId": "rid-456a"},
                    ],
                }[uin])),
            ("gen_saml", mock.patch.object(
                login_module.sso, "gen_saml_response", return_value={"SAMLResponse": "saml"})),
            ("verify", mock.patch.object(
                login_module.sso, "verify_login_skey",
                return_value={"ZoneId": "zone"})),
            ("assume", mock.patch.object(
                login_module.sso, "assume_role_with_saml", side_effect=fake_assume)),
            ("print", mock.patch.object(login_module, "print_message")),
            ("select", mock.patch.object(login_module.terminal, "select_from_items")),
        ]
        mocks = {}
        snapshots = []
        try:
            with mock.patch.dict(os.environ, {"TCCLI_SSO_SESSION_CACHE": "0"}):
                for name, patcher in patchers:
                    mocks[name] = patcher.start()
                for argv in argv_list:
                    cmd = _build_login_command(login_command_entrypoint)
                    cmd(argv, argparse.Namespace(language="zh-CN", profile="default"))
                    with open(cred_path) as f:
                        snapshots.append(json.load(f))
        finally:
            for _, patcher in reversed(patchers):
                patcher.stop()
            shutil.rmtree(tmpdir)
        return mocks, snapshots

    def test_traversal_overwrites_credential_and_reuses_session(self):
        mocks, creds = self._run_traversal([
            ["--uin", "123", "--rolename", "role-a"],
            ["--uin", "456", "--rolename", "role-a"],
            ["--uin", "123", "--rolename", "role-a", "--roleid", "rid-123b"],
        ])

        self.assertEqual([c["sso"]["uin"] for c in creds], [123, 456, 123])
        self.assertEqual(
            [c["sso"]["roleConfigurationId"] for c in creds],
            ["rid-123a", "rid-456a", "rid-123b"])
        self.assertEqual([c["secretId"] for c in creds], ["sid-1", "sid-2", "sid-3"])
        self.assertEqual([c["sso"]["token"] for c in creds], ["browser-token"] * 3)
        mocks["browser_open"].assert_called_once()
        mocks["check_state"].assert_called_once()
        mocks["select"].assert_not_called()


if __name__ == "__main__":
    unittest.main()
