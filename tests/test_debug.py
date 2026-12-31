# -*- coding: utf-8 -*-
"""针对全局 ``--debug`` 选项与 ``TCCLI_DEBUG`` 环境变量的单元测试。"""

import argparse
import importlib
import io
import json
import logging
import os
import re
import shutil
import sys
import tempfile
import unittest

import six

try:
    from unittest import mock
except ImportError:
    import mock

_TESTS_DIR = os.path.dirname(os.path.abspath(__file__))
_REPO_ROOT = os.path.dirname(_TESTS_DIR)
if _REPO_ROOT not in sys.path:
    sys.path.insert(0, _REPO_ROOT)

import tccli.options_define as OptionsDefine
from tccli import debug, oauth, sso
from tccli.action_caller import GenericActionCaller
from tccli.command import CLICommand, ServiceCommand
from tccli.exceptions import ConfigurationError, UnknownArgumentError
from tccli.loaders import HELPER_MAP, Loader


class _DebugStderrTestCase(unittest.TestCase):
    """提供统一的 Debug 全局状态快照恢复、临时 HOME 目录隔离与 stderr 捕获基类。"""

    def setUp(self):
        sdk_logger = logging.getLogger(debug.SDK_LOGGER_NAME)
        orig_level = sdk_logger.level
        orig_propagate = sdk_logger.propagate
        orig_handlers = list(sdk_logger.handlers)

        self.tmp_home = tempfile.mkdtemp(prefix="tccli_debug_test_")
        self.addCleanup(shutil.rmtree, self.tmp_home, ignore_errors=True)
        self.cli_dir = os.path.join(self.tmp_home, ".tccli")
        os.makedirs(self.cli_dir)

        self._expand_patch = mock.patch("os.path.expanduser", lambda p: p.replace("~", self.tmp_home))
        self._expand_patch.start()
        self.addCleanup(self._expand_patch.stop)

        self.stderr = six.StringIO()
        self._err_patch = mock.patch.object(sys, "stderr", self.stderr)
        self._err_patch.start()
        self.addCleanup(self._err_patch.stop)

        def _restore_global_debug_state():
            debug.disable_debug()
            sdk_logger.handlers = list(orig_handlers)
            sdk_logger.setLevel(orig_level)
            sdk_logger.propagate = orig_propagate

        # addCleanup 按后进先出顺序执行：先关闭 debug 文件句柄并还原全局状态，最后删除临时目录
        self.addCleanup(_restore_global_debug_state)
        debug.disable_debug()


class TestDebugRegistration(unittest.TestCase):
    """验证 --debug 在 options_define、loaders 与自动补全全局列表中的静态注册。"""

    def test_options_define_constants(self):
        self.assertEqual(OptionsDefine.Debug, "debug")
        self.assertEqual(OptionsDefine.ENV_DEBUG, "TCCLI_DEBUG")
        self.assertIn(OptionsDefine.Debug, OptionsDefine.ACTION_GLOBAL_OPT)

    def test_loader_cli_option_and_help(self):
        loader = Loader()
        self.assertIn("--debug", HELPER_MAP)
        self.assertIn("--debug", loader.get_options())
        cli_opts = loader.get_cli_option()
        self.assertIn("debug", cli_opts)
        self.assertEqual(cli_opts["debug"].get("action"), "store_true")
        self.assertEqual(cli_opts["debug"].get("help"), HELPER_MAP["--debug"])


