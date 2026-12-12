# Tasks and runners

Interactive projects do several things at once: blink an LED, watch a
button, play a tune. `cptkip.task` does this with **tasks**, small functions
that each do a little work and return, and **runners**, which call the tasks
in turn.

Every task and runner comes in two versions:

| Synchronous                | Asynchronous                     |
|----------------------------|----------------------------------|
| `basic_runner`             | `basic_runner_async`             |
| `reliable_runner`          | `reliable_runner_async`          |
| `periodic_task`            | `periodic_task_async`            |
| `triggered_task`           | `triggered_task_async`           |
| `triggered_events_task`    | `triggered_events_task_async`    |
| `memory_monitor_task`      | `memory_monitor_task_async`      |

!!! tip "Sync or async?"
    Prefer the synchronous versions on a microcontroller. The `asyncio`
    library alone uses about 8Kb of RAM, and the async examples use about
    twice the RAM of the sync ones (32Kb against 16Kb on a Pico). Use async
    when you already use `asyncio`, or when a task must wait on something.

## The shape of a task

A **synchronous task** is a function that takes no arguments and returns a
`bool`: `True` to be called again, `False` when it has finished. It must
return quickly, so that the other tasks get their turn.

```python
def task() -> bool:
    do_a_little_work()
    return not finished
```

An **asynchronous task** is an `async` function that takes no arguments. It
loops for as long as it needs to, and must `await` regularly, at least
`await asyncio.sleep(0)`, so that the other tasks get their turn.

```python
async def task() -> None:
    while not finished:
        do_a_little_work()
        await asyncio.sleep(0)
```

## Runners

### Basic runner

`basic_runner.run()` calls each task in turn until every task has finished.
It does no error handling: an exception stops the program.

```python
import cptkip.task.basic_runner as runner

runner.run(one, two)
```

Pass `continue_func` to stop early. The runner stops as soon as it returns
`False`:

```python
from cptkip.task.limiters import duration_limiter

runner.run(one, two, continue_func=duration_limiter(10))
```

`basic_runner_async.run()` works the same way for async tasks, and cancels
any that are still running when `continue_func` returns `False`.

### Reliable runner

`reliable_runner.run()` is a basic runner that catches exceptions. When a
task raises one, the runner logs a warning, and the stack trace too if the
log level is `DEBUG`. Then:

- with `restart_on_exception=True` (the default), keeps calling the task;
- with `restart_on_exception=False`, drops the task.

```python
import cptkip.task.reliable_runner as runner

runner.run(one, two, restart_on_exception=True)
```

Use it for a project that must keep running, such as an installation left
on all day. `reliable_runner_async.run()` does the same for async tasks.

### Limiters

`cptkip.task.limiters` makes ready-made `continue_func` functions:

- `count_limiter(total)` returns `True` for its first `total` calls.
- `duration_limiter(seconds)` returns `True` until `seconds` after its first
  call.

## Periodic tasks

A task that does its own timing drifts: if it schedules the next run for
"now plus the interval", every delay adds up. `periodic_task.create()`
wraps a function so it runs at a fixed frequency without drift.

```python
import cptkip.task.periodic_task as periodic_task

blink = periodic_task.create(led.toggle, frequency=4)   # 4 times a second
poll = periodic_task.create(button.update)              # As often as possible
runner.run(blink, poll)
```

| Parameter       | Meaning                                                              |
|-----------------|----------------------------------------------------------------------|
| `func`          | The function to call. It takes no arguments.                        |
| `frequency`     | Calls per second. `0`, the default, means as fast as possible.      |
| `continue_func` | Called before each run. The task finishes when it returns `False`.  |
| `begin`         | Called once, before anything else, even if `continue_func` would stop the task at once. |
| `end`           | Called once, when the task finishes.                                |
| `initial_delay` | Seconds to wait before the first call of `func`.                    |

The period is worked out with whole numbers of nanoseconds, so it stays
exact on CircuitPython, whose floats are only 30 bits. If `func` runs late,
for example because another task was slow, any missed calls are skipped
rather than run in a burst.

`periodic_task_async` sleeps until `func` is next due, waking at least
`PERIODIC_LOOP_WAIT_RATIO` (8) times a period to check `continue_func`, so
it leaves the processor free for other tasks. With a frequency of `0` it
runs as fast as possible.

Periodic tasks use a little more RAM than a plain task, which is the price
of having no drift. Compare the
[trivial](../examples/tasks.md#a-two-trivial-tasks) and
[periodic](../examples/tasks.md#c-two-periodic-tasks) examples.

## Triggered tasks

`triggered_task.create()` waits for a trigger, then runs for a set
duration. Use it for "when the button is pressed, flash for 2 seconds".

```python
from cptkip.task.triggered_task import create, Trigger

trigger = Trigger(False)
task = create(trigger, 2.0, begin=lights_on, func=animate, end=lights_off)

# Elsewhere, for example in a button's click handler:
trigger.triggered = True
```

- `trigger` is any function that returns `True` to start the task.
- `begin` is called once when the trigger fires.
- `func` is called on every pass while the task is active.
- `end` is called once when the duration is up, or if `continue_func`
  stops the task early.

At least one of `begin`, `func` and `end` is needed. Once triggered, the
task ignores the trigger until it has finished.

`Trigger` is a small helper, defined in `cptkip.task.trigger` and
available from each triggered task module. Calling it returns its
`triggered` value and resets it to `False`, so each trigger fires once. A plain lambda, such as
`lambda: pressed`, fires again each time the task finishes, for as long as
`pressed` stays `True`.

## Triggered events tasks

`triggered_events_task.create()` waits for a trigger, then fires a list of
events, each at its own time after the trigger.

```python
from cptkip.task.triggered_events_task import create, Trigger

events = [
    (0.0, "red"),              # (seconds, value): calls callback("red")
    (1.0, "green"),
    (2.0, None, lights_off),   # (seconds, value, func): calls lights_off(None)
    (2.5,),                    # (seconds): calls callback(None)
]
task = create(Trigger(False), events, callback=set_colour)
```

Each event is a tuple of one to three values: the time in seconds after the
trigger, a value to pass, and a function to call. An event with no function
uses `callback`, which is then required. An event must have at least one
value: an empty tuple raises a `ValueError`.

The events need not be in order. They fire in time order, and events with
the same time fire in the order you gave them. The task sorts them once,
when it is created, so nothing is allocated while it runs. It finishes its
run when the last event has fired, calling `end` if given.

## Memory monitor

`memory_monitor_task.create()` samples memory usage and reports it at the
rates you choose. Add it to a runner while you tune your program:

```python
from cptkip.task import memory_monitor_task

monitor = memory_monitor_task.create(sample_frequency=10, report_frequency=1)
runner.run(monitor, one, two)
```

Frequencies can be fractional, to sample or report less than once a
second. For example, `report_frequency=1/60` reports once a minute. A
frequency of `0` or less means once a second. The async version sleeps
until the next sample or report is due.

It costs about 3Kb of RAM, and many processor cycles, so take it out when
you have finished.

See the [Tasks examples](../examples/tasks.md), and the
[API reference](../reference/task.md).
