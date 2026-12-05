# cptkip

**Circuit Python Toolkit for Interactive Projects.**

cptkip is a toolkit of small building blocks for interactive projects:
logging, configuration, task scheduling, pins, buttons, LEDs, NeoPixels,
buzzers, melodies, MP3 audio, animations and networking. The same code runs
on a CircuitPython microcontroller and in ordinary Python on your computer.

!!! tip "Start here"
    [Getting started](getting-started/index.md) shows how to install cptkip
    on a computer or a microcontroller, set up its configuration file, and
    build your first project.

## Why cptkip?

- **It runs everywhere.** On a computer with no pins, cptkip stands in for
  the hardware, so you can write and test your code before it goes near a
  board. With [Blinka](https://learn.adafruit.com/circuitpython-libraries-on-any-computer-with-raspberry-pi-pico/overview),
  a computer can drive real pins too.
- **It is small.** Microcontrollers have little RAM, so each module is kept
  as light as it can be. The `cptkip.core.logging` module uses about 3Kb,
  where `adafruit_logging` uses about 7.5Kb. See
  [Performance](validation/performance.md).
- **It is a toolkit, not a framework.** Use only the modules you need. Each
  module depends on as few others as possible.

## A taste

Blink the board's LED, using the pins set in your configuration file:

```python
from cptkip.zero.led import create_led
from cptkip.zero.run import run_for
import time

with create_led() as led:
    def blink():
        led.toggle()
        time.sleep(0.25)

    run_for(3, blink)
```

The same script runs on a Raspberry Pi Pico, an ESP-32 board, or your
computer.

## Find out more

- [Getting started](getting-started/index.md): install cptkip, configure it,
  and make a first project.
- [Guides](guides/index.md): how each module works, and when to use it.
- [Examples](examples/index.md): every example script in the repository,
  each one run in CI.
- [Validation and performance](validation/index.md): checking cptkip on a
  real device, and how much RAM each part uses.
- [API reference](reference/index.md): every class and function, built from
  the source code.
- [Development](development/index.md): set up a development environment,
  run the tests, and package a release.

## Origins

cptkip is the successor to
[pico-interactive](https://github.com/danielbloy/pico-interactive). Rather
than one framework aimed at Raspberry Pi Pico boards, cptkip is a toolkit
that supports a wide range of CircuitPython devices as well as standard
Python. It is simpler to use, simpler to extend, and lighter on memory.

For more coding materials, see
[Code Club Adventures](http://codeclubadventures.com/).
