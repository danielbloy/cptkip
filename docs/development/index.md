# Development

This section is for working on cptkip itself.

## Setting up

cptkip is developed in [PyCharm](https://www.jetbrains.com/pycharm/), with a
virtual environment and [pytest](https://docs.pytest.org/). Any editor will
do. It is tested on Python 3.12, 3.13 and 3.14.

```bash
python -m venv .venv
source .venv/bin/activate        # On Windows: .venv\Scripts\activate
pip install -r requirements.txt
pip install -e .
```

!!! tip "No `__pycache__` folders"
    `__pycache__` folders get in the way when you copy cptkip to a board
    with little space. Set `PYTHONDONTWRITEBYTECODE=1` in your run
    configuration to stop Python making them.

To work with real pins from your computer, see
[Installing with Blinka](../getting-started/installing.md#with-pins-through-blinka).

## The repository

| Folder or file     | What it holds                                                               |
|--------------------|-----------------------------------------------------------------------------|
| `cptkip/`          | The library.                                                                |
| `tests/`           | Unit tests, one folder per module, mirroring `cptkip/`.                     |
| `examples/`        | [Example scripts](../examples/index.md), which are also run as tests.       |
| `validate/`        | [Validation scripts](../validation/index.md), for checking on a real board. |
| `microcontrollers/`| `device.py` files and performance results for the supported boards.         |
| `CircuitPython/`   | The Adafruit libraries, compiled for each CircuitPython version. Do not edit. |
| `releases/`        | Packaged releases.                                                          |
| `docs/`            | This site.                                                                  |
| `config.py`        | The configuration used by the examples and validation scripts.              |
| `package.py`       | Compiles cptkip for release. See [Packaging](packaging.md).                 |

## Testing

CI runs these on every push, on Python 3.12, 3.13 and 3.14:

```bash
# Stop on syntax errors and undefined names, in all the code that runs
flake8 cptkip examples validate tests --count --select=E9,F63,F7,F82 --show-source --statistics

# Style and complexity, for information only
flake8 cptkip --count --exit-zero --max-complexity=10 --max-line-length=127 --statistics

# Unit tests
pytest tests/

# Examples. PYTHONPATH makes the root config.py importable.
PYTHONPATH=../.. pytest examples/

# Validation scripts, on a computer
PYTHONPATH=. python validate/validate_all.py
```

CI also builds the wheel, installs it in a clean virtual environment and
imports cptkip from outside the repository. This catches files missing
from the package:

```bash
pip wheel --no-deps -w dist .
python -m venv /tmp/wheel-venv
/tmp/wheel-venv/bin/pip install dist/*.whl
cd /tmp && /tmp/wheel-venv/bin/python -c "import cptkip.task.basic_runner"
```

The example tests set `CI` for each example, as CI does, so the server
examples finish quickly and the tests pass locally too.

Put the tests for `cptkip/<module>/<file>.py` in
`tests/cptkip/<module>/test_<file>.py`. Shared helpers are in
`tests/cptkip/utilities.py`.

## How pins are tested

The tests run with no pins. Every pin and device checks
`environment.are_pins_available()` before it touches hardware, and keeps
its state in memory when there is none, so the tests can check the values
your code sets. The CircuitPython-only modules, such as `board`,
`digitalio` and `pwmio`, are only imported when pins are available.

When you add a device, follow the same pattern:

```python
import cptkip.core.environment as environment

if environment.are_pins_available():
    import pwmio


class MyDevice:
    def __init__(self, pin):
        if environment.are_pins_available() and pin is None:
            raise ValueError("pin cannot be None")

        self._pwm = None
        if environment.are_pins_available():
            self._pwm = pwmio.PWMOut(pin)
```

## Style

There is no formatter configuration in the repository. Code is formatted
by PyCharm's default formatter: four-space indents, double-quoted strings,
and PEP 8 blank lines and import order. Keep lines within 127 characters
and functions within a complexity of 10.

Keep memory in mind, above all in `core`, `device` and `animation`: avoid
needless allocations and heavy abstractions. See
[Performance](../validation/performance.md#lessons-learned).