class TestDebugActivationAndEnv(_DebugStderrTestCase):
    """验证 --debug 命令行开关与 TCCLI_DEBUG 环境变量的触发逻辑及幂等性。"""

    def test_default_disabled(self):
        with mock.patch.dict(os.environ, {}, clear=False):
            os.environ.pop("TCCLI_DEBUG", None)
            enabled = debug.setup_from_args(["cvm", "DescribeRegions"])
            self.assertFalse(enabled)
            self.assertFalse(debug.is_debug_enabled())
            self.assertEqual(self.stderr.getvalue(), "")

    def test_cli_flag_enables_debug_anywhere(self):
        with mock.patch.dict(os.environ, {"TCCLI_DEBUG": "0"}):
            enabled = debug.setup_from_args(["cvm", "DescribeRegions", "--debug"])
            self.assertTrue(enabled)
            self.assertTrue(debug.is_debug_enabled())
            output = self.stderr.getvalue()
            self.assertIn("[DEBUG]", output)
            self.assertIn("tccli version:", output)
            self.assertIn("trigger: --debug", output)

    def test_env_truthy_values_enable_debug(self):
        for val in ("1", "true", "TRUE", "yes", "on", " 1 "):
            debug.disable_debug()
            buf = six.StringIO()
            with mock.patch.object(sys, "stderr", buf):
                with mock.patch.dict(os.environ, {"TCCLI_DEBUG": val}):
                    enabled = debug.setup_from_args(["cvm", "DescribeRegions"])
                    self.assertTrue(enabled, "期望 TCCLI_DEBUG=%r 时开启调试模式" % val)
                    self.assertIn("TCCLI_DEBUG=", buf.getvalue())

    def test_env_falsy_values_keep_debug_disabled(self):
        for val in ("0", "false", "FALSE", "no", "off", "", "random"):
            debug.disable_debug()
            with mock.patch.dict(os.environ, {"TCCLI_DEBUG": val}):
                enabled = debug.setup_from_args(["cvm", "DescribeRegions"])
                self.assertFalse(enabled, "期望 TCCLI_DEBUG=%r 时保持关闭" % val)

    def test_env_logged_only_once_per_session(self):
        with mock.patch.dict(os.environ, {}, clear=False):
            os.environ.pop("TCCLI_DEBUG", None)
            debug.setup_from_args(["cvm", "DescribeRegions", "--debug"])
            debug.setup_from_args(["cvm", "DescribeRegions", "--debug"])
            self.assertEqual(self.stderr.getvalue().count("tccli version:"), 1)


