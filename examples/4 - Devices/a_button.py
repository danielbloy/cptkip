#
# This example demonstrates using a Button to blink the board LED.
#
import time

import cptkip.config.configuration as config
import cptkip.core.logging as log
from cptkip.device.button import Button
from cptkip.pin.input_pin import InputPin
from cptkip.pin.output_pin import OutputPin

with OutputPin(config.LED_PIN, invert=config.LED_INVERT) as led:
    def single_click_handler() -> None:
        log.info('Single click!')
        led.value = not led.value


    def multi_click_handler() -> None:
        log.info('Multi click!')
        led.value = not led.value
        time.sleep(0.25)
        led.value = not led.value


    def long_press_handler() -> None:
        log.info('Long press!')


    def press() -> None:
        log.info('Press!')


    def release() -> None:
        log.info('Release!')


    with Button(
            InputPin(config.BUTTON_PIN, config.BUTTON_PULLUP),
            click=single_click_handler,
            multi_click=multi_click_handler,
            long_click=long_press_handler,
            press=press,
            release=release) as button:
        log.info("Press the button to change the LED.")
        finish = time.monotonic() + 3

        while time.monotonic() < finish:
            button.update()
