# Core

`cptkip.core` is needed by every cptkip project. It has no dependencies on
the rest of cptkip. Importing `cptkip.core` prints a one-line report of the
environment.

## Environment

`cptkip.core.environment` works out, once, where the code is running. Use
it to choose what your program does:

```python
import cptkip.core.environment as environment

if environment.are_pins_available():
    import board
```

| Function                          | Returns `True` when                                                     |
|-----------------------------------|-------------------------------------------------------------------------|
| `is_running_on_microcontroller()` | Running on CircuitPython.                                               |
| `is_running_on_desktop()`         | Running on Windows, Linux or Mac.                                       |
| `is_running_on_linux()`           | Running on a Linux computer. Always `True` in CI.                       |
| `is_running_on_mac()`             | Running on a Mac.                                                       |
| `is_running_on_windows()`         | Running on a Windows computer.                                          |
| `are_pins_available()`            | On a microcontroller, or on a computer with Blinka set up (see below).  |
| `is_running_in_ci()`              | A CI environment variable is set, such as `CI` or `GITHUB_ACTIONS`.     |
| `is_running_under_test()`         | Running in CI, or under `unittest`.                                     |

On a computer, cptkip only looks for Blinka's pins when one of these
environment variables is set to `1`: `BLINKA_U2IF`, `BLINKA_FT232H`,
`BLINKA_FT2232H`, `BLINKA_FT4232H`, `BLINKA_MCP2221` or `BLINKA_GREATFET`.
On a Raspberry Pi or another single-board computer, where Blinka needs no
variable, set `CPTKIP_PINS=1`. If Blinka can't find a supported board,
cptkip carries on with no pins rather than failing to import.

In CI, cptkip always behaves as a Linux desktop with no pins, whatever the
machine has.

`report()` prints a summary, for example
`Running on microcontroller. Pins are available.`

!!! note
    `environment` imports nothing else from cptkip, and nothing else should
    be added to it. Every other module relies on it.

## Logging

`cptkip.core.logging` is about as small as logging can be: about 3Kb of
RAM, against 7.5Kb for `adafruit_logging`.

```python
import cptkip.core.logging as log

log.set_log_level(log.INFO)
log.info("Temperature is", 21.5)
log.debug("Not shown at INFO")
```

```text
INFO     : Temperature is 21.5
```

The levels, from most to least severe, are `CRITICAL` (0), `ERROR` (1),
`WARNING` (2), `INFO` (3) and `DEBUG` (4). A message is printed when its
level is less than or equal to the current level. The default level is
`WARNING`.

!!! warning "Numbered the other way round from Python's `logging`"
    In Python's standard `logging`, `DEBUG` is the lowest number. In cptkip,
    `CRITICAL` is.

Pass several arguments rather than an f-string: each argument is printed
in turn, so no temporary string is made.

`stacktrace(e)` logs the stack trace of an exception at `DEBUG` level. At
any other level it returns at once, without formatting the trace, so it
costs almost nothing to leave in.

You can also set the level with `LOG_LEVEL` in your
[configuration file](../getting-started/configuration.md).

## Memory

`cptkip.core.memory` samples and reports heap usage.

```python
import cptkip.core.memory as memory

memory.report_memory_usage()
memory.report_memory_usage_and_free()   # Report, collect garbage, report again.
```

On a microcontroller the figures are bytes of heap, from `gc.mem_alloc()`
and `gc.mem_free()`. On a computer they are megabytes of system memory,
from `psutil`.

`sample_memory_usage()` updates the module's counters (`used_heap`,
`free_heap`, `total_heap` and `peak_used_heap`) without printing, and
`reset_memory_usage()` sets them back to zero. To sample and report
regularly while your program runs, use the
[memory monitor task](tasks.md#memory-monitor).

## Control values

`cptkip.core.control` holds values that are fixed rather than configured:

| Name                           | Value           | Meaning                                                      |
|--------------------------------|-----------------|--------------------------------------------------------------|
| `NS_PER_SECOND`                | `1_000_000_000` | Nanoseconds in a second.                                     |
| `PERIODIC_LOOP_WAIT_RATIO`     | `8`             | The async periodic task sleeps for at most this fraction of its period, so it checks `continue_func` about 8 times a period. |
| `ASYNC_LOOP_SLEEP_INTERVAL`    | `0.000001`      | How long async loops sleep between passes when they have to poll, such as the triggered tasks. |
| `SEND_MESSAGE_TIMEOUT`         | `2`             | Network send timeout, in seconds.                            |
| `NETWORK_PORT_MICROCONTROLLER` | `80`            | The server's port on a microcontroller.                      |
| `NETWORK_PORT_DESKTOP`         | `5001`          | The server's port on a computer.                             |

See the [API reference](../reference/core.md) for every function.
