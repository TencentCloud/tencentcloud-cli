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

from tccli import sso as sso_module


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


def _make_sso_info():
    """构造 sso_info 基础字段。"""
    return {
        "token": "t",
        "uin": 123,
        "roleConfigurationId": "rid",
        "roleConfigurationName": "rname",
        "zoneId": "z",
        "site": "ap",
        "authUrl": "https://example.com",
        "expiresAt": int(time.time()) + 3600 * 12,
    }


def _make_refresh_credential(now, sso_remaining):
    """构造即将过期、可进入自动刷新流程的 SSO credential。"""
    return {
        "type": "sso",
        "expiresAt": now + 10,
        "sso": {
            "expiresAt": now + sso_remaining,
            "token": "t",
            "uin": 123,
            "roleConfigurationId": "rid",
            "roleConfigurationName": "rname",
            "zoneId": "z",
            "site": "ap",
            "authUrl": "https://example.com",
        },
    }


# ---------------------------------------------------------------------------
# TestSaveCredential
# ---------------------------------------------------------------------------

class TestSaveCredential(unittest.TestCase):
    """SSO 登录成功后原子替换旧 credential。"""

    def setUp(self):
        self.temp_dir = tempfile.mkdtemp(prefix="tccli_sso_test_")
        self.cred_path = os.path.join(self.temp_dir, "default.credential")
        self.path_patcher = mock.patch.object(
            sso_module, "cred_path_of_profile", return_value=self.cred_path)
        self.path_patcher.start()

    def tearDown(self):
        self.path_patcher.stop()
        shutil.rmtree(self.temp_dir, ignore_errors=True)

    def _write_old_credential(self, data):
        with open(self.cred_path, "w") as cred_file:
            json.dump(data, cred_file)

    def _read_credential(self):
        with open(self.cred_path, "r") as cred_file:
            return json.load(cred_file)

    def _call_save(self, sso_info=None):
        sso_module.save_credential(
            _make_cred_resp(), sso_info or _make_sso_info(), "default")
        return self._read_credential()

    def test_legacy_default_duration_is_not_persisted(self):
        """即使输入包含旧字段，保存的新 credential 也应丢弃它。"""
        sso_info = _make_sso_info()
        sso_info["defaultDuration"] = 34200
        data = self._call_save(sso_info)
        self.assertNotIn("defaultDuration", data["sso"])

    def test_success_replaces_cvm_role_with_sso_credential(self):
        """SSO 登录成功后清除 CVM Role 并切换为完整 SSO credential（含内联 token 时完整保留）。"""
        self._write_old_credential({"type": "cvm-role", "secretId": "OLD_ID"})
        data = self._call_save()
        self.assertEqual(data["type"], "sso")
        self.assertEqual(data["secretId"], "sid")
        self.assertEqual(data["secretKey"], "skey")
        self.assertEqual(data["token"], "tok")
        self.assertNotIn("defaultDuration", data["sso"])
        self.assertEqual(data["sso"]["token"], "t")
        self.assertIn("expiresAt", data["sso"])
        self.assertEqual(data["sso"]["authUrl"], "https://example.com")

    def test_cache_mode_save_omits_inline_token_and_expires_at(self):
        """共享缓存模式保存凭证时不写入内联 sso.token 和 sso.expiresAt。"""
        sso_info = _make_sso_info()
        sso_info.pop("token")
        sso_info.pop("expiresAt")
        data = self._call_save(sso_info)
        self.assertNotIn("token", data["sso"])
        self.assertNotIn("expiresAt", data["sso"])
        self.assertEqual(data["sso"]["authUrl"], "https://example.com")

    def test_atomic_replace_failure_preserves_old_credential(self):
        """原子替换失败时旧 CVM Role credential 保持不变。"""
        old_cred = {"type": "cvm-role", "secretId": "OLD_ID"}
        self._write_old_credential(old_cred)
        with mock.patch("tccli.utils.os.rename", side_effect=OSError("rename failed")):
            with self.assertRaises(Exception):
                self._call_save()
        self.assertEqual(self._read_credential(), old_cred)