class TestSanitizationAndMasking(unittest.TestCase):
    """验证 SecretId、SecretKey 与各类 Token 自动脱敏且不污染原对象。"""

    def test_mask_secret_value(self):
        self.assertIsNone(debug.mask_secret_value(None))
        self.assertEqual(debug.mask_secret_value(""), "")
        self.assertEqual(debug.mask_secret_value("short"), "********")
        self.assertEqual(debug.mask_secret_value("12345678"), "********")
        self.assertEqual(debug.mask_secret_value("ABCDEFGHIJ1234"), "*" * 16 + "1234")
        self.assertEqual(debug.mask_secret_value(b"\xff\xfe"), "<binary secret: 2 bytes>")

    def test_sanitize_argv_masks_secret_id_secret_key_and_token(self):
        raw_argv = [
            "cvm", "DescribeRegions",
            "--secretId", "AKID1234567890ABCD",
            "--secretKey", "SK_SUPER_SECRET_9999",
            "--token=TOK_TEMP_SECRET_8888",
            "--debug",
        ]
        sanitized = debug.sanitize_argv(raw_argv)
        self.assertNotIn("AKID1234567890ABCD", " ".join(sanitized))
        self.assertNotIn("SK_SUPER_SECRET_9999", " ".join(sanitized))
        self.assertNotIn("TOK_TEMP_SECRET_8888", " ".join(sanitized))
        self.assertIn("*" * 16 + "ABCD", sanitized)
        self.assertIn("*" * 16 + "9999", sanitized)
        self.assertIn("--token=" + "*" * 16 + "8888", sanitized)
        self.assertEqual(raw_argv[3], "AKID1234567890ABCD")
        self.assertEqual(raw_argv[5], "SK_SUPER_SECRET_9999")

        # 末尾悬空敏感开关不应重复追加
        self.assertEqual(debug.sanitize_argv(["cvm", "--token"]), ["cvm", "--token"])

    def test_sanitize_obj_masks_secret_id_nested_dict_and_preserves_original_input(self):
        payload = {
            "Response": {
                "Credentials": {
                    "TmpSecretId": "AKID_TMP_HIDDEN_1234",
                    "TmpSecretKey": "SK_TMP_HIDDEN_5678",
                    "Token": "SESSION_TOKEN_HIDDEN_9012",
                },
                "RequestId": "req-12345",
            },
            "Token": {
                "State": "state-xyz",
                "Token": "SSO_INNER_LOGIN_TOKEN_3456",
                "Site": "cn",
            },
        }
        cleaned = debug.sanitize_obj(payload)
        creds = cleaned["Response"]["Credentials"]
        self.assertEqual(creds["TmpSecretId"], "*" * 16 + "1234")
        self.assertEqual(creds["TmpSecretKey"], "*" * 16 + "5678")
        self.assertEqual(creds["Token"], "*" * 16 + "9012")
        self.assertEqual(cleaned["Response"]["RequestId"], "req-12345")
        self.assertIsInstance(cleaned["Token"], dict)
        self.assertEqual(cleaned["Token"]["State"], "state-xyz")
        self.assertEqual(cleaned["Token"]["Token"], "*" * 16 + "3456")
        # 确保原字典未被原地修改
        self.assertEqual(payload["Response"]["Credentials"]["TmpSecretId"], "AKID_TMP_HIDDEN_1234")
        self.assertEqual(payload["Response"]["Credentials"]["TmpSecretKey"], "SK_TMP_HIDDEN_5678")

    def test_sanitize_text_handles_headers_broken_json_query_and_binary(self):
        raw_text = (
            "x-tc-token: HEADER_SECRET_1111\n"
            "Authorization: TC3-HMAC-SHA256 Credential=AKID_HEADER_4444/2026-12-10/cvm/tc3_request, Signature=ab\n"
            'partial {"SECRET_KEY": "JSON_SECRET_2222", "SecretId": "AKID_JSON_5555", "RequestId": "req-ok"}\n'
            "https://example.com/cb?access_token=QUERY_SECRET_3333&SecretId=AKID_QUERY_6666&foo=bar"
        )
        cleaned = debug.sanitize_text(raw_text)
        self.assertIn("req-ok", cleaned)
        self.assertIn("/2026-12-10/cvm/tc3_request", cleaned)
        self.assertNotIn("HEADER_SECRET_1111", cleaned)
        self.assertNotIn("AKID_HEADER_4444", cleaned)
        self.assertNotIn("JSON_SECRET_2222", cleaned)
        self.assertNotIn("AKID_JSON_5555", cleaned)
        self.assertNotIn("QUERY_SECRET_3333", cleaned)
        self.assertNotIn("AKID_QUERY_6666", cleaned)
        self.assertIn("*" * 16 + "1111", cleaned)
        self.assertIn("Credential=" + "*" * 16 + "4444/2026-12-10", cleaned)
        self.assertIn("*" * 16 + "2222", cleaned)
        self.assertIn("*" * 16 + "5555", cleaned)
        self.assertIn("*" * 16 + "3333", cleaned)
        self.assertIn("*" * 16 + "6666", cleaned)
        self.assertEqual(debug.sanitize_text(b"\x80\x81\x82"), "<binary payload: 3 bytes>")


