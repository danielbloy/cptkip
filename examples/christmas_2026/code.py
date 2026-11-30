import cptkip.config.configuration as config
import cptkip.task.periodic_task as periodic_task
from christmas_2026.lights import LIGHTS, FLICKER, BLINK
from cptkip.animation.flicker import Flicker
from cptkip.device.melody import decode_melody, Melody, MelodySequence
from cptkip.pin.output_pin import OutputPin
from cptkip.zero.button import create_button
from cptkip.zero.buzzer import create_buzzer_pin
from cptkip.zero.led import stop_animation, create_led
from cptkip.zero.run import run_for
from songs import JINGLE_BELLS, RUDOLPH, SANTA_GOT_STUCK, MERRY_CHRISTMAS

################################################################################
# S O U N D
################################################################################
buzzer = create_buzzer_pin()

jingle_bells = Melody(buzzer, decode_melody(JINGLE_BELLS), 480)
rudolph = Melody(buzzer, decode_melody(RUDOLPH), 480)
santa_got_stuck = Melody(buzzer, decode_melody(SANTA_GOT_STUCK), 480)
merry_christmas = Melody(buzzer, decode_melody(MERRY_CHRISTMAS), 480)
songs = MelodySequence(jingle_bells, rudolph, santa_got_stuck, merry_christmas)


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
max_pwm_pins = 5
for data in LIGHTS:

    enabled = data.get("enabled", False)
    animation = data.get("animation", BLINK)
    pwm = animation == FLICKER
    pin = data["pin"]
    led = create_led(pin) if pwm else OutputPin(pin, invert=config.LED_INVERT)
    data["led"] = led

    if not enabled:
        led.off()
        continue

    animation = data.get("animation", BLINK)
    if data["animation"] == FLICKER:
        speed = data.get("speed", 0.5)
        base = data.get("base", 100)
        flame = data.get("flame", 155)
        animations.append(Flicker(led, speed=speed, color=255, base=base, flame=flame))

    elif data["animation"] == BLINK:
        animation = data.get("frequency", 8)
        tasks.append(create_blink(led, 8))


def func():
    button.update()
    songs.update()

    for task in tasks:
        task()

    for animation in animations:
        animation.animate()


run_for(3, func)

songs.pause()

for animation in animations:
    stop_animation(animation)

for data in LIGHTS:
    led = data["led"]
    led.off()