# ---------------------------------------------------------------------------
# TestAutoRefresh
# ---------------------------------------------------------------------------

class TestAutoRefresh(unittest.TestCase):
    """sso.py 自动刷新逻辑。"""

    def _run_refresh(self, sso_remaining, time_values=None):
        now = 100000.0
        cred = _make_refresh_credential(now, sso_remaining)
        patchers = [
            ("open", mock.patch(_BUILTINS_MODULE + ".open", mock.mock_open(read_data=json.dumps(cred)))),
            ("time", mock.patch.object(
                sso_module.time, "time", side_effect=time_values or [now, now])),
            ("gen_saml", mock.patch.object(
                sso_module, "gen_saml_response", return_value={"SAMLResponse": "saml"})),
            ("assume", mock.patch.object(
                sso_module, "assume_role_with_saml", return_value=_make_cred_resp())),
            ("save", mock.patch.object(sso_module, "save_credential")),
        ]
        mocks = {}
        try:
            for name, patcher in patchers:
                mocks[name] = patcher.start()
            sso_module.maybe_refresh_credential("default")
        finally:
            for _, patcher in reversed(patchers):
                patcher.stop()
        return mocks

    def test_refresh_minimum_session_remaining_is_300(self):
        """刷新下限与 SSO 自动刷新安全窗口一致。"""
        self.assertEqual(sso_module._SKEY_REFRESH_SAFE_DUR, 300)

    def test_no_refresh_below_minimum_session_remaining(self):
        """SSO 会话剩余不足 300 秒时不再尝试刷新。"""
        mocks = self._run_refresh(299)
        mocks["gen_saml"].assert_not_called()
        mocks["assume"].assert_not_called()

    def test_refresh_accepts_minimum_session_remaining(self):
        """SSO 会话恰好剩余 300 秒时可申请对应有效期凭证。"""
        mocks = self._run_refresh(300)
        self.assertEqual(mocks["assume"].call_args[0][4], 300)

    def test_refresh_duration_capped_by_session_remaining(self):
        """会话剩余不足默认值时，刷新凭证有效期应截断至会话剩余时间。"""
        mocks = self._run_refresh(3000)
        self.assertEqual(mocks["assume"].call_args[0][4], 3000)

    def test_refresh_duration_uses_default_when_session_sufficient(self):
        """会话剩余充足时，刷新凭证有效期使用默认值。"""
        mocks = self._run_refresh(36000)
        self.assertEqual(mocks["assume"].call_args[0][4], sso_module._CRED_DEFAULT_DUR)

    def test_refresh_checks_session_with_current_time(self):
        """计算会话剩余时间时若已不足 300 秒，不生成 SAML。"""
        now = 100000.0
        mocks = self._run_refresh(400, time_values=[now, now + 101])
        mocks["gen_saml"].assert_not_called()
        mocks["assume"].assert_not_called()


# ---------------------------------------------------------------------------
# TestSessionCache
# ---------------------------------------------------------------------------

