# 1 - Core

See the [Core](../guides/core.md) and
[Configuration and CPU](../guides/config-and-cpu.md) guides.

## a_environment_log_and_memory.py { #a-environment-log-and-memory }

Finds out about the environment, logs at each level, and reports memory
usage before and after garbage collection.

```python
--8<-- "examples/1 - Core/a_environment_log_and_memory.py"
```

## b_display_cpu_details.py { #b-display-cpu-details }

Logs the CPU's temperature, frequency and voltage.

```python
--8<-- "examples/1 - Core/b_display_cpu_details.py"
```

## c_load_config_values.py { #c-load-config-values }

Loads `config.py`. The first message is not shown, because the log level
is still the default, `WARNING`. Loading the configuration sets it to
`INFO`, so the messages after that are shown.

```python
--8<-- "examples/1 - Core/c_load_config_values.py"
```
