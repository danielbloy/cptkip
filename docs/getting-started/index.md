# Getting started

cptkip runs in three kinds of environment:

1. **Python on a computer, with no pins.** cptkip stands in for the
   hardware: pins hold their values in memory, and devices such as NeoPixels
   do nothing. This is how the unit tests and the examples run in CI.
2. **Python on a computer, with pins through Blinka.** Blinka gives a
   computer access to real pins, for example through a Raspberry Pi Pico
   running the u2if firmware.
3. **CircuitPython on a microcontroller.** Full, native access to the
   board's pins.

cptkip decides which environment it is in when `cptkip.core.environment` is
first imported. Every other module checks that before using any hardware.
See [Core](../guides/core.md#environment).

## Next steps

1. [Install cptkip](installing.md) on your computer or your board.
2. [Write a configuration file](configuration.md) that names your board's
   pins.
3. [Make your first project](first-project.md).
