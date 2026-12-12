# Changelog

## 0.3.6 - Stable

A correctness and memory release that addresses most of the findings in `analysis-report.md`.
Nearly all changes are fixes and keep the existing API, but please read the behaviour changes
before upgrading.

Three new files must be copied onto devices along with the rest of the package:
`cptkip/task/trigger.py`, `cptkip/network/settings.py` and `cptkip/config/_report.py`.
`cptkip/core/_desktop_environment.py` and `cptkip/device/_desktop_pixels.py` are only used
on a computer, and are not needed on a device.

### Behaviour changes

* `cptkip.config` now only prints its start-up report ("Config file loaded.", the configured
  pins, ...) when the final `LOG_LEVEL` is `INFO` or more verbose. Applications running at the
  default `WARNING` level start silently. Call `configuration.report()` to print it at any time.
* `cptkip.config` now provides defaults for the hardware settings, so the `cptkip.zero` helpers no
  longer raise `AttributeError` when `config.py` omits one. `LED_PIN`, `BUTTON_PIN`, `BUZZER_PIN`,
  `PIXELS_PIN` and the `I2S_*` pins default to `None`, `LED_INVERT` to `False`, `BUTTON_PULLUP` to
  `True` and `PIXELS_COUNT` to `1`.
* The `cptkip.zero` helpers only use the config value when an argument is `None`. Previously
  `create_button_pin(pullup=False)`, `create_led_pin(invert=False)` and `create_pixels(count=0)`
  silently used the config value instead.
* `triggered_events_task` and `triggered_events_task_async` now fire events in time order, with
  events that share a time firing in the order given. Previously, events due on the same tick fired
  in list order.
* `Melody.reset()` always returns to the first note. A melody created with `paused=True` and then
  resumed now starts at note 0, instead of briefly playing the last note first.
* `Led[i]` returns integer RGB values rather than floats, and packed colours above `0xFFFFFF` are
  masked to 24 bits.
* `Audio.play()` stops the output before switching to the new file.
* `pip install cptkip` now installs the desktop dependencies: `adafruit-circuitpython-debouncer`,
  `adafruit-circuitpython-led-animation`, `adafruit-circuitpython-neopixel`, `psutil` and
  `requests`. Devices are unaffected and still use the libraries in `CircuitPython/<version>/lib`.

### Fixes

* Packaging: wheels and non-editable installs contained only `cptkip/__init__.py`. They now include
  every subpackage and `mp3.mp3`. The invalid `5 - Stable` classifier, which PyPI rejects, is now
  `5 - Production/Stable`.
* `Melody`: the first note was cut short after `reset()` while paused, which happened on every loop
  of a `MelodySequence`. Resuming a finished melody no longer replays its last note.
* `Melody` note parsing: `Cb`, `Fb`, `E#` and `B#` are accepted, with the octave change (`Cb5`
  equals `B4`). Octaves can have more than one digit. A malformed note raises `ValueError` instead of
  `IndexError`.
* `Buzzer.volume` no longer restarts the last tone when the buzzer is idle.
* `deinit()` on `InputPin`, `OutputPin` and `PwmPin` can be called more than once. With real pins, a
  second call used to raise `AttributeError`.
* `Audio` closes the previous file on each `play()` and the last file on `deinit()`, instead of
  leaking file handles. The placeholder `mp3.mp3` is found relative to the package, so `cptkip` now
  also works from `/lib`. Missing MP3 support raises a clear `ValueError` instead of `NameError`.
* `periodic_task` calculates its period with integer maths, avoiding drift from CircuitPython's
  30-bit floats. Very high frequencies no longer hang, and missed periods after a stall are skipped
  in one step.
* `triggered_events_task`: an empty event tuple raises the documented `ValueError`, and the sync
  handler no longer calls `end` twice.
* `duration_limiter` uses `time.monotonic()` instead of `time.time()`. It is no longer affected by
  clock changes, and is accurate to less than a second on CircuitPython.
* `biplane`: responses no longer share one headers dict, and the `listen_on` defaults are resolved
  when called rather than at import. An over-long start line is now rejected. Accepted client
  sockets are non-blocking, so an idle client can't stall the server on Linux.
* `environment`: a Blinka board import error is treated as "no pins" instead of crashing the import
  of `cptkip.core`.
