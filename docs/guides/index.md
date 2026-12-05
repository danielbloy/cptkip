# Guides

cptkip is split into modules. Each depends only on the modules above it in
this list, so you copy to your board only what you use.

| Module                          | What it does                                                         | Depends on               |
|---------------------------------|----------------------------------------------------------------------|--------------------------|
| [`core`](core.md)               | The environment, logging, memory reporting and fixed control values. | Nothing                  |
| [`config`](config-and-cpu.md)   | Loads your `config.py` and `device.py`.                              | `core`                   |
| [`cpu`](config-and-cpu.md#cpu)  | CPU temperature, frequency and voltage, and restarting the board.    | `core`                   |
| [`pin`](pins.md)                | Output, input, PWM and buzzer pins that work with or without hardware. | `core`                 |
| [`task`](tasks.md)              | Runners and tasks for doing several things at once, sync or async.   | `core`                   |
| [`device`](devices.md)          | Buttons, LEDs, NeoPixels, buzzers, melodies and MP3 audio.           | `core`, `pin`            |
| [`animation`](animations.md)    | Extra LED animations: `Flicker`.                                     | `adafruit_led_animation` |
| [`network`](network.md)         | A small web server and a portable `requests`.                        | `core`                   |
| [`zero`](zero.md)               | One-line creation of devices from your configuration.                | `config`, `device`, `pin` |

## Principles

**Work with or without pins.** Every pin and device checks
`environment.are_pins_available()`. With no pins, it keeps its state in
memory and touches no hardware, so the same code runs in tests and CI.

**Use as little memory as possible.** Prefer small modules: importing a
module costs RAM even if you use one function from it. f-strings make
temporary strings, so cptkip's own logging passes several arguments to
`print()` instead.

**Clean up after yourself.** Pins and devices are context managers. Use
them in a `with` block, or call `deinit()`, to release the hardware.

```python
from cptkip.pin.output_pin import OutputPin

with OutputPin(LED_PIN) as led:
    led.on()
# The pin is released here.
```
