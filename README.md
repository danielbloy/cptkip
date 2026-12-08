# Circuit Python Toolkit for Interactive Projects (CPTKIP)

Please see my website [Code Club Adventures](http://codeclubadventures.com/) for more coding
materials.

## Origins

For details of the origins of this project,
see [pico-interactive](https://github.com/danielbloy/pico-interactive). This project is expected to
be significantly different in structure and principles from the original project, so I've decided to
make it and new project rather than a version 2 of
[pico-interactive](https://github.com/danielbloy/pico-interactive) which I will continue to support
as I use it in lots of my existing projects.

Rather than focus on a single universal framework (aimed primarily at Raspberry Pi Pico based
boards), this project aims to be more of a toolkit that supports a wide range of CircuitPython
divides as well as standard Python on a computer. It is designed to be both simpler to use and
simpler to extend/maintain than `pico-interactive` which requires a fair bit more boilerplate to add
new functionality. I have also tried to reduce the memory demands of using some of the lower level
modules such as logging which can be found in the `core` module.

## Overview

Full documentation, including guides, examples and an API reference, is available at
<https://danielbloy.github.io/cptkip/>.

For information on how to setup a development environment, see
[development_environment.md](development_environment.md).

The structure of the project is arranged in the following modules (listed in order of importance):

* `core` - required for every `cptkip` project as it provides information about execution
  environment, memory and logging. It has no dependencies on other `cptkip` packages.
* `config` - provides overridable configuration properties.
* `cpu` - provides information about the CPU and provides some operations.
* `task` - provides async thread runners and task scheduling that works across all supported
  platforms (CircuitPython and Python).
* `pin` - provides an abstraction layer to support environments with no physical pins.
* `device` - provides abstractions for hardware components.
* `animation` - provides additional animations, currently just `Flicker`.
* `network` - provides network support, both server and client.
* `zero` - provides convenience functions that uses the configuration data to simplify creating
  devices.

The packages and their dependencies are illustrated in the table below.

|                    | `cptkip.core` | `cptkip.config` | `cptkip.cpu` | `cptkip.pin` | `cptkip.task` | `cptkip.device` | `cptkip.animation` | `cptkip.network` |
|--------------------|:-------------:|:---------------:|:------------:|:------------:|:-------------:|:---------------:|:------------------:|:----------------:|
| `cptkip.core`      |      n/a      |                 |              |              |               |                 |                    |                  |
| `cptkip.config`    |      yes      |       n/a       |              |              |               |                 |                    |                  |
| `cptkip.cpu`       |      Yes      |                 |     n/a      |              |               |                 |                    |                  |
| `cptkip.pin`       |      Yes      |                 |              |     n/a      |               |                 |                    |                  |
| `cptkip.task`      |      Yes      |                 |              |              |      n/a      |                 |                    |                  |
| `cptkip.device`    |      Yes      |                 |              |     Yes      |               |       n/a       |                    |                  |
| `cptkip.animation` |               |                 |              |              |               |                 |        n/a         |                  |
| `cptkip.network`   |      Yes      |                 |              |              |               |                 |                    |       n/a        |

## Performance

This project has been implemented in a manner that is sensitive to memory usage to try and reduce
the overhead of the framework as much as possible. Gathering accurate statistics on memory usage is
tricky as it is not an exact science as each small change to the framework impacts its performance.
Notwithstanding, there is a script called`validate/validate_performance.py` which is used to
generate some useful data on both memory usage and general performance of the framework. From that
script, we can see the following when run on a Raspberry Pi Pico (for more detailed information, see
`devices/performance_results/pico.txt`). The performance tests were executed using the "compiled"
version of the library. Please note that all performance results should be considered indicative
only and not conclusive evidence of the actual performance you will get in your projects:

* A basic script without using the framework requires 1 to 1.5Kb of RAM.
* The `cptkip.core.environment` module uses about 1.5Kb of RAM.
* The `adafruit_logging` library requires about 7.5Kb of RAM.
* The `cptkip.core.logging` module uses about 3Kb of RAM.
* The `cptkip.core.memory` module uses about 4Kb of RAM.
* The `cptkip.core.cpu` module uses about 2Kb of RAM.
* The `cptkip.config.configuration` module uses about 4Kb of RAM.
* The `asyncio` library uses about 8Kb of RAM. The sync examples use less RAM than async (16Kb vs
  32Kb).
* The async example `h_basic_runner_async.py` is slower than the sync version but in practical
  examples it probably doesn't make a material difference - more testing would be required.
* The `cptkip.task.memory_monitor_task` (sync and async) uses about 3Kb of RAM but is expensive in
  cycles.
* The `cptkip.network.requests` module uses about 30Kb to 40Kb of RAM.
* The `cptkip.network.biplane` module uses about 20Kb of RAM.

### Lessons learned

* Prefer small modules with only a few items of functionality over larger modules to save RAM.
* F strings are expensive in temporary memory usage, it's more efficient to use `print()` with
  multiple arguments.

## Setting up a Development Environment

For details on setting up a development environment for this project, see
[development_environment.md](./development_environment.md).

In PyCharm, the following "Project Structure" is used:

![Project Structure](./project_structure.png)

## Roadmap and Changelog

For information on current development priorities, see [roadmap](./roadmap.md). For details of
releases, see [changelog](./changelog.md).

## Packaging

To package `cptkip` using `mpy-cross` for CircuitPython, first make sure you have a suitable version
of `mpy-cross` available on your computer. You can download it from:

* [Adafruit mpy-cross S3](https://adafruit-circuit-python.s3.amazonaws.com/index.html?prefix=bin/mpy-cross/)

The file `package.py` will run `mpy-cross` over the entire `cptkip` directory, compiling it down for
you into the `package` directory. It will also copy across any required data files (specifically the
`cptkip/mp3.mp3` file). To make a release, this can then be zipped up and copied into the `releases`
directory. An example command-line execution on Windows is:

`PS C:\Workspace\repos\cptkip> python package.py --mpy-cross ..\mpy-cross-windows-10.2.1-1-g2bf4d29adc.static.exe`

You can find more information about using this at:

* [Creating and sharing a CircuitPython library](https://learn.adafruit.com/creating-and-sharing-a-circuitpython-library)

Each release is made available in the `releases` directory as a zip file.

### Version information

The `package.py` file updates the `__version__` property in the file `cptkip.__init__.py` after it
has copied it across to the `package` directory. To ensure the file is easy to read, it is not run
through `mpy-cross` so it stays as text. The version information is taken from the `pyproject.toml`
file.

## Officially supported microcontrollers

The `cptkip` should work on most supported CircuitPython microcontroller boards. There are however
differences between these boards so support for all functionality cannot be guaranteed. As part
of the release process I do run and validate against a set of microcontrollers that I use. These can
be considered "officially supported". Using a board that is a variation of one of the vanilla boards
should also be fine in almost all circumstances.

## License

Copyright 2026 Daniel Bloy

All materials provided in this project (except `cptkip/network/biplane.py`) is licensed under the
Creative Commons Attribution-NonCommercial-ShareAlike 4.0 International License. To view a copy of
this license, visit <https://creativecommons.org/licenses/by-nc-sa/4.0/>.

In summary, this means that you are free to:

* **Share** — copy and redistribute the material in any medium or format.
* **Adapt** — remix, transform, and build upon the material.

Provided you follow these terms:

* **Attribution** — You must give appropriate credit , provide a link to the license, and indicate
  if changes were made. You may do so in any reasonable manner, but not in any way that suggests the
  licensor endorses you or your use.
* **NonCommercial** — You may not use the material for commercial purposes.
* **ShareAlike** — If you remix, transform, or build upon the material, you must distribute your
  contributions under the same license as the original.

### Biplane license

The file `cptkip/network/biplane.py` is a modified version of
https://github.com/Uberi/biplane/blob/main/biplane.py available
from https://github.com/Uberi/biplane
and is distributed under an MIT license. Therefore, the file `cptkip/network/biplane.py` is also
provided under the same MIT license which is available at
https://github.com/Uberi/biplane/blob/main/LICENSE.txt.
