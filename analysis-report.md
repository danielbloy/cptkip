# CPTKIP Project Analysis Report: outstanding items

*Original analysis: 2026-11-28, baseline `main` @ `e8179aa` ("Prepare for 0.3.6").
Updated 2026-12-12 against `develop` @ `f20e375`, after the 0.3.6 fixes were merged.*

This report lists only the findings that are still outstanding. Everything that was fixed is
described in the 0.3.6 entry of `changelog.md`. Items keep their original numbers (D = defect,
P = performance, T = tests, F = functionality, I = inconsistency, V = validate) so that references in
pull requests and commit messages still make sense. Withdrawn items (D6, T8) and items already on
`roadmap.md` (F11) are not repeated.

---

## 1. On-device validation of 0.3.6

These checks come from the "What you should validate" sections of the merged pull requests. They
need real hardware and can't run in CI. Run them on each board in `microcontrollers/`, using the
compiled `package/cptkip` as described in `validate/validation.md`.

### All boards

- [ ] **`validate_all.py`** (#98, #103): ends with an "Overall" summary listing every module.
  Hardware that isn't configured shows as **SKIP** with a reason rather than stopping the run. For
  example, PWM audio on the ESP32 boards, and `pwm_pin`/`led` with the Pico W LED (which has no PWM).
  The `{:,}` and `{:.2f}` format specs print correctly.
- [ ] **`validate_zero.py`** (#103): the list of devices created from `config.py` matches the board.
- [ ] **New files:** `cptkip/task/trigger.py` and `cptkip/network/settings.py` are on the device
  (#87, #94).
- [ ] **Config report** (#84): with the repo `config.py` (INFO) the "Config file loaded / LED pin ..."
  lines appear at boot. With `LOG_LEVEL = WARNING` they don't.
- [ ] **`validate_core.py`** (#86): prints a real temperature, frequency and voltage, or `n/a` where
  the board doesn't report it.
- [ ] **Pin double `deinit()`** (#72): `p = OutputPin(board.LED); p.deinit(); p.deinit()` and
  `with PwmPin(board.LED) as p: p.deinit()` don't raise.

### Buzzer and melody

- [ ] **Persistent PWM** (#83), the highest-risk change: `variable_frequency=True` behaves
  differently per port, and on RP2040 it claims the whole PWM slice. Test on the Pico, Pico W,
  Pico 2 W and both ESP32 boards. `validate/device/buzzer.py` and `melody.py` should sound the same as
  before, with a clean gap between repeated notes. After `deinit()`, constructing a new `PwmPin` on
  the same pin works.
- [ ] **First note** (#69): with `RUNTIME` long enough for the sequence to loop (about 10 s), the first
  note of the scale is as long as the others on the second pass.
- [ ] **Volume when idle** (#70): play a short tone, let it finish, then set `buzzer.volume = 0.5`. The
  buzzer stays silent, with no audible click.
- [ ] **New scripts** (#103): listen for the melody pausing and restarting, and for exactly 3 beeps.
  Watch the LED toggle.

### Audio (I2S and PWM boards)

- [ ] **Placeholder path** (#73): `validate/device/pwm_audio.py` and `i2s_audio.py` play the lion roar
  twice, both with `cptkip/` at the drive root and with it in `/lib`. This relies on `__file__` being
  set for `.mpy` modules.
- [ ] **No handle leak** (#73): play a file more than 20 times in a loop. There's no `OSError: [Errno 24]`.
  Queued playback still works with the new `stop()` before each file.
- [ ] **Queue** (#95, #103): `Queue(I2sAudio(...), loop=True)` with one file replays it until
  `cancel()`. The I2S queue pauses, resumes and then stops early.

### Tasks

- [ ] **`validate_task.py`** (#76, #100): the periodic task makes about 10 ± 2 calls (3 Hz, 1 s delay,
  4 s runtime). If a slow board falls outside the range, the assert message shows the count, and the
  tolerance can be widened.
- [ ] **Async responsiveness** (#76, #90): run an async LED or button example alongside a slow
  periodic task. Both stay responsive now that the task sleeps instead of spinning.
- [ ] **Triggered events** (#77): `validate/task/triggered_events_task.py` and `..._async.py` pass, with
  the callback order unchanged.
- [ ] **Reliable runner** (#78, #100): at INFO, the warnings are logged without traceback lines. At
  DEBUG the traceback lines appear.
- [ ] **Memory monitor** (#90): `memory_monitor_task.create(1, 1/10)` reports every 10 s.

### Button

- [ ] **Button options** (#91): `validate/device/button.py` prints the new press and release events. A
  double-click and a triple-click give `click_count` 2 and 3. A shorter `long_duration_ms` (for
  example 800) works.

### Network (WiFi boards)

- [ ] **Settings** (#94): `validate/network/client.py` with `settings.toml` containing **only**
  `CIRCUITPY_WIFI_SSID`/`CIRCUITPY_WIFI_PASSWORD` uses the automatic connection without reconnecting.
  With **only** `WIFI_SSID`/`WIFI_PASSWORD`, it connects as before.
- [ ] **Disconnected radio** (#94): `wifi.radio.ipv4_address` is `None` when disconnected on the
  Pico W, Pico 2 W and ESP32-C3/S3. The "already connected" check relies on this.
- [ ] **Client and server** (#99, #74): the client prints about one 200 response per second and
  passes. Browsing to the printed URL during `validate/network/server.py` returns "Hello, world!".
  On a Pico without WiFi, both show as SKIP.

### Performance

- [ ] **`import validate.validate_performance`** from the serial REPL on each board (#101), then
  compare with the committed file using `microcontrollers/compare_results.py <old> <new>` (#102).
  - Expect fewer allocations in `n_melody`/`n_buzzer` (#83), more cycles in `o_flicker` on the Pico
    (#85), and lower steady-state allocation in `j_triggered_events_task*` (#77).
  - Expect slightly better free heap in `h_reliable_runner` (#78), and more free heap after importing
    only `create_led()`/`create_pixels()` (#88).
  - K/s figures may shift slightly, because they're now divided by the measured time (#98, #101).
  - The INFO line in `c_logging_cptkip` now appears, and the debug line doesn't (#101).
- [ ] Commit the new results to `microcontrollers/performance_results/`.

---

## 2. Planned for 0.3.7: timing

| # | Item | Status |
|---|------|--------|
| F2 | An allocation-free, wrap-safe ticks helper in `core` (`cptkip.core.ticks`). | PR #89 (`feat/ticks-helper`, targets `main`). Goes into 0.3.7 if it doesn't break backwards compatibility. |
| P1 | `time.monotonic_ns()` exceeds CircuitPython's small-int range after about 1 s of uptime, so every call and every add or compare allocates a long int on the heap. Move the hot paths (`periodic_task`, `memory_monitor`, `Buzzer`, `Melody`) to the F2 helper, keeping `monotonic_ns` on desktop. | Open, after F2. Should be internal only, with no public API change. |
| D17 | `triggered_task*`, `triggered_events_task*` and `biplane` use `time.monotonic()`, a float. CircuitPython floats are 30-bit, so resolution degrades with uptime and long-running installations get increasingly sloppy durations and event timings. ⚠️ Confirm on a device. | Open, after F2. |
| I8 | Timing sources are mixed: `monotonic()` (float) in the triggered tasks, limiters, `zero.run` and `biplane`, and `monotonic_ns()` in the periodic task, memory monitor and devices. Memory units also differ: MB on desktop, bytes on a device. On desktop the memory monitor's "heap" is system-wide RAM (`psutil.virtual_memory`), not process memory. | Timing part resolved by P1/D17. The memory units are still open. |

---

## 3. Decisions needed

These need a decision from the maintainer before any code changes.

| # | Question |
|---|----------|
| D5 | In `cptkip.zero`, `pullup=None` means "use `config.BUTTON_PULLUP`", but in `InputPin` `None` means "external resistor, no internal pull". So the zero helpers can't ask for an external pull. Fixing it needs a sentinel default instead of `None`, which slightly changes the API. |
| D28 | `zero.stop_pixels()` leaves `brightness = 0.0`, so a later animation on the same strand is invisible unless brightness is restored. Is that intended? |
| D29 | `BuzzerPin` uses a duty cycle of `volume * 2**10`, at most about 1.6 % of 65535. Piezo loudness peaks near 50 %, so `volume=1.0` is fairly quiet. Is that mapping intended? |
| F8 | `cptkip.network.requests` still connects to WiFi as an **import side effect**, and raises at import if the settings are missing. Making it lazy changes the public API (`from cptkip.network.requests import requests`), for example to `get_requests()`. |
| F9 | There's no volume control for MP3 playback. On CircuitPython it needs an `audiomixer.Mixer` between the decoder and the output, which changes the audio pipeline and uses more RAM. |

---

## 4. Not planned (maintainer decision)

| # | Item | Decision |
|---|------|----------|
| D14, F3, T6 | When a runner's `continue_func` stops execution, `basic_runner`/`reliable_runner` return and the async runners cancel their tasks, so task `end` callbacks don't run on runner-driven shutdown. | Declined for now (#75 closed, 2026-12-11). How the runners operate is kept separate from the tasks. A runner's stop condition is mainly used for testing, because in a real application the runner runs forever. Running `end` only on async cancellation would also make the async runners behave differently from the sync ones. |

---

## 5. Other open items

| # | Area | Item |
|---|------|------|
| I6 | `task/basic_runner_async.py:38`, `task/reliable_runner_async.py:53` | Normal cancellation is logged at **ERROR** level ("Caught CancelledError exception for task"). Cancelling is how the async runners stop when `continue_func` returns `False`, so every normal shutdown logs an error. This was part of the declined #75, but it's independent of D14 and only needs a lower log level, for example DEBUG. |
| F12 | `zero/button.py` | `create_button()` doesn't expose the new `Button` options: `long_duration_ms`, `press` and `release` (from #91). |
| F13 | `network/biplane.py` | Consider upstreaming the D11, D13 and N4 fixes to the original biplane project. They're marked `ADDITION` in the vendored copy. |
| T12 | Tests | Sync/async parity is still untested: nothing checks that `basic_runner`/`periodic_task` and their `_async` counterparts behave the same for the same parameters. This is also on `roadmap.md`. |
| T14 | Tests | The hardware branches have little test coverage: the "pins available" paths of pin, audio and pixels, and `network/requests.py`. These were the lowest-covered areas in the original analysis; coverage hasn't been re-measured since. `FakeDigitalio`/`FakePwmio` in `tests/cptkip/utilities.py` (added in #72) make these branches testable on desktop. |
| V16 | `validate/device/button.py` | No automatic check of multi-click and long-click counts, because it needs a person to press the button. It could assert `click_count` (from #91) after prompting. |
