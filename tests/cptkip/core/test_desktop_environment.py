import importlib
import sys
import types

import cptkip.core.environment as environment
from cptkip.core._desktop_environment import detect

_VARIABLES = ("CI", "TRAVIS", "CIRCLECI", "GITLAB_CI", "GITHUB_ACTIONS", "GITHUB_RUN_ID",
              "BLINKA_U2IF", "BLINKA_FT232H", "BLINKA_FT2232H", "BLINKA_FT4232H",
              "BLINKA_MCP2221", "BLINKA_GREATFET", "CPTKIP_PINS")


def _clear(monkeypatch):
    for name in _VARIABLES:
        monkeypatch.delenv(name, raising=False)


class TestDesktopEnvironment:

    def test_detect_reads_the_environment_when_called(self, monkeypatch):
        """
        detect() must read everything when it is called, not when its module is
        imported, so that reloading cptkip.core.environment re-evaluates it.
        """
        _clear(monkeypatch)
        monkeypatch.setattr(sys, "platform", "darwin")
        assert detect() == (False, True, False, False, "unittest" in sys.modules, False)

        monkeypatch.setattr(sys, "platform", "win32")
        monkeypatch.setitem(sys.modules, "board", types.ModuleType("board"))
        monkeypatch.setenv("BLINKA_MCP2221", "1")
        linux, mac, windows, in_ci, _, pins = detect()
        assert (linux, mac, windows, in_ci, pins) == (False, False, True, False, True)

    def test_ci_forces_linux_without_pins(self, monkeypatch):
        _clear(monkeypatch)
        monkeypatch.setattr(sys, "platform", "win32")
        monkeypatch.setitem(sys.modules, "board", types.ModuleType("board"))
        monkeypatch.setenv("BLINKA_U2IF", "1")
        monkeypatch.setenv("CI", "true")
        linux, mac, windows, in_ci, _, pins = detect()
        assert (linux, mac, windows, in_ci, pins) == (True, False, False, True, False)


class TestEnvironmentOnMicrocontroller:
    """
    The point of cptkip.core._desktop_environment is that it is never loaded on a
    microcontroller. This simulates CircuitPython by patching sys.implementation.name
    and reloading cptkip.core.environment, then reloads it again to restore it.
    """

    def teardown_method(self):
        importlib.reload(environment)

    def test_desktop_detection_is_not_imported(self, monkeypatch):
        monkeypatch.setattr(sys.implementation, "name", "circuitpython")
        monkeypatch.delitem(sys.modules, "cptkip.core._desktop_environment", raising=False)
        monkeypatch.setenv("CI", "true")  # Ignored on a microcontroller.

        importlib.reload(environment)

        assert "cptkip.core._desktop_environment" not in sys.modules
        assert environment.is_running_on_microcontroller()
        assert not environment.is_running_on_desktop()
        assert environment.are_pins_available()
        assert not environment.is_running_in_ci()
        assert not environment.is_running_under_test()
        assert not environment.is_running_on_linux()
        assert not environment.is_running_on_mac()
        assert not environment.is_running_on_windows()
        monkeypatch.undo()