class TestSessionCache(unittest.TestCase):
    """按 authUrl 归一化后的共享 SSO 会话缓存读写与权限。"""

    def setUp(self):
        self.temp_dir = tempfile.mkdtemp(prefix="tccli_sso_cache_test_")
        self.cache_dir = os.path.join(self.temp_dir, ".tccli", "sso", "cache")
        self.cache_dir_patcher = mock.patch.object(
            sso_module, "sso_cache_dir", return_value=self.cache_dir)
        self.cache_dir_patcher.start()

    def tearDown(self):
        self.cache_dir_patcher.stop()
        shutil.rmtree(self.temp_dir, ignore_errors=True)

    def test_normalize_auth_url_and_same_cache_path(self):
        """大小写与末尾斜杠不同的等价 URL 应命中同一缓存文件。"""
        url1 = "https://SSO.Example.com/login/"
        url2 = "https://sso.example.com/login"
        url3 = "https://other.example.com/login"
        self.assertEqual(sso_module.normalize_auth_url(url1), "https://sso.example.com/login")
        self.assertEqual(sso_module.session_cache_path(url1), sso_module.session_cache_path(url2))
        self.assertNotEqual(sso_module.session_cache_path(url1), sso_module.session_cache_path(url3))

    def test_save_load_delete_session_cache_and_permissions(self):
        """保存、读取、删除缓存文件，并在 Unix 下确保 0700 目录权限。"""
        url = "https://sso.example.com/"
        expires = int(time.time()) + 3600
        cache_path = sso_module.save_session_cache(url, "shared-tok", "intl", "z-123", expires)
        self.assertTrue(os.path.exists(cache_path))
        if os.name != "nt":
            self.assertEqual(os.stat(self.cache_dir).st_mode & 0o777, 0o700)

        loaded = sso_module.load_session_cache("https://SSO.EXAMPLE.COM")
        self.assertIsNotNone(loaded)
        self.assertEqual(loaded["token"], "shared-tok")
        self.assertEqual(loaded["site"], "intl")
        self.assertEqual(loaded["zoneId"], "z-123")
        self.assertEqual(loaded["expiresAt"], expires)

        self.assertTrue(sso_module.delete_session_cache(url))
        self.assertIsNone(sso_module.load_session_cache(url))
        self.assertFalse(sso_module.delete_session_cache(url))

    def test_load_corrupted_or_incomplete_cache_returns_none(self):
        """损坏或缺少关键字段的缓存文件应返回 None。"""
        url = "https://sso.example.com"
        path = sso_module.session_cache_path(url)
        os.makedirs(self.cache_dir)
        with open(path, "w") as f:
            f.write("{invalid json")
        self.assertIsNone(sso_module.load_session_cache(url))

        with open(path, "w") as f:
            json.dump({"token": "only-token"}, f)
        self.assertIsNone(sso_module.load_session_cache(url))

    def test_is_session_cache_enabled_env_switch(self):
        """TCCLI_SSO_SESSION_CACHE 默认关闭，支持 1/true/yes/on 开启。"""
        with mock.patch.dict(os.environ, {}, clear=True):
            self.assertFalse(sso_module.is_session_cache_enabled())
        for val in ("1", "true", "TRUE", "yes", "on", " True "):
            with mock.patch.dict(os.environ, {"TCCLI_SSO_SESSION_CACHE": val}):
                self.assertTrue(sso_module.is_session_cache_enabled())
        for val in ("", "0", "false", "no", "off"):
            with mock.patch.dict(os.environ, {"TCCLI_SSO_SESSION_CACHE": val}):
                self.assertFalse(sso_module.is_session_cache_enabled())

    def test_is_token_expired_error(self):
        """识别 str 和 bytes 形式的 TokenExpired 错误。"""
        self.assertTrue(sso_module.is_token_expired_error(
            ValueError(b'{"Error":"FailedOperation.TokenExpired"}')))
        self.assertTrue(sso_module.is_token_expired_error(
            ValueError('{"Error":"FailedOperation.TokenExpired"}')))
        self.assertFalse(sso_module.is_token_expired_error(
            ValueError('{"Error":"AuthFailure"}')))


# ---------------------------------------------------------------------------
# TestAutoRefreshWithSharedCache
# ---------------------------------------------------------------------------

