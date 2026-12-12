#
# This example demonstrates using a Button to blink the board LED.
# Uses `cptkip.zero.button` and `cptkip.zero.run`
#
import time

import cptkip.core.logging as log
from cptkip.zero.button import create_button
from cptkip.zero.led import create_led
from cptkip.zero.run import update_for

with create_led() as led:
    def switch():
        if led.brightness > 0:
            led.brightness = 0
        else:
            led.brightness = 1


    def single_click_handler() -> None:
        log.info('Single click!')
        switch()


    def multi_click_handler() -> None:
        log.info('Multi click!')
        switch()
        time.sleep(0.25)
        switch()


    def long_press_handler() -> None:
        log.info('Long press!')


    def press() -> None:
        log.info('Press!')


    def release() -> None:
        log.info('Release!')


    with create_button(
            click=single_click_handler,
            multi_click=multi_click_handler,
            long_click=long_press_handler,
            press=press,
            release=release) as button:

        log.info("Press the button to change the LED.")
        update_for(3, button)