class TestSDKLoggerInterceptionAndIsolation(_DebugStderrTestCase):
    """验证 SDK HTTP 日志仅输出到 stderr、敏感字段脱敏，且不会污染 stdout 或根 Logger。"""

    def setUp(self):
        super(TestSDKLoggerInterceptionAndIsolation, self).setUp()
        self.stdout = six.StringIO()
        self._out_patch = mock.patch.object(sys, "stdout", self.stdout)
        self._out_patch.start()
        self.addCleanup(self._out_patch.stop)

    def test_sdk_send_and_response_logged_with_masking_and_timing(self):
        debug.enable_debug()
        sdk_logger = logging.getLogger(debug.SDK_LOGGER_NAME)
        self.assertFalse(sdk_logger.propagate)

        req_str = (
            "Host: sts.tencentcloudapi.com\n"
            "Method: POST\n"
            "Uri: /\n"
            "Header: Content-Type: application/json\n"
            "Host: sts.tencentcloudapi.com\n"
            "X-TC-Action: AssumeRole\n"
            "X-TC-Token: SECRET_HEADER_TOKEN_7777\n"
            "Authorization: TC3-HMAC-SHA256 Credential=AKID_VISIBLE_0001/2026-11-19/sts/tc3_request, "
            "SignedHeaders=content-type;host, Signature=deadbeef\n"
            "Data: {\"RoleArn\": \"qcs::cam::uin/10001:roleName/test\"}\n"
        )
        sdk_logger.debug("SendRequest: %s" % req_str)

        resp_str = (
            "HTTP/1.1 200 OK\n"
            "Content-Type: application/json\n\n"
            "{\"Response\": {\"Credentials\": {"
            "\"TmpSecretId\": \"AKID_TMP_0002\", "
            "\"TmpSecretKey\": \"SK_TMP_SECRET_6666\", "
            "\"Token\": \"TOK_TMP_SECRET_5555\"}, "
            "\"RequestId\": \"req-sts-001\"}}"
        )
        sdk_logger.debug("GetResponse: %s", resp_str)

        err_out = self.stderr.getvalue()
        self.assertEqual(self.stdout.getvalue(), "")
        self.assertIn(">>> SendRequest:", err_out)
        self.assertNotIn("AKID_VISIBLE_0001", err_out)
        self.assertIn("Credential=" + "*" * 16 + "0001/2026-11-19/sts/tc3_request", err_out)
        self.assertNotIn("SECRET_HEADER_TOKEN_7777", err_out)
        self.assertIn("*" * 16 + "7777", err_out)

        self.assertIsNotNone(re.search(r"<<< GetResponse \(\d+ ms\):", err_out))
        self.assertNotIn("AKID_TMP_0002", err_out)
        self.assertIn("*" * 16 + "0002", err_out)
        self.assertIn("req-sts-001", err_out)
        self.assertNotIn("SK_TMP_SECRET_6666", err_out)
        self.assertNotIn("TOK_TMP_SECRET_5555", err_out)
        self.assertIn("*" * 16 + "6666", err_out)
        self.assertIn("*" * 16 + "5555", err_out)

    def test_internal_sdk_log_format_compatibility(self):
        """验证兼容内网版 SDK 无冒号 SendRequest 及冗余 <Response [200]> 日志过滤。"""
        debug.enable_debug()
        sdk_logger = logging.getLogger(debug.SDK_LOGGER_NAME)

        sdk_logger.debug(
            "SendRequest Host: cvm.tencentcloudapi.com\nMethod: POST\nUri: /\nHeader: X-TC-Action: DescribeRegions\nData: {}\n"
        )
        sdk_logger.debug("GetResponse <Response [200]>")
        sdk_logger.debug(
            "GetResponse: HTTP/1.1 200 OK\nContent-Type: application/json\n\n{\"Response\":{\"RequestId\":\"req-internal\"}}"
        )

        err_out = self.stderr.getvalue()
        self.assertIn(">>> SendRequest:", err_out)
        self.assertNotIn("<Response [200]>", err_out)
        self.assertEqual(err_out.count("<<< GetResponse"), 1)
        self.assertIn("req-internal", err_out)

    def test_root_logger_does_not_receive_sdk_debug_logs(self):
        root_records = []

        class _ListHandler(logging.Handler):
            def emit(self, record):
                root_records.append(record)

        root_logger = logging.getLogger()
        handler = _ListHandler()
        root_logger.addHandler(handler)
        try:
            debug.enable_debug()
            logging.getLogger(debug.SDK_LOGGER_NAME).debug("SendRequest: Host: example.com")
            self.assertEqual(len(root_records), 0)
        finally:
            root_logger.removeHandler(handler)

    def test_debug_dual_writes_sanitized_logs_to_tccli_log_file(self):
        log_file = os.path.join(self.cli_dir, "log", "tccli.log")
        # 未开启 debug 时不应创建或写入 debug 日志
        debug.debug_log("should_not_be_written")
        self.assertFalse(os.path.exists(log_file))

        # 开启 debug 后同步双写 stderr 与 tccli.log，且敏感凭证已完成脱敏
        debug.setup_from_args(["cvm", "DescribeRegions", "--secretKey", "SK_FILE_HIDDEN_4321", "--debug"])
        sdk_logger = logging.getLogger(debug.SDK_LOGGER_NAME)
        sdk_logger.debug("SendRequest: Host: cvm.tencentcloudapi.com\nHeader: X-TC-Token: TOK_FILE_HIDDEN_8765\nData: {}\n")
        debug.disable_debug()

        self.assertTrue(os.path.exists(log_file))
        with io.open(log_file, "r", encoding="utf-8") as f:
            file_content = f.read()

        self.assertIn("[tccli.debug] [DEBUG]", file_content)
        self.assertIn(">>> SendRequest:", file_content)
        self.assertNotIn("SK_FILE_HIDDEN_4321", file_content)
        self.assertNotIn("TOK_FILE_HIDDEN_8765", file_content)
        self.assertIn("*" * 16 + "4321", file_content)
        self.assertIn("*" * 16 + "8765", file_content)


