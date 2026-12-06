import sys

import cptkip.config.configuration as config
import cptkip.task.periodic_task as periodic_task
from cptkip.animation.flicker import Flicker
from cptkip.device.melody import decode_melody, Melody, MelodySequence
from cptkip.pin.output_pin import OutputPin
from cptkip.zero.button import create_button
from cptkip.zero.buzzer import create_buzzer_pin
from cptkip.zero.led import stop_animation, create_led
from cptkip.zero.run import run_for
from lights import LIGHTS
from songs import SONGS

################################################################################
# S O U N D
################################################################################
buzzer = create_buzzer_pin()
buzzer.volume = config.BUZZER_VOLUME

songs = []
for song in SONGS:
    enabled = song.get("enabled", False)
    if not enabled:
        continue

    melody = song.get("melody", "")
    tempo = song.get("tempo", 480)

    # Support melodies being specified as single strings
    if type(melody) is str:
        melody = melody.split()

    songs.append(Melody(buzzer, decode_melody(melody), tempo))

songs = MelodySequence(*songs)


################################################################################
# B U T T O N
################################################################################
def single_click_handler() -> None:
    if songs.paused:
        songs.resume()
    else:
        songs.pause()


def multi_click_handler() -> None:
    songs.reset()


button = create_button(click=single_click_handler, multi_click=multi_click_handler)


################################################################################
# L E D S
################################################################################

def create_blink(led, frequency):
    def operation() -> None:
        led.toggle()

    return periodic_task.create(operation, frequency=frequency)


animations = []
tasks = []
pwm_pins_left = 5
FLICKER = "flicker"
BLINK = "blink"
for light in LIGHTS:

    enabled = light.get("enabled", False)
    animation = light.get("animation", BLINK)
    pwm = not (animation.lower() == BLINK.lower())
    if pwm:
        pwm_pins_left -= 1
        if pwm_pins_left < 0:
            print("The maximum number of LEDs that can flicker is 5.")
            sys.exit(1)

    pin = light["pin"]
    led = create_led(pin) if pwm else OutputPin(pin, invert=config.LED_INVERT)
    light["led"] = led

    if not enabled:
        led.off()
        continue

    animation = light.get("animation", BLINK)
    if light["animation"] == FLICKER:
        speed = light.get("speed", 0.2)
        base = light.get("base", 100)
        flame = light.get("flame", 155)
        animations.append(Flicker(led, speed=speed, color=255, base=base, flame=flame))

    elif light["animation"] == BLINK:
        frequency = light.get("frequency", 8)
        tasks.append(create_blink(led, frequency=frequency))


def func():
    button.update()
    songs.update()

    for task in tasks:
        task()

    for animation in animations:
        animation.animate()


run_for(config.RUNTIME, func)

songs.pause()

for animation in animations:
    stop_animation(animation)

for light in LIGHTS:
    led = light["led"]
    led.off()
