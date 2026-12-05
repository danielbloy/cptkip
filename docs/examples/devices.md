# 4 - Devices

See the [Devices](../guides/devices.md) guide. Each example comes in two
versions: one that builds the device from pins, and one, ending `_zero`,
that uses [`cptkip.zero`](../guides/zero.md).

## a_button.py { #a-button }

A click toggles the LED, a multi-click flashes it, and a long press logs a
message.

```python
--8<-- "examples/4 - Devices/a_button.py"
```

## a_button_zero.py { #a-button-zero }

```python
--8<-- "examples/4 - Devices/a_button_zero.py"
```

## b_led_blink.py { #b-led-blink }

Blinks the LED.

```python
--8<-- "examples/4 - Devices/b_led_blink.py"
```

## b_led_blink_zero.py { #b-led-blink-zero }

```python
--8<-- "examples/4 - Devices/b_led_blink_zero.py"
```

## c_pixels.py { #c-pixels }

Runs a rainbow on a strand of NeoPixels.

```python
--8<-- "examples/4 - Devices/c_pixels.py"
```

## c_pixels_zero.py { #c-pixels-zero }

```python
--8<-- "examples/4 - Devices/c_pixels_zero.py"
```

## d_buzzer.py { #d-buzzer }

Beeps, plays a tone, and fades the volume.

```python
--8<-- "examples/4 - Devices/d_buzzer.py"
```

## d_buzzer_zero.py { #d-buzzer-zero }

```python
--8<-- "examples/4 - Devices/d_buzzer_zero.py"
```

## e_melody.py { #e-melody }

Plays a scale and then Jingle Bells, as a `MelodySequence`. A click pauses
and resumes, and a multi-click starts again.

```python
--8<-- "examples/4 - Devices/e_melody.py"
```

## e_melody_zero.py { #e-melody-zero }

```python
--8<-- "examples/4 - Devices/e_melody_zero.py"
```

## f_pwm_audio.py { #f-pwm-audio }

Plays an MP3 through one pin. A click pauses and resumes, and a multi-click
queues the file again.

```python
--8<-- "examples/4 - Devices/f_pwm_audio.py"
```

## f_pwm_audio_zero.py { #f-pwm-audio-zero }

```python
--8<-- "examples/4 - Devices/f_pwm_audio_zero.py"
```

## g_i2s_audio.py { #g-i2s-audio }

The same, through an I2S amplifier.

```python
--8<-- "examples/4 - Devices/g_i2s_audio.py"
```

## g_i2s_audio_zero.py { #g-i2s-audio-zero }

```python
--8<-- "examples/4 - Devices/g_i2s_audio_zero.py"
```
