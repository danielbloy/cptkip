# Configuration and CPU

## Configuration

`cptkip.config.configuration` loads your `config.py` and then your
`device.py`, if they exist, and makes every name in them available as an
attribute:

```python
import cptkip.config.configuration as config

log.info("Test value:", config.TEST_VALUE)
```

Once both files are loaded, it sets the log level from `LOG_LEVEL`. So log
messages before the import use the default level, `WARNING`, and messages
after it use yours. The
[configuration example](../examples/core.md#c-load-config-values) shows
this.

The settings that cptkip itself uses, such as `LED_PIN` and
`PIXELS_COUNT`, always exist, with defaults if your files leave them out.
See [Configuration](../getting-started/configuration.md#settings-cptkip-uses).

At `INFO` level or above, loading the configuration also prints which
files it found and which devices are configured. At the default `WARNING`
level it prints nothing. Call `config.report()` to print the same summary
at any time.

To read a setting of your own that might not be there, use `hasattr()`:

```python
RUNTIME = 4
if hasattr(config, "RUNTIME"):
    RUNTIME = config.RUNTIME
```

See [Configuration](../getting-started/configuration.md) for the settings
cptkip uses and example files.

## CPU

`cptkip.cpu.cpu` reports on the processor and can restart the board.

```python
import cptkip.cpu.cpu as cpu

print(cpu.info())
# {'temperature': 24.3, 'frequency': 125000000, 'voltage': 3.3}
```

On a microcontroller, each value comes from `microcontroller.cpu`, or is
`"n/a"` if the board does not report it. On a computer, all three are
`"n/a"`.

`cpu.restart()` reboots the microcontroller. On a computer it does nothing.
