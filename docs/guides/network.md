# Network

`cptkip.network` gives a board, or a computer, a small web server and a
way to make web requests, with the same code on both.

!!! warning "Memory"
    Networking is expensive. `cptkip.network.requests` uses 30Kb to 40Kb of
    RAM, and `cptkip.network.biplane` about 20Kb.

On a microcontroller, both read your Wi-Fi details from the board's
`settings.toml`, using `cptkip.network.settings`:

- `WIFI_SSID` and `WIFI_PASSWORD`, or else
- CircuitPython's standard `CIRCUITPY_WIFI_SSID` and
  `CIRCUITPY_WIFI_PASSWORD`. With these names, CircuitPython connects to
  Wi-Fi itself when the board starts.

If the board is already connected, cptkip uses that connection rather than
connecting again. If neither pair of settings is there, a `ValueError` is
raised.

## Making requests

`cptkip.network.requests` gives you a `requests` object. On a computer it
is the [requests](https://requests.readthedocs.io/) package. On a
microcontroller, importing it connects to Wi-Fi and makes an
`adafruit_requests` session.

```python
from cptkip.network.requests import requests

with requests.get("https://httpbin.org/get", timeout=4) as response:
    print(response.status_code, response.json())
```

The two libraries are similar but not identical, so keep to the features
they share. See the
[adafruit_requests API](https://docs.circuitpython.org/projects/requests/en/latest/api.html).

## Running a server

`cptkip.network.biplane` is a copy of
[Biplane](https://github.com/Uberi/biplane), a small non-blocking web
server, changed to work on Windows and with cptkip's runners. Add routes
with the `route` decorator. Each returns a `Response`:

```python
from cptkip.network.biplane import Server, Response
import cptkip.task.basic_runner as runner

server = Server()


@server.route("/", "GET")
def main(query_parameters, headers, body):
    return Response("<b>Hello, world!</b>", content_type="text/html")


runner.run(server.create_task(), blink, poll)
```

`create_task()` starts the server and returns a synchronous
[task](tasks.md), so the server runs alongside your other tasks. Each call
handles a little of the network traffic and returns.

- On a computer, the server listens on this computer's IP address, on port
  `5001`. The address and port are looked up when the server starts, not
  when the module is imported.
- On a microcontroller, it connects to Wi-Fi, listens on port `80`, and
  advertises itself by mDNS as `HOSTNAME`. That comes from
  `settings.toml`, then from your configuration, then defaults to `app`.

!!! note "Licence"
    `cptkip/network/biplane.py` is under the MIT licence, like the original
    Biplane, not CC BY-NC-SA. See [Licence](../licence.md).

See the [Network examples](../examples/network.md), and the
[API reference](../reference/network.md).