class TestAutoRefreshWithSharedCache(unittest.TestCase):
    """使用共享缓存的自动刷新、logout 失效后停止刷新及 TokenExpired 清理。"""

    def setUp(self):
        self.temp_dir = tempfile.mkdtemp(prefix="tccli_sso_refresh_cache_")
        self.tccli_dir = os.path.join(self.temp_dir, ".tccli")
        self.cache_dir = os.path.join(self.tccli_dir, "sso", "cache")
        os.makedirs(self.tccli_dir)
        self.cred_patcher = mock.patch.object(
            sso_module, "cred_path_of_profile",
            side_effect=lambda p: os.path.join(self.tccli_dir, p + ".credential"))
        self.cache_patcher = mock.patch.object(
            sso_module, "sso_cache_dir", return_value=self.cache_dir)
        self.cred_patcher.start()
        self.cache_patcher.start()

    def tearDown(self):
        self.cache_patcher.stop()
        self.cred_patcher.stop()
        shutil.rmtree(self.temp_dir, ignore_errors=True)

    def _write_new_style_cred(self, profile, expires_at, auth_url="https://sso.example.com"):
        data = {
            "type": "sso",
            "secretId": "old-sid",
            "secretKey": "old-skey",
            "token": "old-tok",
            "expiresAt": expires_at,
            "sso": {
                "uin": 100001,
                "roleConfigurationId": "rc-1",
                "roleConfigurationName": "DevRole",
                "zoneId": "z-old",
                "site": "intl",
                "authUrl": auth_url,
            },
        }
        with open(os.path.join(self.tccli_dir, profile + ".credential"), "w") as f:
            json.dump(data, f)

    def test_refresh_uses_shared_cache(self):
        """新版无内联 token 的凭证通过共享缓存正常刷新。"""
        now = int(time.time())
        self._write_new_style_cred("p2", now + 10)
        sso_module.save_session_cache("https://sso.example.com", "fresh-tok", "intl", "z-old", now + 10000)

        with mock.patch.object(sso_module, "gen_saml_response", return_value={"SAMLResponse": "saml"}) as gen_saml:
            with mock.patch.object(sso_module, "assume_role_with_saml", return_value=_make_cred_resp()) as assume:
                sso_module.maybe_refresh_credential("p2")

        gen_saml.assert_called_once_with("fresh-tok", "RoleSAML", 100001, "", "rc-1", "intl")
        self.assertIn("TencentReservedSSO-z-old", assume.call_args[0][1])
        with open(os.path.join(self.tccli_dir, "p2.credential"), "r") as f:
            refreshed = json.load(f)
        self.assertEqual(refreshed["secretId"], "sid")
        self.assertNotIn("token", refreshed["sso"])

    def test_refresh_stops_when_shared_cache_missing(self):
        """共享缓存被清除（如策略 B logout）后，其他 Profile 不再自动刷新。"""
        now = int(time.time())
        self._write_new_style_cred("p2", now + 10)

        with mock.patch.object(sso_module, "gen_saml_response") as gen_saml:
            with mock.patch.object(sso_module, "assume_role_with_saml") as assume:
                sso_module.maybe_refresh_credential("p2")

        gen_saml.assert_not_called()
        assume.assert_not_called()

    def test_refresh_clears_cache_on_server_token_expired(self):
        """刷新时服务端返回 TokenExpired 应自动删除失效的共享缓存文件。"""
        now = int(time.time())
        url = "https://sso.example.com"
        self._write_new_style_cred("p2", now + 10, auth_url=url)
        sso_module.save_session_cache(url, "dead-tok", "intl", "z-1", now + 10000)

        with mock.patch.object(
            sso_module, "gen_saml_response",
            side_effect=ValueError(b'{"Error":"FailedOperation.TokenExpired"}'),
        ):
            sso_module.maybe_refresh_credential("p2")

        self.assertIsNone(sso_module.load_session_cache(url))

    def test_legacy_inline_cred_keeps_inline_token_on_refresh(self):
        """存量/关闭开关模式的内联凭证刷新后仍保留内联 token 和 expiresAt。"""
        now = int(time.time())
        url = "https://sso.example.com"
        legacy_cred = {
            "type": "sso",
            "secretId": "old-sid",
            "secretKey": "old-skey",
            "token": "old-tok",
            "expiresAt": now + 10,
            "sso": {
                "token": "inline-tok",
                "expiresAt": now + 10000,
                "uin": 100001,
                "roleConfigurationId": "rc-1",
                "roleConfigurationName": "DevRole",
                "zoneId": "z-old",
                "site": "cn",
                "authUrl": url,
            },
        }
        cred_path = os.path.join(self.tccli_dir, "legacy.credential")
        with open(cred_path, "w") as f:
            json.dump(legacy_cred, f)

        with mock.patch.object(sso_module, "gen_saml_response", return_value={"SAMLResponse": "saml"}) as gen_saml:
            with mock.patch.object(sso_module, "assume_role_with_saml", return_value=_make_cred_resp()):
                sso_module.maybe_refresh_credential("legacy")

        gen_saml.assert_called_once_with("inline-tok", "RoleSAML", 100001, "", "rc-1", "cn")
        with open(cred_path, "r") as f:
            refreshed = json.load(f)
        self.assertEqual(refreshed["sso"]["token"], "inline-tok")
        self.assertEqual(refreshed["sso"]["expiresAt"], now + 10000)


