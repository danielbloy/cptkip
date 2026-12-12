import sys
from pathlib import Path

import cptkip.core.logging as logging

# cptkip.config.configuration is imported inside the test, with this directory's
# config.py/device.py fixtures, and removed again afterwards, in the same way as
# tests/cptkip/config/test_configuration.py, so that it can't leak into other tests.
_FIXTURE_DIR = str(Path(__file__).parent)
_MODULES_TO_RELOAD = ("config", "device", "cptkip.config.configuration")


class TestReport:

    def test_report_prints_and_is_unloaded_again(self, monkeypatch, capsys) -> None:
        """
        configuration.report() loads cptkip.config._report only while it prints, then
        unloads it, so the report doesn't stay in RAM after start-up.
        """
        monkeypatch.syspath_prepend(_FIXTURE_DIR)
        for name in _MODULES_TO_RELOAD:
            monkeypatch.delitem(sys.modules, name, raising=False)

        original_level = logging.LEVEL
        try:
            # The fixture device.py sets DEBUG, so importing prints the report.
            import cptkip.config
            import cptkip.config.configuration as configuration
            assert "Config file loaded." in capsys.readouterr().out
            assert "cptkip.config._report" not in sys.modules
            assert not hasattr(cptkip.config, "_report")

            # Calling it directly prints the same report and unloads it again.
            configuration.report()
            output = capsys.readouterr().out
            assert "Config file loaded." in output
            assert "Device file loaded." in output
            assert "LED not configured" in output
            assert "cptkip.config._report" not in sys.modules
            assert not hasattr(cptkip.config, "_report")
        finally:
            logging.set_log_level(original_level)
            for name in _MODULES_TO_RELOAD:
                monkeypatch.delitem(sys.modules, name, raising=False)