* The desktop memory report no longer ends with a stray `Total:`.
* The triggered task error message refers to the `begin`, `func` and `end` parameters.

### Performance and memory

* `BuzzerPin` creates one variable-frequency `PWMOut` and reuses it, instead of re-creating it for
  every note.
* The async `periodic_task` and `memory_monitor_task` sleep until they are next due, instead of
  busy-waiting with 1 µs sleeps. Sleeps are capped so that `continue_func` is still checked
  regularly.
* `triggered_events_task` sorts its events once and allocates nothing per tick or per trigger.
* `log.stacktrace()` returns immediately unless the log level is `DEBUG`, so `reliable_runner` no
  longer formats a traceback for every exception it handles.
* `Flicker.draw()` uses integer maths. The RP2040 has no FPU.
* `cpu.info()` reads each hardware property once instead of twice.
* `Trigger` is defined once, in the new `cptkip.task.trigger`, and re-exported from the four
  triggered task modules, so existing imports keep working.
* `cptkip.zero.led` and `cptkip.zero.pixels` only import `adafruit_led_animation` when
  `stop_animation()` is called.
* `Led[i] = colour` parses the colour once instead of twice.
* Code that only runs on a computer is no longer loaded on a microcontroller. The desktop
  detection in `cptkip.core.environment` (platform, Blinka pins and CI) has moved to
  `cptkip.core._desktop_environment`, and the desktop `Pixels` stand-in to
  `cptkip.device._desktop_pixels`. Both are only imported on a computer.
* The configuration report has moved to `cptkip.config._report`, which `configuration.report()`
  imports only while it prints and then unloads, so the report no longer stays in RAM after
  start-up. `configuration.report()` works as before.

### New features

* `Button`: `long_duration_ms` (default 2000), a `click_count` attribute for telling a double-click
  from a triple-click, and `press`/`release` callbacks.
* `Queue(audio, loop=True)` repeats the queue until `cancel()` is called.
* `memory_monitor_task` accepts fractional frequencies, for example `report_frequency=1/60` to report
  once a minute. A tick that reports no longer also takes a separate sample.
* `cptkip.network.settings`: `wifi_credentials()` falls back to CircuitPython's standard
  `CIRCUITPY_WIFI_SSID`/`CIRCUITPY_WIFI_PASSWORD`. `connect_wifi()` reuses an existing connection.
  Both are used by `cptkip.network.requests` and `biplane`.
* `environment`: `is_running_on_linux()`, `is_running_on_mac()` and `is_running_on_windows()`. Pin
  detection also recognises the `BLINKA_FT232H`, `BLINKA_FT2232H`, `BLINKA_FT4232H`,
  `BLINKA_MCP2221` and `BLINKA_GREATFET` variables, and `CPTKIP_PINS=1` for Raspberry Pi and other
  single-board computers.
* The desktop `Pixels` stub keeps the colours written to it, so tests and desktop runs can check
  animation output.

### Validation and development

* The `validate/` harness reports PASS/SKIP/FAIL per module with a summary, and every driver exits
  non-zero on failure. Hardware that isn't configured is skipped rather than stopping the run. Rates
  are calculated from the measured time, and on desktop each module reports process RSS.
  `REPORT_FREQUENCY` defaults to 1.
* New validation scripts: `melody_controls`, `buzzer_beeps`, `audio_queue_controls`,
  `output_pin_toggle`, `limiters`, and `validate_zero.py`, which builds each device purely from
  `config.py`.
* The task validation scripts make meaningful asserts, and the reliable runner validation fails a
  few times and then succeeds instead of failing on every call.
* Network validation: the client makes one request per second and is skipped in CI, and the server
  check confirms the local server answers.
* `validate/performance` calculates rates from the measured time.
  `microcontrollers/compare_results.py` compares two performance result files and flags memory and
  speed regressions.
* CI builds the wheel and imports it in a clean virtual environment. The flake8 hard gate covers
  `examples/`, `validate/` and `tests/` as well as `cptkip/`. The example tests run with `CI` set, so
  they also pass locally.
* Added the user documentation site, built with Zensical.
* `requirements.txt` is UTF-8 (it was UTF-16), and the unused `toml` entry has been removed.

