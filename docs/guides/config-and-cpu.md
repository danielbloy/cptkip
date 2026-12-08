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

To read a setting that might not be there, use `hasattr()`:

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
