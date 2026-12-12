# Devices

`cptkip.device` builds on [pins](pins.md) to give higher-level devices.
Most devices have an `update()` method: call it on every pass of your main
loop, or wrap it in a [task](tasks.md), so the device can do its timing.

Every device is a context manager, and `deinit()` releases its pins.

## Button

`Button` wraps an `InputPin` with `adafruit_debouncer`, and calls your
functions on a click, a multi-click or a long press.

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

| Option             | Meaning                                                              |
|--------------------|----------------------------------------------------------------------|
| `click`            | Called on a single short press.                                      |
| `multi_click`      | Called on two or more short presses in quick succession.             |
| `long_click`       | Called when the button is held for `long_duration_ms`.               |
| `long_duration_ms` | How long a press must last to be a long click. Default `2000`.       |
| `press`, `release` | Called straight away when the button goes down and comes up.         |

After a click or multi-click, `button.click_count` holds the number of
presses, so a `multi_click` function can tell a double-click from a
triple-click:

```python
def multi() -> None:
    log.info("Clicked", button.click_count, "times")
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
such as `0xFF8800`, an `(r, g, b)` tuple or an `(r, g, b, w)` tuple. Only the
low 24 bits of a packed integer are used. An LED has one colour, so the
brightness is set from the `w` value, or the average of `r`, `g` and `b`.
Reading `led[0]` returns the brightness as a grey `(v, v, v)` of whole
numbers, as a NeoPixel strand would.

## Pixels

`cptkip.device.pixels.create()` makes a strand of NeoPixels with every
pixel off and `auto_write` off. With no pins, it returns a stand-in that
remembers the colour of each pixel, so tests and desktop runs can check
what an animation drew. It stores colours as `(r, g, b)` tuples, as given,
without applying the brightness.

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
finished. `off()` stops everything. Setting `volume` changes the volume of
the current sound, and makes no sound if the buzzer is idle.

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
  `R` or `P` is a rest. `Cb`, `Fb`, `E#` and `B#` work too, and change
  octave where they should: `Cb5` is `B4`, and `B#3` is `C4`.
- The octave is optional, and may have more than one digit. If left out,
  the last octave is used, or `4` for the first note.

A badly written note, such as one with no `:`, raises a `ValueError`.

A melody loops unless `loop=False`, in which case it pauses at the end.
Use `pause()`, `resume()` and `reset()` to control it. `reset()` goes back
to the first note, which then plays for its full length. Resuming a melody
in the middle replays the note that was interrupted.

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

`cancel()` stops playback and empties the queue. With `Queue(audio,
loop=True)`, or by setting `queue.loop = True`, each file goes back on the
end of the queue when it starts, so the queue repeats until `cancel()`.

`play()` stops whatever is playing, and closes the file it was playing
before opening the next one, so files aren't left open.

!!! note
    `Audio` needs the file `mp3.mp3` from the `cptkip` folder, to start its
    MP3 decoder. It finds it next to the rest of cptkip, so cptkip works
    from the root of the board or from `lib`. If the board has no MP3
    support (`audiomp3`), `Audio` raises a `ValueError`. `audiopwmio` is not
    available on ESP-32 S3 and C3 boards before CircuitPython 11.0.0.

See the [Devices examples](../examples/devices.md), and the
[API reference](../reference/device.md).
