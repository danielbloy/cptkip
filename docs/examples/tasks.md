# 2 - Tasks

See the [Tasks and runners](../guides/tasks.md) guide. Each example comes in
a synchronous and an asynchronous version.

## a_two_trivial_tasks.py { #a-two-trivial-tasks }

Two tasks print `one` and `two`, every 0.3 and 0.5 seconds. Each task does
its own timing, which uses little RAM but drifts, because each next time is
worked out from now.

```python
--8<-- "examples/2 - Tasks/a_two_trivial_tasks.py"
```

## b_two_trivial_async_tasks.py { #b-two-trivial-async-tasks }

The same, with async tasks. Async uses about 10Kb more RAM.

```python
--8<-- "examples/2 - Tasks/b_two_trivial_async_tasks.py"
```

## c_two_periodic_tasks.py { #c-two-periodic-tasks }

The same two tasks, wrapped as periodic tasks so they do not drift, at the
cost of slightly more RAM.

```python
--8<-- "examples/2 - Tasks/c_two_periodic_tasks.py"
```

## d_two_periodic_async_tasks.py { #d-two-periodic-async-tasks }

```python
--8<-- "examples/2 - Tasks/d_two_periodic_async_tasks.py"
```

## e_triggered_task.py { #e-triggered-task }

After a second, the first task sets a trigger. That starts a triggered task
that toggles the LED. The trigger is never cleared, so the LED keeps
toggling every 0.5 seconds.

```python
--8<-- "examples/2 - Tasks/e_triggered_task.py"
```

## e_triggered_task_async.py { #e-triggered-task-async }

```python
--8<-- "examples/2 - Tasks/e_triggered_task_async.py"
```

## f_triggered_events_task.py { #f-triggered-events-task }

A self-resetting `Trigger` starts a list of timed events that turn the LED
on and off. The events are deliberately out of order, and show each form
of event tuple: time only, time and value, and time, value and function.

```python
--8<-- "examples/2 - Tasks/f_triggered_events_task.py"
```

## f_triggered_events_task_async.py { #f-triggered-events-task-async }

```python
--8<-- "examples/2 - Tasks/f_triggered_events_task_async.py"
```

## g_reliable_runner.py { #g-reliable-runner }

The first task raises an exception each time it prints. The reliable
runner logs it and keeps running the task.

```python
--8<-- "examples/2 - Tasks/g_reliable_runner.py"
```

## g_reliable_runner_async.py { #g-reliable-runner-async }

```python
--8<-- "examples/2 - Tasks/g_reliable_runner_async.py"
```
