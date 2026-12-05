# Your first project

This project blinks an LED and logs a message each time a button is
clicked. It runs on a board, and on your computer with no pins.

## 1. Configure the pins

Put a `config.py` next to your program. On a Raspberry Pi Pico, with a
button wired to GP27:

```python
import board
from cptkip.core.logging import INFO

LOG_LEVEL = INFO

LED_PIN = board.LED
LED_INVERT = False

BUTTON_PIN = board.GP27
BUTTON_PULLUP = True
```

On a computer, set the pins to `None` instead, and leave out
`import board`.

## 2. Write the program

```python
import cptkip.core.logging as log
import cptkip.task.basic_runner as runner
import cptkip.task.periodic_task as periodic_task
from cptkip.zero.button import create_button
from cptkip.zero.led import create_led

led = create_led()
clicks = 0


def clicked() -> None:
    global clicks
    clicks += 1
    log.info("Clicked", clicks, "times")


button = create_button(click=clicked)

# Toggle the LED twice a second, and check the button as often as possible.
blink = periodic_task.create(led.toggle, frequency=2)
poll = periodic_task.create(button.update)

runner.run(blink, poll)
```

## 3. Run it

On a board, save the program as `code.py`. On a computer, run it with
Python. Press <kbd>Ctrl</kbd>+<kbd>C</kbd> to stop it.

## What is going on

- [`cptkip.zero`](../guides/zero.md) creates the LED and the button from the
  pins in `config.py`.
- [`periodic_task.create`](../guides/tasks.md#periodic-tasks) wraps a
  function so it runs at a fixed rate, without drift.
- [`basic_runner.run`](../guides/tasks.md#runners) keeps calling each task
  until they have all finished. Neither task here ever finishes, so it runs
  until you stop it.

Next, read the [Guides](../guides/index.md), or browse the
[Examples](../examples/index.md).
