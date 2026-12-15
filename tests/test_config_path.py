# -*- coding: utf-8 -*-
import os
import shutil
import tempfile
import unittest

try:
    from unittest import mock
except ImportError:
    import mock

import tccli.config_path as config_path


class TestGetTccliHome(unittest.TestCase):
    def setUp(self):
        self.home = tempfile.mkdtemp()
        self.env_patcher = mock.patch.dict(os.environ, {}, clear=True)
        self.env_patcher.start()
        def fake_expanduser(path):
            if path == '~':
                return self.home
            if path.startswith('~/'):
                return os.path.join(self.home, path[2:])
            return path
        self.expanduser_patcher = mock.patch(
            'tccli.config_path.os.path.expanduser', side_effect=fake_expanduser)
        self.expanduser_patcher.start()

    def tearDown(self):
        self.expanduser_patcher.stop()
        self.env_patcher.stop()
        shutil.rmtree(self.home, ignore_errors=True)

    def patch_platform(self, platform):
        return mock.patch.object(config_path.sys, 'platform', platform)

    def test_explicit_override_has_highest_priority(self):
        os.environ['TCCLI_CONFIG_HOME'] = '~/custom-tccli'
        os.environ['XDG_CONFIG_HOME'] = os.path.join(self.home, 'xdg')
        os.environ['APPDATA'] = os.path.join(self.home, 'appdata')
        with self.patch_platform('win32'):
            self.assertEqual(config_path.get_tccli_home(),
                             os.path.join(self.home, 'custom-tccli'))

    def test_windows_uses_appdata(self):
        appdata = os.path.join(self.home, 'AppData', 'Roaming')
        os.environ['APPDATA'] = appdata
        with self.patch_platform('win32'):
            self.assertEqual(config_path.get_tccli_home(),
                             os.path.join(appdata, 'tccli'))

    def test_windows_without_usable_appdata_uses_config_root(self):
        os.environ['APPDATA'] = 'relative-appdata'
        with self.patch_platform('win32'):
            self.assertEqual(config_path.get_tccli_home(),
                             os.path.join(self.home, '.config', 'tccli'))

    def test_macos_uses_application_support(self):
        with self.patch_platform('darwin'):
            self.assertEqual(config_path.get_tccli_home(),
                             os.path.join(self.home, 'Library', 'Application Support', 'tccli'))

    def test_linux_uses_absolute_xdg_config_home(self):
        xdg = os.path.join(self.home, 'xdg')
        os.environ['XDG_CONFIG_HOME'] = xdg
        with self.patch_platform('linux'):
            self.assertEqual(config_path.get_tccli_home(), os.path.join(xdg, 'tccli'))

    def test_linux_ignores_relative_xdg_config_home(self):
        os.environ['XDG_CONFIG_HOME'] = 'relative-xdg'
        with self.patch_platform('linux'):
            self.assertEqual(config_path.get_tccli_home(),
                             os.path.join(self.home, '.config', 'tccli'))

    def test_linux_defaults_to_dot_config(self):
        with self.patch_platform('linux'):
            self.assertEqual(config_path.get_tccli_home(),
                             os.path.join(self.home, '.config', 'tccli'))

    def test_existing_legacy_directory_does_not_change_result(self):
        legacy = os.path.join(self.home, '.tccli')
        os.makedirs(legacy)
        with self.patch_platform('linux'):
            self.assertEqual(config_path.get_tccli_home(),
                             os.path.join(self.home, '.config', 'tccli'))


class TestMigrateLegacyConfig(unittest.TestCase):
    def setUp(self):
        self.home = tempfile.mkdtemp()
        self.legacy = os.path.join(self.home, '.tccli')
        self.target = os.path.join(self.home, 'new-config')

    def tearDown(self):
        shutil.rmtree(self.home, ignore_errors=True)

    def write_file(self, path, content):
        parent = os.path.dirname(path)
        if not os.path.isdir(parent):
            os.makedirs(parent)
        with open(path, 'w') as f:
            f.write(content)

    def test_copies_files_and_skips_existing(self):
        self.write_file(os.path.join(self.legacy, 'default.configure'), 'new')
        self.write_file(os.path.join(self.legacy, 'prod.credential'), 'cred')
        self.write_file(os.path.join(self.legacy, 'log', 'tccli.log'), 'log')
        self.write_file(os.path.join(self.target, 'default.configure'), 'keep')

        result = config_path.migrate_legacy_config(self.legacy, self.target)

        self.assertEqual(len(result['copied']), 2)
        self.assertEqual(len(result['skipped']), 1)
        self.assertTrue(os.path.exists(os.path.join(self.target, 'prod.credential')))
        self.assertTrue(os.path.exists(os.path.join(self.target, 'log', 'tccli.log')))
        with open(os.path.join(self.target, 'default.configure')) as f:
            self.assertEqual(f.read(), 'keep')

    def test_same_directory_raises_value_error(self):
        with self.assertRaises(ValueError):
            config_path.migrate_legacy_config(self.legacy, self.legacy)

    def test_missing_legacy_directory_returns_empty_result(self):
        result = config_path.migrate_legacy_config(self.legacy, self.target)
        self.assertEqual(result['copied'], [])
        self.assertEqual(result['skipped'], [])


if __name__ == '__main__':
    unittest.main()
