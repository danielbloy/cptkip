# Supported microcontrollers

cptkip should work on most boards that CircuitPython supports, but boards
differ, so not every feature works on every board. Before each release,
cptkip is validated on these boards, which are "officially" supported. A
variant of one of them should be fine too.

| Board                           | Chip    | `device.py`                         |
|---------------------------------|---------|-------------------------------------|
| Raspberry Pi Pico               | RP2040  | None needed                         |
| Raspberry Pi Pico W             | RP2040  | `device-pico-w-test-board.py`       |
| Raspberry Pi Pico 2             | RP2350  | None needed                         |
| Raspberry Pi Pico 2 W           | RP2350  | `device-pico-2-w-test-board.py`     |
| Maker Go ESP32-C3 Supermini     | ESP32-C3 | `device-waveshare-esp-32-c3.py`    |
| Waveshare ESP32-S3-Zero         | ESP32-S3 | `device-waveshare-esp-32-s3.py`    |

The repository's `config.py` picks pins for Pico and ESP-32 boards. A
`device.py`, from the `microcontrollers` folder, overrides the pins that
differ on a particular board. Copy it to the root of the board and rename
it `device.py`. See [Configuration](../getting-started/configuration.md).

## Known issues

!!! warning "The Pico W's LED"
    On a Pico W and Pico 2 W, the onboard LED is wired to the Wi-Fi chip,
    which does not support PWM. The LED examples and validation fail on it.
    The test boards' `device.py` files use an LED on GP5 instead.

!!! warning "PWM audio on ESP-32"
    `audiopwmio` is not supported on ESP-32 S3 and C3 boards before
    CircuitPython 11.0.0, so the PWM audio examples raise an error there.

## The device files

=== "Pico W"

    ```python
    --8<-- "microcontrollers/device-pico-w-test-board.py"
    ```

=== "Pico 2 W"

    ```python
    --8<-- "microcontrollers/device-pico-2-w-test-board.py"
    ```

=== "ESP32-C3"

    ```python
    --8<-- "microcontrollers/device-waveshare-esp-32-c3.py"
    ```

=== "ESP32-S3"

    ```python
    --8<-- "microcontrollers/device-waveshare-esp-32-s3.py"
    ```