class TestActionContextAndCallerIntegration(_DebugStderrTestCase):
    """验证调用上下文诊断、stdout/stderr 输出流隔离以及全局选项与别名路由。"""

    def setUp(self):
        super(TestActionContextAndCallerIntegration, self).setUp()
        if six.PY2:
            self.stdout_buf = None
            self.stdout = six.StringIO()
        else:
            self.stdout_buf = io.BytesIO()
            self.stdout = io.TextIOWrapper(self.stdout_buf, encoding="utf-8")
        self._out_patch = mock.patch.object(sys, "stdout", self.stdout)
        self._out_patch.start()
        self.addCleanup(self._out_patch.stop)

    def test_log_action_context_reports_sso_credential_source(self):
        with open(os.path.join(self.cli_dir, "default.configure"), "w") as f:
            json.dump({
                OptionsDefine.SysParam: {"region": "ap-guangzhou", "output": "json"},
                "cvm": {"version": "2017-03-12", "endpoint": "cvm.tencentcloudapi.com"},
            }, f)
        with open(os.path.join(self.cli_dir, "default.credential"), "w") as f:
            json.dump({
                "type": "sso",
                "secretId": "AKID_SSO_USER_9999",
                "secretKey": "SK_SSO_HIDDEN_9999",
                "token": "TOK_SSO_HIDDEN_9999",
            }, f)

        debug.enable_debug()
        ns = argparse.Namespace(
            profile=None,
            secretId=None,
            secretKey=None,
            token=None,
            role_arn=None,
            role_session_name=None,
            use_cvm_role=False,
            region=None,
            endpoint=None,
            service_version=None,
            https_proxy=None,
            debug=True,
        )
        with mock.patch.dict(os.environ, {}, clear=False):
            os.environ.pop(OptionsDefine.ENV_SECRET_ID, None)
            os.environ.pop(OptionsDefine.ENV_SECRET_KEY, None)
            os.environ.pop(OptionsDefine.ENV_REGION, None)
            debug.log_action_context("cvm", "2017-03-12", "DescribeInstances", ns, {"Limit": 10}, skip_sign=False)

        err_out = self.stderr.getvalue()
        self.assertIn("Profile: default", err_out)
        self.assertIn("Credential source: credential_file (type=sso, secretId=" + "*" * 16 + "9999", err_out)
        self.assertNotIn("AKID_SSO_USER_9999", err_out)
        self.assertNotIn("SK_SSO_HIDDEN_9999", err_out)
        self.assertIn("region=ap-guangzhou (configure)", err_out)
        self.assertIn('"Limit": 10', err_out)

        # 验证 cred 为 None 或非字典时，STS 分支不会抛 AttributeError
        summary = debug._resolve_credential_summary(
            {"role_arn": "qcs::cam::uin/1:roleName/r", "role_session_name": "s"},
            explicit_profile=True,
            cred_path="/tmp/none",
            cred=None,
            skip_sign=False,
        )
        self.assertIn("sts-assume-role", summary)
        self.assertIn("secretId=<unset>", summary)

    def test_generic_action_caller_stdout_clean_json_with_debug_on_stderr(self):
        with open(os.path.join(self.cli_dir, "default.configure"), "w") as f:
            json.dump({
                OptionsDefine.SysParam: {"region": "ap-guangzhou", "output": "json"},
                "sts": {"version": "2018-08-13", "endpoint": "sts.tencentcloudapi.com"},
            }, f)

        class _FakeCommonClient(object):
            _sdkVersion = "SDK_PYTHON_TEST"

            def __init__(self, service, version, cred, region, cpf):
                pass

            def call_json(self, action, params, options=None):
                sdk_log = logging.getLogger(debug.SDK_LOGGER_NAME)
                sdk_log.debug(
                    "SendRequest: Host: sts.tencentcloudapi.com\nMethod: POST\nUri: /\nHeader: X-TC-Action: %s\nData: {}\n"
                    % action
                )
                sdk_log.debug(
                    "GetResponse: HTTP/1.1 200 OK\nContent-Type: application/json\n\n"
                    "{\"Response\":{\"AccountId\":\"10001\",\"RequestId\":\"req-clean\"}}"
                )
                return {"Response": {"AccountId": "10001", "RequestId": "req-clean"}}

        self.addCleanup(debug.disable_debug)
        debug.setup_from_args(["sts", "GetCallerIdentity", "--debug"])
        caller = GenericActionCaller("sts", "GetCallerIdentity", skip_sign=True)
        g_vars = {
            OptionsDefine.SecretId: None,
            OptionsDefine.SecretKey: None,
            OptionsDefine.Token: None,
            OptionsDefine.RoleArn.replace("-", "_"): None,
            OptionsDefine.RoleSessionName.replace("-", "_"): None,
            OptionsDefine.UseCVMRole.replace("-", "_"): False,
            OptionsDefine.Profile: None,
            OptionsDefine.Region: "ap-guangzhou",
            OptionsDefine.Endpoint: None,
            OptionsDefine.Output: "json",
            OptionsDefine.Filter: None,
            OptionsDefine.Language: None,
            OptionsDefine.Timeout: None,
            OptionsDefine.HttpsProxy.replace("-", "_"): None,
            OptionsDefine.RequestClient.replace("-", "_"): None,
            OptionsDefine.Waiter: None,
            OptionsDefine.Version: None,
            OptionsDefine.ServiceVersion: "2018-08-13",
            OptionsDefine.Debug: True,
        }
        with mock.patch("tccli.action_caller.CommonClient", _FakeCommonClient):
            caller({}, g_vars)

        sys.stdout.flush()
        raw_stdout = self.stdout.getvalue() if six.PY2 else self.stdout_buf.getvalue().decode("utf-8")
        self.assertEqual(json.loads(raw_stdout)["RequestId"], "req-clean")
        self.assertIn(">>> SendRequest:", self.stderr.getvalue())
        self.assertIn("<<< GetResponse", self.stderr.getvalue())

    def test_clicommand_handles_leading_debug_as_alias_and_service_version(self):
        cli = CLICommand()
        cmap = cli._get_command_map()
        if "autoscaling" in cmap:
            self.assertIs(cmap["as"], cmap["autoscaling"])
            self.assertEqual(cmap["as"]._service_name, "autoscaling")

        if "cvm" in cmap:
            with self.assertRaises(Exception) as ctx:
                cli(["--debug", "cvm", "DescribeRegions", "--version", "9999-01-01"])
            self.assertIn("9999-01-01", str(ctx.exception))

        captured = {}
        if "cvm" in cmap:
            with mock.patch.object(
                ServiceCommand,
                "__call__",
                autospec=True,
                side_effect=lambda sc, rem, pg: captured.update(svc=sc._service_name, profile=pg.profile, rem=rem),
            ):
                cli(["--debug", "--profile", "as", "cvm", "DescribeRegions"])
            self.assertEqual(captured.get("svc"), "cvm")
            self.assertEqual(captured.get("profile"), "as")
            self.assertEqual(captured.get("rem"), ["DescribeRegions"])


