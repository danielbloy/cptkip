# 3 - Pins

See the [Pins](../guides/pins.md) guide.

## a_output_pin_blink_led.py { #a-output-pin-blink-led }

Blinks the LED three ways: with `value`, with `on()` and `off()`, and with
`toggle()`.

```python
--8<-- "examples/3 - Pins/a_output_pin_blink_led.py"
```

## b_output_pin_blink_led_using_task.py { #b-output-pin-blink-led-using-task }

Blinks the LED with a periodic task, using `initial_delay`, `begin` and
`end`.

```python
--8<-- "examples/3 - Pins/b_output_pin_blink_led_using_task.py"
```

## c_input_pin_button.py { #c-input-pin-button }

Reads the button's pin four times a second.

```python
--8<-- "examples/3 - Pins/c_input_pin_button.py"
```

## d_pwm_pin_dim_led.py { #d-pwm-pin-dim-led }

Dims the LED with a `PwmPin`.

```python
--8<-- "examples/3 - Pins/d_pwm_pin_dim_led.py"
```

## e_buzzer_pin.py { #e-buzzer-pin }

Changes a `BuzzerPin`'s frequency and volume, and switches it with `on()`,
`off()` and `toggle()`.

```python
--8<-- "examples/3 - Pins/e_buzzer_pin.py"
```
