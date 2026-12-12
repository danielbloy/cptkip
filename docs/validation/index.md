# Validation

The unit tests and examples run on a computer, where cptkip stands in for
the hardware. The scripts in the repository's `validate` folder check that
cptkip really works on a board. They drive real pins, so a person watches
and listens to check the results: the LED pulses, the buzzer beeps, the
button responds.

Each script also reports memory usage, and how many times a second its task
ran, so they show what each part of cptkip costs. See
[Performance](performance.md).

## Running validation on a board

1. Copy the `cptkip` folder to the root of the board. For memory figures
   that match what users see, copy the compiled `package/cptkip` made by
   [`package.py`](../development/packaging.md) rather than the source.
2. Copy the whole `validate` folder to the root of the board.
3. Make a `lib` folder in the root of the board.
4. Copy `config.py` from the root of the repository to the root of the
   board. This is the `config.py` next to the `cptkip` folder, not one
   inside it. Copy a [`device.py`](microcontrollers.md) too, if your board
   has one.
5. Copy the contents of `CircuitPython/<version>/lib` into `lib` on the
   board, for your version of CircuitPython.
6. For the network scripts, put your Wi-Fi details in the board's
   `settings.toml`, as `CIRCUITPY_WIFI_SSID` and `CIRCUITPY_WIFI_PASSWORD`
   or as `WIFI_SSID` and `WIFI_PASSWORD`.
7. Run one of the validate scripts, for example with
   [Thonny](https://thonny.org/).

## The scripts

| Script                   | Validates                                                                         |
|--------------------------|-----------------------------------------------------------------------------------|
| `validate_all.py`        | Everything below except performance, in dependency order.                         |
| `validate_core.py`       | The environment, logging, configuration and CPU.                                  |
| `validate_task.py`       | Every runner and task, sync and async, including the memory monitor.              |
| `validate_pin.py`        | Output, input, PWM and buzzer pins.                                               |
| `validate_device.py`     | Button, LED, pixels, buzzer, melody, PWM audio and I2S audio.                     |
| `validate_animation.py`  | The `Flicker` animation.                                                          |
| `validate_network.py`    | The web server and web requests.                                                  |
| `validate_zero.py`       | The `zero` helpers, making each configured device purely from `config.py`. A quick check of a board's configuration. |
| `validate_performance.py`| Memory and speed of each module. See [Performance](performance.md).               |

Each top-level script runs a list of modules from the subfolders of
`validate`. For each module, it reports memory before and after garbage
collection, runs the module's `execute()` function, and reports memory
again. Memory figures are cumulative, because modules stay loaded once
imported.

Each module ends as **PASS**, **SKIP** or **FAIL**:

- A module that raises an exception, or fails an assert, is a FAIL, and
  the next module still runs.
- A module whose hardware isn't configured on this board, such as I2S audio
  with no I2S pins, or a PWM LED on the Pico W, is a SKIP, with the reason.
- Each script prints a summary at the end, and `validate_all.py` an overall
  one. A script exits with a non-zero code if anything failed.

## Settings

`validate/utils.py` runs each task for a few seconds, sampling memory as it
goes. Change how with these optional settings in `config.py`:

| Setting            | Default | Meaning                                                    |
|--------------------|---------|------------------------------------------------------------|
| `RUNTIME`          | `4`     | Seconds to run each task for.                              |
| `SAMPLE_FREQUENCY` | `10`    | Memory samples per second.                                 |
| `REPORT_FREQUENCY` | `1`     | Memory reports per second. May be fractional, such as `0.5`. |
| `PROFILE`          | `False` | On a computer, profile memory with `tracemalloc`.          |
| `PROFILE_TOP`      | `10`    | How many lines of the `tracemalloc` profile to show.       |

## On a computer

The validation scripts also run on a computer, where CI runs them after the
tests:

```bash
PYTHONPATH=. python validate/validate_all.py
```

With no pins there is nothing to watch, but every script must still run
without an error. Hardware scripts run against cptkip's desktop stand-ins
rather than being skipped, and each module also reports the process's
memory (RSS). In CI, the network client script is skipped, so the build
doesn't depend on an outside web service.
