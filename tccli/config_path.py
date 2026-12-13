# -*- coding: utf-8 -*-
import os
import sys


def get_tccli_home():
    """Return the tccli configuration root directory.

    Resolution order:
    1. TCCLI_CONFIG_HOME environment variable (highest priority)
    2. ~/.tccli if it already exists (backward compatibility)
    3. Windows: %APPDATA%/tccli
    4. Other platforms: ~/.tccli

    Returns:
        str: Absolute path to the tccli config directory.
    """
    env_home = os.environ.get("TCCLI_CONFIG_HOME")
    if env_home:
        return env_home

    home = os.path.expanduser("~")
    legacy_path = os.path.join(home, ".tccli")

    # Backward compatibility: use legacy path if it already exists
    if os.path.isdir(legacy_path):
        return legacy_path

    # Windows: prefer APPDATA over home directory
    if sys.platform == "win32":
        appdata = os.environ.get("APPDATA")
        if appdata:
            return os.path.join(appdata, "tccli")

    return legacy_path