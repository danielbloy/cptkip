# Desktop-only environment detection, used by cptkip.core.environment.
#
# This lives in its own module so that its code and strings are never loaded into
# RAM on a microcontroller: environment only imports it when it is not running on
# CircuitPython. Like environment, THIS FILE SHOULD NOT IMPORT ANY OTHER FILE IN
# THE TOOLKIT.
#
import os
import sys

# NOTE: We cannot simply try and import adafruit_blinka and check for that as
#       we make use of blinka even when pins are not available. Therefore, we
#       check for one of the environment variables that Blinka uses to select a
#       USB/desktop pin backend first. CPTKIP_PINS=1 can be set to opt in on
#       other Blinka platforms, such as a Raspberry Pi or other single board
#       computer, where Blinka needs no environment variable.
_BLINKA_ENVIRONMENT_VARIABLES = (
    "BLINKA_U2IF", "BLINKA_FT232H", "BLINKA_FT2232H", "BLINKA_FT4232H",
    "BLINKA_MCP2221", "BLINKA_GREATFET", "CPTKIP_PINS")

_CI_ENVIRONMENT_VARIABLES = (
    "CI", "TRAVIS", "CIRCLECI", "GITLAB_CI", "GITHUB_ACTIONS", "GITHUB_RUN_ID")


def detect() -> tuple[bool, bool, bool, bool, bool, bool]:
    """
    Works out the desktop environment. Everything is read when this is called, not
    when the module is imported, so reloading cptkip.core.environment (as the tests
    do) re-evaluates it.

    :return: (is_running_on_linux, is_running_on_mac, is_running_on_windows,
        is_running_in_ci, is_running_under_test, are_pins_available)
    """
    linux = sys.platform in ("linux", "linux2")
    mac = sys.platform == "darwin"
    windows = sys.platform == "win32"

    pins = False
    if any(os.getenv(name) == "1" for name in _BLINKA_ENVIRONMENT_VARIABLES):
        try:
            # If this works, we assume this means that we have access to pins through
            # Blinka on a Desktop. Blinka raises errors other than ImportError (e.g.
            # NotImplementedError or RuntimeError) when no supported board is found.
            # noinspection PyPackageRequirements
            import board  # noqa: F401

            pins = True

        except Exception:
            pins = False

    under_test = 'unittest' in sys.modules.keys()

    # When running under a CI system, the environment is forced to a Linux desktop
    # without pins, whatever the machine has.
    in_ci = any(os.getenv(name) is not None for name in _CI_ENVIRONMENT_VARIABLES)
    if in_ci:
        linux = True
        mac = False
        windows = False
        pins = False

    return linux, mac, windows, in_ci, under_test, pins
