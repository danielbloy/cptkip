# Devices

`cptkip.device` builds on [pins](pins.md) to give higher-level devices.
Most devices have an `update()` method: call it on every pass of your main
loop, or wrap it in a [task](tasks.md), so the device can do its timing.

Every device is a context manager, and `deinit()` releases its pins.

## Button

`Button` wraps an `InputPin` with `adafruit_debouncer`, and calls your
functions on a click, a multi-click or a long press of 2 seconds.

```python
from cptkip.device.button import Button
from cptkip.pin.input_pin import InputPin

with Button(InputPin(board.GP27, pullup=True),
            click=lambda: log.info("Click"),
            multi_click=lambda: log.info("Double click"),
            long_click=lambda: log.info("Long press")) as button:
    while True:
        button.update()
```

A pull-up button reads `False` when pressed, and a pull-down button reads
`True`. `Button` works this out from the pin's `pullup`. With `pullup=None`,
it treats the button as pull-up.

## Led

`Led` wraps a `PwmPin` so that a single LED can be driven by the
[Adafruit LED animations](animations.md), just like a strand of NeoPixels.

```python
from cptkip.device.led import Led
from cptkip.pin.pwm_pin import PwmPin

with Led(PwmPin(board.LED)) as led:
    led.brightness = 0.5
    led.toggle()
    led.fill((255, 0, 0))   # Brightness is the average of R, G and B: 85/255.
```

Colours given to `fill()`, or by setting `led[0]`, may be a packed integer
such as `0xFF8800`, an `(r, g, b)` tuple or an `(r, g, b, w)` tuple. An LED
has one colour, so the brightness is set from the `w` value, or the average
of `r`, `g` and `b`. Reading `led[0]` returns the brightness as a grey
`(v, v, v)`.

## Pixels

`cptkip.device.pixels.create()` makes a strand of NeoPixels with every
pixel off and `auto_write` off. With no pins, it returns a stand-in that
does nothing.

```python
import cptkip.device.pixels as pixels

with pixels.create(board.GP28, 8, brightness=0.5) as strand:
    strand.fill((0, 0, 255))
    strand.write()
```

## Buzzer

`Buzzer` plays beeps and timed tones through a `BuzzerPin`.

```python
from cptkip.device.buzzer import Buzzer
from cptkip.pin.buzzer_pin import BuzzerPin

with Buzzer(BuzzerPin(board.GP3)) as buzzer:
    buzzer.beeps(3)          # Three short beeps.
    buzzer.play(440, 1.5)    # A4 for one and a half seconds.
    while True:
        buzzer.update()
```

A tone from `play()` interrupts any beeps, which carry on once the tone has
finished. `off()` stops everything.

## Melody

`Melody` plays a tune through a `BuzzerPin`. A tune is a list of
`(frequency, beats)` pairs, and `tempo` sets the beats per minute.

```python
import cptkip.device.melody as melody

scale = melody.decode_melody(["C4:1", "D:1", "E:1", "F:1", "G:1", "A:1", "B:1", "C5:1"])
tune = melody.Melody(buzzer_pin, scale, tempo=240)

while True:
    tune.update()
```

`decode_melody()` turns notes written as text into pairs. Each note is
`<note>[<octave>]:<beats>`:

- The note is `A` to `G`. Add `#` or `S` for sharp, or `b` or `F` for flat.
  `R` or `P` is a rest.
- The octave is optional. If left out, the last octave is used, or `4` for
  the first note.

A melody loops unless `loop=False`, in which case it pauses at the end.
Use `pause()`, `resume()` and `reset()` to control it.

### MelodySequence

`MelodySequence` plays several melodies one after another, and has the same
`update()`, `pause()`, `resume()` and `reset()` as `Melody`. Use `next()`,
`previous()` and `activate()` to choose a melody, by index or by its
`name`.

```python
sequence = melody.MelodySequence(
    melody.Melody(pin, scale, 240, name="scale"),
    melody.Melody(pin, jingle_bells, 480, name="jingle"))
sequence.activate("jingle")
```

## Audio

`cptkip.device.audio` plays MP3 files.

- `PwmAudio(pin)` plays through one pin, using `audioio` or `audiopwmio`.
- `I2sAudio(bit_clock, left_right_clock, data)` plays through an I2S
  amplifier.

Both return an `Audio`, with `play()`, `pause()`, `resume()`, `stop()`,
`playing` and `paused`.

`Queue` plays a list of files one after another:

```python
from cptkip.device.audio import PwmAudio, Queue

with Queue(PwmAudio(board.GP3)) as queue:
    queue.queue("lion.mp3")
    queue.queue("tiger.mp3")
    while True:
        queue.update()
```

`cancel()` stops playback and empties the queue.

!!! note
    `Audio` needs the file `cptkip/mp3.mp3` on the board, to start its MP3
    decoder. `audiopwmio` is not available on ESP-32 S3 and C3 boards before
    CircuitPython 11.0.0.

See the [Devices examples](../examples/devices.md), and the
[API reference](../reference/device.md).
