# Zero

`cptkip.zero` cuts out the boilerplate. Each function makes a device from
the pins in your [configuration](../getting-started/configuration.md), so
you write one line instead of several.

```python
# Without zero
import cptkip.config.configuration as config
from cptkip.device.led import Led
from cptkip.pin.pwm_pin import PwmPin

led = Led(PwmPin(config.LED_PIN, invert=config.LED_INVERT))

# With zero
from cptkip.zero.led import create_led

led = create_led()
```

Every function also takes the pins as optional arguments, to override the
configuration. Only `None`, the default, means "use the configuration", so
an explicit `False` or `0` is honoured: `create_button_pin(pullup=False)`
gives a pull-down button and `create_pixels(count=0)` an empty strand.

!!! note "`pullup=None`"
    Because `None` means "use the configuration", the zero helpers can't ask
    for an external pull-up resistor (`pullup=None` on an `InputPin`). Set
    `BUTTON_PULLUP = None` in your configuration, or make the `InputPin`
    yourself, for that.

| Module               | Functions                                                                  | Settings used                                       |
|----------------------|----------------------------------------------------------------------------|-----------------------------------------------------|
| `cptkip.zero.led`    | `create_led()`, `create_led_pin()`, `stop_led()`, `stop_animation()`       | `LED_PIN`, `LED_INVERT`                             |
| `cptkip.zero.button` | `create_button()`, `create_button_pin()`                                   | `BUTTON_PIN`, `BUTTON_PULLUP`                       |
| `cptkip.zero.buzzer` | `create_buzzer()`, `create_buzzer_pin()`                                   | `BUZZER_PIN`                                        |
| `cptkip.zero.pixels` | `create_pixels()`, `stop_pixels()`, `stop_animation()`                     | `PIXELS_PIN`, `PIXELS_COUNT`                        |
| `cptkip.zero.audio`  | `create_pwm_audio()`, `create_i2s_audio()`, `create_pwm_queue()`, `create_i2s_queue()` | `BUZZER_PIN`, `I2S_BIT_CLOCK`, `I2S_LEFT_RIGHT_CLOCK`, `I2S_DATA` |

## Running for a while

`cptkip.zero.run` has two helpers for short scripts and demos:

- `run_for(seconds, func)` calls `func` over and over for `seconds`.
- `update_for(seconds, *devices)` calls `update()`, or `animate()`, on each
  device over and over for `seconds`.

```python
from cptkip.zero.button import create_button
from cptkip.zero.run import update_for

with create_button(click=lambda: print("Click")) as button:
    update_for(10, button)
```

For a program that runs until it is stopped, use the
[runners and tasks](tasks.md) instead.

`cptkip.zero.led` and `cptkip.zero.pixels` only load
`adafruit_led_animation` when you call `stop_animation()`, so using them
without animations doesn't cost the RAM of that library.

`create_button()` takes the same `click`, `multi_click` and `long_click`
functions as `Button`. For the newer `Button` options, such as
`long_duration_ms` and `press`/`release`, make the `Button` directly; see
[Devices](devices.md#button).

Most of the [Devices examples](../examples/devices.md) come in two
versions, one with `zero` and one without, so you can compare them.
