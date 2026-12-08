# Configuration

When your program imports `cptkip.config.configuration`, cptkip loads two
optional files from the folder your program runs in:

1. `config.py`: settings for your application, such as the log level.
2. `device.py`: settings for one particular board, such as which pins are
   wired to what. Its values override those in `config.py`.

Both are ordinary Python files. Every name they define becomes an attribute
of the configuration module:

```python
import cptkip.config.configuration as config

print(config.LED_PIN)
```

Keeping the two apart lets one application run on several boards: the same
`config.py` everywhere, and a different `device.py` on each.

!!! note
    When the configuration module loads, it prints which files it found and
    which devices are configured. This helps when a pin is not doing what
    you expect.

## Settings cptkip uses

| Setting                | Used by                                       | Meaning                                                      |
|------------------------|-----------------------------------------------|--------------------------------------------------------------|
| `LOG_LEVEL`            | `cptkip.core.logging`                         | The log level, applied once both files are loaded. Default `WARNING`. |
| `LED_PIN`              | `cptkip.zero.led`                             | The pin of the LED.                                          |
| `LED_INVERT`           | `cptkip.zero.led`                             | `True` if the LED lights when the pin is low.                |
| `BUTTON_PIN`           | `cptkip.zero.button`                          | The pin of the button.                                       |
| `BUTTON_PULLUP`        | `cptkip.zero.button`                          | `True` for pull-up, `False` for pull-down, `None` for an external resistor. |
| `BUZZER_PIN`           | `cptkip.zero.buzzer`, `cptkip.zero.audio`     | The pin of the buzzer or PWM audio output.                   |
| `PIXELS_PIN`           | `cptkip.zero.pixels`                          | The pin of a NeoPixel strand.                                |
| `PIXELS_COUNT`         | `cptkip.zero.pixels`                          | How many NeoPixels are in the strand.                        |
| `I2S_BIT_CLOCK`        | `cptkip.zero.audio`                           | The I2S bit clock pin.                                       |
| `I2S_LEFT_RIGHT_CLOCK` | `cptkip.zero.audio`                           | The I2S left/right (word select) clock pin.                  |
| `I2S_DATA`             | `cptkip.zero.audio`                           | The I2S data pin.                                            |
| `HOSTNAME`             | `cptkip.network.biplane`                      | The server's mDNS name, if not set in `settings.toml`.       |

Add any settings of your own alongside these.

## An example `config.py`

The repository's own `config.py` is used by the examples and the
validation scripts. It sets everything to `None` so the examples run on a
computer, then, if pins are available, picks sensible pins for Raspberry Pi
Pico and ESP-32 boards:

```python
--8<-- "config.py"
```

## An example `device.py`

The `microcontrollers` folder holds a `device.py` for each board that is
tested before a release. Copy the one for your board to the root of the
board and rename it `device.py`. For a Waveshare ESP-32 S3:

```python
--8<-- "microcontrollers/device-waveshare-esp-32-s3.py"
```
