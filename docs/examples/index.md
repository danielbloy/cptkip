# Examples

The repository's `examples` folder has a runnable script for each part of
cptkip, in numbered folders. Each page here shows the scripts in one
folder, taken straight from the repository.

The examples are also tests: CI runs every one of them on each push, on a
computer with no pins, through `examples/test_examples.py`. So they always
work with the current code.

## Running the examples

On a computer, from the root of the repository:

```bash
PYTHONPATH=. python "examples/2 - Tasks/c_two_periodic_tasks.py"
```

The examples import `config.py` from the root of the repository, so the
root must be on `PYTHONPATH`.

To run them all, as CI does:

```bash
PYTHONPATH=../.. pytest examples/
```

`test_examples.py` runs each script from its own folder, so `../..` is the
root of the repository.

On a board, copy `cptkip`, `config.py` and the libraries the example needs
to the board (see [Installing](../getting-started/installing.md)), then
copy an example to the board and run it, for example with
[Thonny](https://thonny.org/). The audio examples also need
`examples/lion.mp3` on the board, in an `examples` folder.

## The folders

- [1 - Core](core.md): the environment, logging, memory, CPU and
  configuration.
- [2 - Tasks](tasks.md): runners, periodic tasks and triggered tasks, sync
  and async.
- [3 - Pins](pins.md): output, input, PWM and buzzer pins.
- [4 - Devices](devices.md): buttons, LEDs, NeoPixels, buzzers, melodies
  and audio, each with and without `cptkip.zero`.
- [5 - Animations](animations.md): Adafruit's animations and `Flicker`.
- [6 - Network](network.md): a web server and web requests.
