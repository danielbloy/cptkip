# This file sets up some variables that are determined from the environment
# that the code is being executed in to allow various parts of the program
# to selectively run based on what is available to it.
#
# THIS FILE SHOULD NOT IMPORT ANY OTHER FILE IN THE TOOLKIT, apart from the private
# cptkip.core._desktop_environment, which itself imports nothing from the toolkit.
#
import sys

# This is the recommended way to check for CircuitPython
# (see https://docs.circuitpython.org/en/latest/docs/library/sys.html#sys.implementation)
__is_running_on_microcontroller: bool = sys.implementation.name == "circuitpython"

if __is_running_on_microcontroller:
    # On a microcontroller everything is known, and pins are always available.
    __is_running_on_linux: bool = False
    __is_running_on_mac: bool = False
    __is_running_on_windows: bool = False
    __is_running_in_ci: bool = False
    __is_running_under_test: bool = False
    __are_pins_available: bool = True

else:
    # We are running on a desktop type environment (Windows, Linux or Mac). The
    # detection (platform, Blinka pins and CI) lives in its own module so that its
    # code and strings are never loaded into RAM on a microcontroller.
    from cptkip.core._desktop_environment import detect

    (__is_running_on_linux, __is_running_on_mac, __is_running_on_windows,
     __is_running_in_ci, __is_running_under_test, __are_pins_available) = detect()

    del detect


def is_running_in_ci() -> bool:
    """
    Returns whether the code is running in the CI system (GitHub actions).
    When running in CI, the environment is forced to Desktop without pins.
    """
    return __is_running_in_ci


def is_running_under_test() -> bool:
    """
    Returns whether the code is running under test. This will always be true
    when running in the CI system.
    """
    return is_running_in_ci() or __is_running_under_test


def is_running_on_microcontroller() -> bool:
    """
    Returns whether the code is running on a microcontroller or not.
    """
    return __is_running_on_microcontroller


def is_running_on_desktop() -> bool:
    """
    Returns whether the code is running on a desktop (Windows, Linux or
    Mac) or not.
    """
    return not __is_running_on_microcontroller


def is_running_on_linux() -> bool:
    """
    Returns whether the code is running on a Linux desktop (always True in CI).
    """
    return __is_running_on_linux


def is_running_on_mac() -> bool:
    """
    Returns whether the code is running on a Mac desktop.
    """
    return __is_running_on_mac


def is_running_on_windows() -> bool:
    """
    Returns whether the code is running on a Windows desktop.
    """
    return __is_running_on_windows


def are_pins_available() -> bool:
    """
    Returns whether pins are available or not. This will be true when the code is
    running in one of the following environment:
    * On an actual microcontroller.
    * On a desktop with Blinka or equivalent available (selected by one of the Blinka
      environment variables such as BLINKA_U2IF=1, or CPTKIP_PINS=1).
    """
    return __are_pins_available


def report() -> None:
    """
    Produces a simple report of the environment the code is running in.
    """
    if is_running_in_ci():
        print("Running in CI")

    running_on = "microcontroller" if is_running_on_microcontroller() else sys.platform
    pins_available = "are" if are_pins_available() else "are not"

    # print() with multiple args avoids the temporary string an f-string would
    # allocate; this runs on every `cptkip.core` import.
    print("Running on", running_on + ".", "Pins", pins_available, "available.")
