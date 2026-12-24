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
# TestLoginTokenReuse
# ---------------------------------------------------------------------------

class TestLoginTokenReuse(unittest.TestCase):
    """已缓存的 SSO 登录态未过期时，login 直接复用，不再打开浏览器。"""

    def _run(self, cached, args=None, roles=None):
        cred_data = {"sso": {"authUrl": "https://example.com"}}
        patchers = [
            ("open", mock.patch(
                _BUILTINS_MODULE + ".open", mock.mock_open(read_data=json.dumps(cred_data)))),
            ("exists", mock.patch.object(login_module.os.path, "exists", return_value=True)),
            ("cred_path", mock.patch.object(
                login_module.sso, "cred_path_of_profile", return_value="/tmp/default.credential")),
            ("cached", mock.patch.object(
                login_module.sso, "load_login_token", return_value=cached)),
            ("browser_open", mock.patch.object(login_module.webbrowser, "open")),
            ("sleep", mock.patch.object(login_module.time, "sleep")),
            ("check_state", mock.patch.object(
                login_module.sso, "check_login_state",
                side_effect=lambda state: {
                    "Status": "Finished",
                    "Token": {"State": state, "Token": "fresh-token", "Site": "ap"},
                })),
            ("accounts", mock.patch.object(
                login_module.sso, "list_accounts_for_access_assignment", return_value=_ACCOUNTS)),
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
            for name, patcher in patchers:
                mocks[name] = patcher.start()
            login_module.login(args or {"uin": "123", "rolename": "role-a"}, "default", "zh-CN")
        finally:
            for _, patcher in reversed(patchers):
                patcher.stop()
        return mocks

    def test_cached_token_skips_browser_login(self):
        """有可用登录态时不打开浏览器，用缓存的 token 换取凭证。"""
        cached = {"token": "cached-token", "site": "cn", "expiresAt": time.time() + 3600}
        mocks = self._run(cached)
        mocks["browser_open"].assert_not_called()
        mocks["check_state"].assert_not_called()
        self.assertEqual(mocks["accounts"].call_args[0][0], "cached-token")
        self.assertEqual(mocks["accounts"].call_args[0][1], "cn")
        self.assertEqual(mocks["save"].call_args[0][3], "cached-token")

    def test_expired_token_falls_back_to_browser_login(self):
        """没有可用登录态时仍走浏览器登录，与原有行为一致。"""
        mocks = self._run(None)
        mocks["browser_open"].assert_called_once()
        mocks["check_state"].assert_called_once()
        self.assertEqual(mocks["save"].call_args[0][3], "fresh-token")

    def test_cached_login_state_expiry_is_preserved(self):
        """复用登录态时保留其原始过期时间，避免每次登录都刷新成 12 小时。"""
        expires_at = time.time() + 600
        mocks = self._run({"token": "cached-token", "site": "cn", "expiresAt": expires_at})
        saved_sso_info = mocks["save"].call_args[0][1]
        self.assertEqual(saved_sso_info["expiresAt"], expires_at)

    def test_login_reports_selected_role_id(self):
        """登录成功后打印选中的 role id, 便于直接拿去 sso list-role --uin 或 --roleid。"""
        mocks = self._run(None, args={"uin": "123", "rolename": "role-a"})
        printed = [c[0][0] for c in mocks["print"].call_args_list]
        self.assertIn("role id: rid-a", printed)

    def test_login_state_expiry_falls_back_to_default(self):
        """服务端没给有效期时按 _SESSION_FALLBACK_DUR 兜底。"""
        mocks = self._run(None)
        saved_expires_at = mocks["save"].call_args[0][1]["expiresAt"]
        self.assertLessEqual(saved_expires_at, int(time.time()) + 3600 * 12 + 5)
        self.assertGreaterEqual(saved_expires_at, int(time.time()) + 3600 * 12 - 5)


# ---------------------------------------------------------------------------
# TestLoginSpecifyRoleId
# ---------------------------------------------------------------------------

class TestLoginSpecifyRoleId(unittest.TestCase):
    """--roleid 优先于 --rolename，用于区分不同 uin 下同名的角色配置。"""

    def _run(self, args):
        mocks = TestLoginTokenReuse()._run(None, args=args)
        return mocks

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
# TestLoginCliParameterPassing（端到端参数解析）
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
    """走真实 ActionCommand 解析链路，确保命令行参数能传到 login()。"""

    def _build_command(self, action_caller):
        return _build_login_command(action_caller)

    def _parse(self, argv):
        import argparse

        captured = {}

        def caller(action_parameters, parsed_globals):
            captured.update(action_parameters)

        caller.skip_credential_refresh = True

        cmd = self._build_command(caller)
        cmd(argv, argparse.Namespace(profile="default"))
        return captured

    def test_roleid_reaches_action_caller(self):
        params = self._parse(["--uin", "456", "--roleid", "rid-b"])
        self.assertEqual(params, {"uin": "456", "roleid": "rid-b"})

    def test_rolename_still_reaches_action_caller(self):
        params = self._parse(["--uin", "456", "--rolename", "role-a"])
        self.assertEqual(params, {"uin": "456", "rolename": "role-a"})

    def test_roleid_skips_role_selector_end_to_end(self):
        """真实解析 + 真实 login()，外部 SSO 调用全部 mock，验证 --roleid 不弹交互。"""
        import argparse
        from tccli.command import credentials as command_credentials
        from tccli.plugins.sso import login_command_entrypoint

        cred_data = {"sso": {"authUrl": "https://example.com"}}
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
            for name, patcher in patchers:
                mocks[name] = patcher.start()
            cmd = self._build_command(login_command_entrypoint)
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
# TestLoginTraversalEndToEnd（遍历登录全链路）
# ---------------------------------------------------------------------------

class TestLoginTraversalEndToEnd(unittest.TestCase):
    """一次浏览器登录后，循环调用 sso login --uin/--role/--roleid 覆盖凭证文件。"""

    def _run_traversal(self, argv_list):
        import argparse
        from tccli.command import credentials as command_credentials
        from tccli.plugins.sso import login_command_entrypoint

        tmpdir = tempfile.mkdtemp(prefix="tccli_sso_traversal_")
        cred_path = os.path.join(tmpdir, "default.credential")
        with open(cred_path, "w") as f:
            json.dump({"sso": {"authUrl": "https://example.com"}}, f)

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
                return_value={"ZoneId": "zone", "ExpiresAt": int(time.time()) + 3600})),
            ("assume", mock.patch.object(
                login_module.sso, "assume_role_with_saml", side_effect=fake_assume)),
            ("print", mock.patch.object(login_module, "print_message")),
            ("select", mock.patch.object(login_module.terminal, "select_from_items")),
        ]
        mocks = {}
        snapshots = []
        try:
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

        # 每个 uin 的凭证依次覆盖写入文件，不同 uin 下同名角色各用各自的 role id
        self.assertEqual([c["sso"]["uin"] for c in creds], [123, 456, 123])
        self.assertEqual(
            [c["sso"]["roleConfigurationId"] for c in creds],
            ["rid-123a", "rid-456a", "rid-123b"])
        self.assertEqual([c["secretId"] for c in creds], ["sid-1", "sid-2", "sid-3"])

        # 第一次打开浏览器登录，后续两次复用缓存的登录态
        self.assertEqual([c["sso"]["session"]["token"] for c in creds], ["browser-token"] * 3)
        mocks["browser_open"].assert_called_once()
        mocks["check_state"].assert_called_once()
        mocks["select"].assert_not_called()


if __name__ == "__main__":
    unittest.main()
