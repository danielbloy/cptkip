# Installing

## On a computer

cptkip supports Python 3.12, 3.13 and 3.14. Clone the repository, make a
virtual environment, and install cptkip and its dependencies:

```bash
git clone https://github.com/danielbloy/cptkip.git
cd cptkip
python -m venv .venv
source .venv/bin/activate        # On Windows: .venv\Scripts\activate
pip install -r requirements.txt
pip install -e .
```

`requirements.txt` includes the Adafruit libraries that cptkip builds on
(`adafruit-circuitpython-debouncer`, `adafruit-circuitpython-led-animation`
and `adafruit-circuitpython-neopixel`), plus `psutil` for memory reporting
and `requests` for networking.

Check that it works by running an example:

```bash
python "examples/1 - Core/a_environment_log_and_memory.py"
```

The first line of output tells you what cptkip has found:

```text
Running on linux. Pins are not available.
```

### With pins, through Blinka

To use real pins from your computer, set up Blinka using Adafruit's guide
[CircuitPython Libraries on any Computer with Raspberry Pi Pico](https://learn.adafruit.com/circuitpython-libraries-on-any-computer-with-raspberry-pi-pico/overview).
Then set the environment variable `BLINKA_U2IF=1` when you run your
program. cptkip only looks for Blinka's pins when that variable is set.

!!! warning "Blinka's limits"
    Blinka is much slower than running on the device itself. More than one
    strand of NeoPixels does not work properly, ultrasonic sensors give
    poor readings, and audio is not available. Always test on the device
    you will run on.

## On a microcontroller

1. Install CircuitPython on your board. Download it from
   [circuitpython.org](https://circuitpython.org/).
2. Copy the `cptkip` folder, or only the parts of it you need, to the root
   of the board.
3. Copy the libraries that those parts need into the `lib` folder on the
   board. A tested set for each CircuitPython version is in the
   repository's `CircuitPython/<version>/lib` folder.
4. Copy a `config.py` to the root of the board. See
   [Configuration](configuration.md).

### Which libraries each module needs

| cptkip module                                     | Libraries for `lib`                                    |
|---------------------------------------------------|--------------------------------------------------------|
| `core`, `config`, `cpu`, `pin`                     | None                                                   |
| `task` (sync)                                     | None                                                   |
| `task` (async: any `*_async` module)              | `asyncio`, `adafruit_ticks`                            |
| `device.button`, `zero.button`                    | `adafruit_debouncer`, `adafruit_ticks`                 |
| `device.pixels`, `zero.pixels`                    | `neopixel`                                             |
| `animation`, `zero.led`, `zero.pixels`            | `adafruit_led_animation`                               |
| `network.requests`                                | `adafruit_requests`, `adafruit_connection_manager`     |

### Saving space with compiled releases

A board's flash is small. Each [release](https://github.com/danielbloy/cptkip/tree/main/releases)
is a zip of cptkip compiled with `mpy-cross`, which shrinks the `cptkip`
folder from over 100Kb to about 30Kb and makes it faster to load. Unzip a
release and copy its `cptkip` folder to your board in place of the source.
See [Packaging and releases](../development/packaging.md).

### Networking

The network modules read your Wi-Fi details from the board's
`settings.toml`:

```toml
WIFI_SSID = "your-network"
WIFI_PASSWORD = "your-password"
HOSTNAME = "app"   # optional: the server's mDNS name
```