## 0.3.5 - Stable

Improved `cptkip/zero` to optionally accept pins.

## 0.3.4 - Stable

Moved `count_limiter` and `duration_limiter` from `test.utilities` into `cptkip.task.limiters` to
make them more widely available.

Added new runners (`reliable_runner` and `reliable_runner_async`) into `cptkip.task` to provide
handling and restarting of tasks when exceptions are raised.

Added support for `continue_func` to `basic_runner` and `basic_runner_async` in a backwardly
compatible way.

Both `basic_runner_async` and `reliable_runner_async` now complete when all tasks are finished
when a `continue_func` is used.

The packaged releases now have the version number placed in the `__init__.py` file.

## 0.3.3 - Stable

Added the `triggered_events_task.py` task which allows for a trigger to instantiate timed events.
This also includes a slight behaviour change to `triggered_task.py` and `triggered_task_async.py`
where the `end` callback is called now if there is an early exit.

## 0.3.2 - Beta

Added the `toggle()` method to `OutputPin`, `BuzzerPin` and `Led` to make it easier to alternate
states. Also reduced the runtime of the examples to save CI build time.

## 0.3.1 - Beta

Following the guide here, created a way to cross-compile using mpy-cross which reduces the size of
the `cptkip` directory from over 100Kb down to 30Kb:

* https://learn.adafruit.com/creating-and-sharing-a-circuitpython-library

## 0.3.0 - Beta, breaking change to `cptkip/task/basic_runner.py` and

`cptkip/task/basic_runner_async.py`

Rather than accept a list of functions, the `run()` use *args. The migration is trivial, simply
remove the square brackets from an invocation, so in the following example:

```python
import cptkip.task.basic_runner as runner


def one() -> bool:
    return True


def two() -> bool:
    return True


runner.run([one, two])
```

```python
runner.run([one, two])
```

Becomes:

```python
runner.run(one, two)
```

## 0.2.3 - Beta

Added support for with...resources statements for pins and devices.

## 0.2.2 - Beta

Added support for triggered tasks (sync and async).

## 0.2.1 - Beta

Contains a minor change to the output of the details from the memory logging. No functional changes.

## 0.2.0 - Beta, breaking change to for `cptkip/device/pwm_audio.py`

Renamed `cptkip/device/pwm_audio.py` to `cptkip/device/audio.py` as it contains support for I2S
audio as well as PWM audio. This is a breaking change. The Audio class no longer takes a pin object
(for PWM) but an
audio_out so that it can be used with PWM or I2S. Two convenience functions (`PwmAudio` and
`I2sAudio`) have been added
to make it trivial to create the correct audio type.
Existing code can easily be migrated through a simple change to the import statement from:

```python
from cptkip.device.pwm_audio import Audio, Queue
```

to

```python
from cptkip.device.audio import PwmAudio as Audio, Queue
```

Implemented the network stack, using a vendored version of Biplane for the server and abstracted the
requests package to provide portability between Python and circuitPython. Also introduced
`cptkip.zero` to make it simpler to use devices using the standard conventions used in the default
configuration file.

## 0.1.3 - Beta

Used claude to do an analysis of the code base, making a small range of bug fixes and documentation
updates whilst maintaining backwards compatibility.

## 0.1.2 - Beta

Removed CircuitPython device images from the project (the Adafruit libs have been kept). Overhaul of
how the on-device validate scripts work to make it easier to run and identify issues. Added a
relatively simple memory monitor task to assist with on device performance tuning. Some small
performance improvements were made to the basic runner. Support was added for device.py to be loaded
after config.py allowing for more flexibility for separating application configuration from device
configuration. Overhauled the validation tests to be more comprehensive but also allow for automated
performance testing.

## 0.1.1 - Beta

Version 0.1.1 contains a small number of bug fixes but mostly contains improvements to the structure
of the project outside the core functionality. The examples have been updated and expanded as well
as now running automatically in CI for each commit.

## 0.1.0 - Beta

Version 0.1.0 contains a broad range of basic functionality covering environment, logging, buttons,
LEDs, NeoPixels, buzzers and PWM audio. Also included are task runners (async and sync). The initial
code was based off the
`pico-interactive` project and has been used itself in several coding club projects.
