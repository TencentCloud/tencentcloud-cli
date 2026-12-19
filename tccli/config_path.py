# -*- coding: utf-8 -*-
import os
import shutil
import sys

LEGACY_HOME_NAME = ".tccli"


def _user_config_root():
    """Return the platform-specific root for user configuration files."""
    home = os.path.expanduser("~")

    if sys.platform == "win32":
        appdata = os.environ.get("APPDATA")
        if appdata and os.path.isabs(appdata):
            return appdata
        return os.path.join(home, ".config")

    if sys.platform == "darwin":
        return os.path.join(home, "Library", "Application Support")

    xdg_config_home = os.environ.get("XDG_CONFIG_HOME")
    if xdg_config_home and os.path.isabs(xdg_config_home):
        return xdg_config_home
    return os.path.join(home, ".config")


def get_tccli_home():
    """Return the tccli configuration root directory.

    Resolution order:
    1. TCCLI_CONFIG_HOME environment variable (highest priority)
    2. Windows: %APPDATA%/tccli
    3. macOS: ~/Library/Application Support/tccli
    4. Linux and other platforms: $XDG_CONFIG_HOME/tccli or ~/.config/tccli

    The legacy ~/.tccli directory is never selected by this function. Use
    migrate_legacy_config() to copy legacy files once.
    """
    env_home = os.environ.get("TCCLI_CONFIG_HOME")
    if env_home:
        if env_home.startswith("~"):
            return os.path.expanduser(env_home)
        return env_home
    return os.path.join(_user_config_root(), "tccli")


def get_legacy_tccli_home():
    """Return the legacy ~/.tccli directory used by older tccli versions."""
    return os.path.join(os.path.expanduser("~"), LEGACY_HOME_NAME)


def _copy_migration_file(src, dst, copied, skipped):
    if os.path.exists(dst):
        skipped.append(dst)
        return
    parent = os.path.dirname(dst)
    if parent and not os.path.isdir(parent):
        os.makedirs(parent)
    shutil.copy2(src, dst)
    copied.append(dst)


def migrate_legacy_config(legacy_home=None, target_home=None):
    """Copy files from the legacy directory to the current config directory.

    Existing files are never overwritten. The function returns a dict with the
    paths it copied and the paths it skipped.
    """
    legacy_home = legacy_home or get_legacy_tccli_home()
    target_home = target_home or get_tccli_home()
    legacy_key = os.path.normcase(os.path.abspath(legacy_home))
    target_key = os.path.normcase(os.path.abspath(target_home))
    if legacy_key == target_key:
        raise ValueError("Legacy and target config directories are the same: %s" % legacy_home)

    copied = []
    skipped = []
    if not os.path.isdir(legacy_home):
        return {"copied": copied, "skipped": skipped, "legacy_home": legacy_home,
                "target_home": target_home}

    if not os.path.isdir(target_home):
        os.makedirs(target_home)

    for name in sorted(os.listdir(legacy_home)):
        src = os.path.join(legacy_home, name)
        dst = os.path.join(target_home, name)
        if os.path.isdir(src):
            for root, dirs, files in os.walk(src):
                rel_root = os.path.relpath(root, src)
                dest_root = dst if rel_root == "." else os.path.join(dst, rel_root)
                if not os.path.isdir(dest_root):
                    os.makedirs(dest_root)
                for filename in sorted(files):
                    _copy_migration_file(os.path.join(root, filename),
                                         os.path.join(dest_root, filename), copied, skipped)
        elif os.path.isfile(src):
            _copy_migration_file(src, dst, copied, skipped)

    return {"copied": copied, "skipped": skipped, "legacy_home": legacy_home,
            "target_home": target_home}
