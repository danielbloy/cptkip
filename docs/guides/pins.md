# Pins

`cptkip.pin` wraps CircuitPython's `digitalio` and `pwmio` in small classes
that work with or without hardware. With no pins available, a pin can be
given `None` and simply keeps its value in memory. With pins available,
`None` raises a `ValueError`.

Every pin is a context manager and has `deinit()` to release it. It is
safe to call `deinit()` more than once, so you can release a pin early
inside a `with` block.

## OutputPin

A digital output: on or off.

```python
from cptkip.pin.output_pin import OutputPin

with OutputPin(board.LED) as led:
    led.on()
    led.off()
    led.value = True
    led.toggle()     # Returns the new value.
```

Set `invert=True` for devices that are active when the pin is low, such as
the LEDs on a Pimoroni Tiny 2040 or 2350. `value` is always the logical
value: `True` means on.

## InputPin

A digital input, such as a button.

```python
from cptkip.pin.input_pin import InputPin

pin = InputPin(board.GP27, pullup=True)
print(pin.value)
```

`pullup` is `True` for the internal pull-up resistor, `False` for the
internal pull-down, or `None` for an external resistor. `value` is
read-only. With no hardware, it returns the `pullup` value, or `True` if
that is `None`.

To get clicks, double-clicks and long presses from a button, use
[`Button`](devices.md#button) instead.

## PwmPin

A PWM output, for dimming an LED. `value` runs from `0.0` (off) to `1.0`
(fully on), and is clamped to that range.

```python
from cptkip.pin.pwm_pin import PwmPin

with PwmPin(board.LED, frequency=1000) as led:
    led.value = 0.2
    led.on()     # 1.0
    led.off()    # 0.0
```

`invert` works as for `OutputPin`.

## BuzzerPin

A PWM output for a piezo buzzer. Unlike `PwmPin`, which changes only the
duty cycle, a buzzer changes the frequency to make a note, and uses the
duty cycle for the volume.

```python
from cptkip.pin.buzzer_pin import BuzzerPin

with BuzzerPin(board.GP3, volume=0.5) as buzzer:
    buzzer.play(440)        # Play A4 until told otherwise.
    buzzer.volume = 0.2     # Changing volume or frequency plays again.
    buzzer.off()
    buzzer.on()             # Play the last frequency again.
```

`playing` is `True` when the frequency and volume are both above zero and
`off()` has not been called.

For beeps and timed notes, use [`Buzzer`](devices.md#buzzer). For tunes,
use [`Melody`](devices.md#melody).

See the [Pins examples](../examples/pins.md), and the
[API reference](../reference/pin.md).
