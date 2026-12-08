# 6 - Network

See the [Network](../guides/network.md) guide. On a board, these need
`WIFI_SSID` and `WIFI_PASSWORD` in `settings.toml`.

## a_simple_server.py { #a-simple-server }

A web server with one page, which says "Hello, world!".

```python
--8<-- "examples/6 - Network/a_simple_server.py"
```

## b_simple_client.py { #b-simple-client }

Makes `GET` and `POST` requests, reporting memory usage between them.

```python
--8<-- "examples/6 - Network/b_simple_client.py"
```

## c_complex_server.py { #c-complex-server }

A web server whose page queues a lion's roar, while an LED blinks, the
NeoPixels pulse and a memory monitor reports. It shows a board doing
several things at once while it serves web pages.

```python
--8<-- "examples/6 - Network/c_complex_server.py"
```