class TestOAuthAndSSODebugAndPollFolding(_DebugStderrTestCase):
    """验证 OAuth/SSO 认证请求调试输出、密钥脱敏及 SSO 登录轮询折叠。"""

    def test_oauth_get_temp_cred_logs_masked_secrets_in_debug_mode(self):
        debug.enable_debug()
        resp = mock.Mock(status_code=200)
        resp.json.return_value = {
            "SecretId": "AKID_OAUTH_VISIBLE_1111",
            "SecretKey": "SK_OAUTH_HIDDEN_2222",
            "Token": "TOK_OAUTH_HIDDEN_3333",
            "ExpiresAt": 1999999999,
        }
        with mock.patch.object(oauth.requests, "post", return_value=resp):
            cred = oauth.get_temp_cred("ACCESS_TOKEN_HIDDEN_4444", "cn")

        self.assertEqual(cred["secretId"], "AKID_OAUTH_VISIBLE_1111")
        err_out = self.stderr.getvalue()
        self.assertIn(">>> Auth HTTP POST", err_out)
        self.assertIn("<<< Auth HTTP Response", err_out)
        self.assertNotIn("AKID_OAUTH_VISIBLE_1111", err_out)
        self.assertIn("*" * 16 + "1111", err_out)
        self.assertNotIn("ACCESS_TOKEN_HIDDEN_4444", err_out)
        self.assertNotIn("SK_OAUTH_HIDDEN_2222", err_out)
        self.assertNotIn("TOK_OAUTH_HIDDEN_3333", err_out)

    def test_sso_check_login_state_folds_repeated_not_found_polls(self):
        debug.enable_debug()
        not_found_resp = mock.Mock(status_code=200)
        not_found_resp.json.return_value = {"Status": "NotFound"}

        finished_resp = mock.Mock(status_code=200)
        finished_resp.json.return_value = {
            "Status": "Finished",
            "Token": {
                "State": "st-1",
                "Token": "SSO_LOGIN_TOKEN_SECRET_9876",
                "Site": "cn",
            },
        }

        with mock.patch.object(
            sso.requests, "post",
            side_effect=[not_found_resp, not_found_resp, not_found_resp, finished_resp],
        ):
            for _ in range(4):
                sso.check_login_state("st-1")

        err_out = self.stderr.getvalue()
        self.assertEqual(err_out.count("Status=NotFound"), 1)
        self.assertIn("(after 3 NotFound polls)", err_out)
        self.assertNotIn("SSO_LOGIN_TOKEN_SECRET_9876", err_out)
        self.assertIn("*" * 16 + "9876", err_out)


