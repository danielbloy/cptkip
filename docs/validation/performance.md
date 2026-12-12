# Performance

cptkip is written to use as little memory as it can. Measuring that is not
an exact science, because each small change shifts the figures, so treat
everything here as a guide rather than a guarantee.

## How much RAM each part uses

Measured on a Raspberry Pi Pico, with cptkip compiled by `mpy-cross`:

| What                                       | RAM            |
|--------------------------------------------|----------------|
| A basic script, without cptkip             | 1Kb to 1.5Kb   |
| `cptkip.core.environment`                  | About 1.5Kb    |
| `cptkip.core.logging`                      | About 3Kb      |
| `adafruit_logging`, for comparison         | About 7.5Kb    |
| `cptkip.core.memory`                       | About 4Kb      |
| `cptkip.cpu.cpu`                           | About 2Kb      |
| `cptkip.config.configuration`              | About 4Kb      |
| `asyncio`                                  | About 8Kb      |
| `cptkip.task.memory_monitor_task`          | About 3Kb, and expensive in cycles |
| `cptkip.network.biplane`                   | About 20Kb     |
| `cptkip.network.requests`                  | 30Kb to 40Kb   |

The sync task examples use about half the RAM of the async ones: 16Kb
against 32Kb. The async basic runner is slower than the sync one, though
in practice the difference rarely matters.

## Lessons learned

- **Prefer small modules.** Importing a module costs RAM for all of it, so
  a few functions in a small module are cheaper than the same functions in
  a large one.
- **Avoid f-strings in code that runs often.** An f-string builds a
  temporary string. `print()` with several arguments does not.
- **Keep desktop-only code in its own module.** On CircuitPython, importing
  a module loads all of its code and strings, including branches that never
  run on a microcontroller. cptkip keeps its desktop detection and its
  desktop `Pixels` stand-in in separate modules, `_desktop_environment` and
  `_desktop_pixels`, that are only imported on a computer.
- **Functions stay in RAM; top-level code doesn't.** A module's top-level
  code is freed once the import finishes, but every function stays for as
  long as the module is loaded. Code that runs rarely, such as the
  configuration report, can live in a module that is imported, used and
  then removed from `sys.modules`.

## Measuring performance

`validate/validate_performance.py` runs a series of scripts, one after
another, each after a soft reboot so that it starts with clean memory. Each
script loads one part of cptkip, or of the Adafruit libraries for
comparison, and reports memory before and after garbage collection. Task
scripts also report how many thousand times a second the task ran
(`CYCLES`), with and without a memory monitor.

It cannot be run from Thonny, which takes over the REPL at each reboot.
Instead:

1. Set up the board as for [validation](index.md#running-validation-on-a-board).
2. Connect to the board's serial console and press <kbd>Ctrl</kbd>+<kbd>C</kbd>
   to get to the REPL.
3. Type:

    ```python
    import validate.validate_performance
    ```

## Results

These are the results for each [supported microcontroller](microcontrollers.md),
from the repository's `microcontrollers/performance_results` folder.

??? example "Raspberry Pi Pico (RP2040)"

    ```text
    --8<-- "microcontrollers/performance_results/pico.txt"
    ```

??? example "Raspberry Pi Pico W (RP2040)"

    ```text
    --8<-- "microcontrollers/performance_results/pico-w.txt"
    ```

??? example "Raspberry Pi Pico 2 (RP2350)"

    ```text
    --8<-- "microcontrollers/performance_results/pico-2.txt"
    ```

??? example "Raspberry Pi Pico 2 W (RP2350)"

    ```text
    --8<-- "microcontrollers/performance_results/pico-2-w.txt"
    ```

??? example "ESP32-C3"

    ```text
    --8<-- "microcontrollers/performance_results/esp-32-c3.txt"
    ```

??? example "ESP32-S3"

    ```text
    --8<-- "microcontrollers/performance_results/esp-32-s3.txt"
    ```
