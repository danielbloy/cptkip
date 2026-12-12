# Packaging and releases

A release compiles cptkip with `mpy-cross`, which turns each `.py` file into
a smaller, faster-loading `.mpy` file. It shrinks the `cptkip` folder from
over 100Kb to about 30Kb.

## Getting mpy-cross

Download the `mpy-cross` that matches your version of CircuitPython from
[Adafruit's S3 bucket](https://adafruit-circuit-python.s3.amazonaws.com/index.html?prefix=bin/mpy-cross/).

## Packaging

`package.py` compiles every `.py` file under `cptkip` into the `package`
folder, keeping the folder structure, and copies other files, such as
`cptkip/mp3.mp3`, as they are.

```bash
python package.py --mpy-cross <path-to-mpy-cross>
```

| Option        | Default                           | Meaning                                |
|---------------|-----------------------------------|----------------------------------------|
| `--mpy-cross` | Required                          | The path to the `mpy-cross` program.   |
| `--source`    | `cptkip`                          | The folder to compile.                 |
| `--output`    | `package`, next to the source     | Where to put the compiled files.       |

For example, on Windows:

```powershell
python package.py --mpy-cross ..\mpy-cross-windows-10.2.1-1-g2bf4d29adc.static.exe
```

## The version number

The version is set in `pyproject.toml`. `package.py` copies
`cptkip/__init__.py` without compiling it, so it stays readable, and sets
its `__version__` to that version. The source file is not changed.

On a board, check which version you have with:

```python
import cptkip
print(cptkip.__version__)
```

## Making a release

1. Update the version in `pyproject.toml`, and add the release to
   `changelog.md`.
2. Run the [validation](../validation/index.md) on each
   [supported microcontroller](../validation/microcontrollers.md), and
   update its performance results. Compare the new results with the old
   ones using `microcontrollers/compare_results.py`; see
   [Comparing results](../validation/performance.md#comparing-results).
3. Run `package.py`.
4. Zip the `package` folder as `cptkip-<version>.zip`, and put it in the
   `releases` folder.

See also Adafruit's guide,
[Creating and sharing a CircuitPython library](https://learn.adafruit.com/creating-and-sharing-a-circuitpython-library).
