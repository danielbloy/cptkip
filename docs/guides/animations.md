# Animations

cptkip works with Adafruit's
[LED Animation library](https://docs.circuitpython.org/projects/led-animation/en/latest/).
Its animations, such as `Blink`, `Pulse`, `Comet` and `Rainbow`, drive a
strand of [NeoPixels](devices.md#pixels), and through
[`Led`](devices.md#led), a single LED too.

```python
from adafruit_led_animation.animation.pulse import Pulse
from adafruit_led_animation.color import WHITE

animation = Pulse(led, speed=1 / 30, color=WHITE)
while True:
    animation.animate()
```

## Flicker

`cptkip.animation.flicker.Flicker` adds a flickering effect, like a candle
or a flame. On each frame, each lit pixel is set to a random brightness
between `base` and `base + flame`, out of 255.

```python
from adafruit_led_animation.color import AMBER
from cptkip.animation.flicker import Flicker

animation = Flicker(pixels, speed=0.1, color=AMBER, spacing=2, base=150, flame=105)
```

| Parameter | Meaning                                                    |
|-----------|------------------------------------------------------------|
| `spacing` | Flicker every `spacing`-th pixel. Default `1`: every pixel. |
| `base`    | The lowest brightness, from 0 to 255. Default `150`.       |
| `flame`   | The most brightness added at random. Default `105`.        |

You can give each pixel its own colour with `animation[i] = (r, g, b)`.

## Stopping an animation

`cptkip.zero.led.stop_animation()` and `cptkip.zero.pixels.stop_animation()`
freeze an animation, or an `AnimationSequence`, and turn its LED or pixels
off.

See the [Animations examples](../examples/animations.md), and the
[API reference](../reference/animation.md).