class TestMainExceptionTraceback(_DebugStderrTestCase):
    """验证 main() 仅在开启调试模式时向 stderr 打印完整异常堆栈。"""

    def _run_main_with_error(self, argv, exc):
        import tccli.log as log_mod

        class _DummyStdout(object):
            encoding = "utf-8"

            def __init__(self):
                self.buffer = io.BytesIO()

        with mock.patch.object(log_mod, "init", return_value=mock.Mock()):
            with mock.patch.object(sys, "stdout", _DummyStdout()):
                main_mod = importlib.import_module("tccli.main")

        with mock.patch.dict(os.environ, {}, clear=False):
            os.environ.pop("TCCLI_DEBUG", None)
            with mock.patch.object(sys, "argv", argv):
                with mock.patch.object(main_mod, "CLICommand") as cmd_cls:
                    cmd_cls.return_value.side_effect = exc
                    rc = main_mod.main()
        return rc, self.stderr.getvalue()

    def test_no_traceback_without_debug(self):
        rc, err_out = self._run_main_with_error(
            ["tccli", "cvm", "DescribeRegions"],
            ConfigurationError("bad config"),
        )
        self.assertEqual(rc, 255)
        self.assertEqual(err_out, "bad config\n")

    def test_full_traceback_printed_with_debug_flag(self):
        rc, err_out = self._run_main_with_error(
            ["tccli", "cvm", "DescribeRegions", "--debug"],
            UnknownArgumentError("unknown --foo"),
        )
        self.assertEqual(rc, 255)
        self.assertIn("unknown --foo", err_out)
        self.assertIn("Exception traceback:", err_out)
        self.assertIn("UnknownArgumentError", err_out)


if __name__ == "__main__":
    unittest.main()
