# API reference

These pages are built from the docstrings and signatures in the source
code, so they always match it. For an explanation of how the pieces fit
together, read the [Guides](../guides/index.md) first.

| Module                              | Contents                                                            |
|-------------------------------------|---------------------------------------------------------------------|
| [`cptkip.core`](core.md)            | `environment`, `logging`, `memory`, `control`                       |
| [`cptkip.config`](config.md)        | `configuration`                                                     |
| [`cptkip.cpu`](cpu.md)              | `cpu`                                                               |
| [`cptkip.pin`](pin.md)              | `OutputPin`, `InputPin`, `PwmPin`, `BuzzerPin`                      |
| [`cptkip.task`](task.md)            | Runners, limiters, periodic, triggered, triggered events and memory monitor tasks |
| [`cptkip.device`](device.md)        | `Button`, `Led`, `Pixels`, `Buzzer`, `Melody`, `MelodySequence`, `Audio`, `Queue` |
| [`cptkip.animation`](animation.md)  | `Flicker`                                                           |
| [`cptkip.network`](network.md)      | `requests`, the Biplane `Server` and `Response`                     |
| [`cptkip.zero`](zero.md)            | `create_*` helpers, `run_for`, `update_for`                         |
