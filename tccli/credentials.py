import json
import os

from tccli import debug, oauth, sso


def maybe_refresh_credential(profile):
    try:
        with open(cred_path_of_profile(profile), "r") as cred_file:
            cred = json.load(cred_file)
    except IOError:
        # file not found, don't check
        debug.debug_log("Credential check: %s not found, skip auto-refresh" % cred_path_of_profile(profile))
        return

    if cred.get("type", "") == "oauth":
        oauth.maybe_refresh_credential(profile)
        return

    if cred.get("type", "") == "sso":
        sso.maybe_refresh_credential(profile)
        return

    debug.debug_log("Credential check: type=%s (no auto-refresh needed)" % (cred.get("type") or "static"))


def cred_path_of_profile(profile):
    return os.path.join(os.path.expanduser("~"), ".tccli", profile + ".credential")