# ---------------------------------------------------------------------------
# TestLoadLoginToken
# ---------------------------------------------------------------------------

class TestLoadLoginToken(unittest.TestCase):
    """Read cached SSO login token from inline credential fields or shared session cache."""

    def setUp(self):
        self.temp_dir = tempfile.mkdtemp(prefix="tccli_sso_token_test_")
        self.cred_path = os.path.join(self.temp_dir, "default.credential")
        self.cache_dir = os.path.join(self.temp_dir, "cache")
        self.p1 = mock.patch.object(sso_module, "cred_path_of_profile", return_value=self.cred_path)
        self.p2 = mock.patch.object(sso_module, "sso_cache_dir", return_value=self.cache_dir)
        self.p1.start()
        self.p2.start()

    def tearDown(self):
        self.p2.stop()
        self.p1.stop()
        shutil.rmtree(self.temp_dir, ignore_errors=True)

    def _write_cred(self, cred):
        with open(self.cred_path, "w") as cred_file:
            json.dump(cred, cred_file)

    def _load(self):
        return sso_module.load_login_token("default")

    def test_load_token_from_saved_credential(self):
        info = _make_sso_info()
        sso_module.save_credential(_make_cred_resp(), info, "default")
        loaded = self._load()
        self.assertEqual(loaded["token"], info["token"])
        self.assertEqual(loaded["site"], info["site"])
        self.assertEqual(loaded["zoneId"], info["zoneId"])
        self.assertEqual(loaded["expiresAt"], info["expiresAt"])

    def test_expiring_login_token_is_rejected(self):
        self._write_cred({
            "type": "sso",
            "sso": {"site": "cn", "token": "t", "expiresAt": int(time.time()) + 60},
        })
        self.assertIsNone(self._load())

    def test_non_sso_credential_has_no_session(self):
        self._write_cred({"type": "cvm-role", "sso": {"token": "t", "expiresAt": time.time() + 3600}})
        self.assertIsNone(self._load())

    def test_missing_or_corrupted_file_is_tolerated(self):
        self.assertIsNone(self._load())
        with open(self.cred_path, "w") as cred_file:
            cred_file.write("{not json")
        self.assertIsNone(self._load())

    def test_saved_login_state_does_not_replace_sts_credential(self):
        info = _make_sso_info()
        sso_module.save_credential(_make_cred_resp(), info, "default")
        with open(self.cred_path) as cred_file:
            cred = json.load(cred_file)
        self.assertEqual(cred["type"], "sso")
        self.assertEqual(cred["secretId"], "sid")
        self.assertEqual(cred["token"], "tok")
        self.assertEqual(cred["sso"]["token"], "t")
        self.assertEqual(cred["sso"]["expiresAt"], info["expiresAt"])

    def test_load_token_falls_back_to_shared_cache(self):
        self._write_cred({
            "type": "sso",
            "sso": {"site": "cn", "authUrl": "https://sso.example.com"},
        })
        url = "https://sso.example.com"
        exp = int(time.time()) + 3600
        sso_module.save_session_cache(url, "shared-tok", "cn", "z-9", exp)
        loaded = self._load()
        self.assertEqual(loaded["token"], "shared-tok")
        self.assertEqual(loaded["zoneId"], "z-9")
        self.assertEqual(loaded["expiresAt"], exp)

    def test_clear_inline_login_token_preserves_sts_keys(self):
        info = _make_sso_info()
        sso_module.save_credential(_make_cred_resp(), info, "default")
        sso_module.clear_inline_login_token("default")
        self.assertIsNone(self._load())
        with open(self.cred_path) as cred_file:
            cred = json.load(cred_file)
        self.assertEqual(cred["secretId"], "sid")
        self.assertNotIn("token", cred["sso"])
        self.assertNotIn("expiresAt", cred["sso"])


if __name__ == "__main__":
    unittest.main()
