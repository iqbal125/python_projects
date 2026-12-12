"""
Task Scheduler (priority + delayed + recurring jobs)  [Hard]
Concepts: priority queue (heapq) with tie-breaking, Command pattern (jobs), lazy cancellation, injectable clock, worker threads (follow-up)

Prompt:
    "Design an in-process job scheduler. Clients submit jobs that run as soon as
    possible, after a delay, or repeatedly every N seconds. Jobs have priorities.
    Jobs can be cancelled. A failing job must not take the scheduler down."

Requirements:
    1. schedule(name, fn, *, delay=0, priority=0, interval=None) -> job_id (str).
       First run time = now + delay. delay < 0 or interval <= 0 -> ValueError.
    2. run_pending() runs every job whose run time <= now (clock), and returns
       the list of job_ids executed, in execution order:
         - earlier run time first
         - same run time: higher priority first
         - same run time and priority: FIFO by submission order
    3. Recurring jobs (interval set) are rescheduled at
       (the time run_pending executed them) + interval  (fixed-delay).
       A job executes at most once per run_pending() call.
    4. cancel(job_id) -> True if a pending job was cancelled (recurring jobs
       stop recurring), False if unknown/already finished/cancelled.
    5. If fn raises, the scheduler records it in failures() as
       (job_id, exception repr) and continues; a failing recurring job is
       still rescheduled. The job_id still appears in run_pending's result.
    6. pending_count() -> number of jobs waiting to run (cancelled excluded).
    7. next_run_time() -> earliest pending run time, or None.

Out of scope / assumptions:
    - Real threads/timers: time only advances via the injected clock and jobs
      run synchronously inside run_pending(). Persistence, cron syntax.

Follow-ups (discuss or extend):
    - Real execution: a dispatcher thread sleeping on a Condition until
      next_run_time (woken on schedule/cancel), plus a worker thread pool.
    - Fixed-rate vs fixed-delay recurrence; catching up missed runs.
    - Retries with exponential backoff; max concurrency per job type.
    - Distributed scheduling: leader election / DB row locks so a job runs once.
    - Cancellation in O(log n) vs lazy deletion (mark + skip on pop).

Suggested entities (try first without peeking!):
    Job (dataclass, order=True) - sort key (run_at, -priority, seq) + name, fn, interval, cancelled
    Scheduler                   - heap of jobs, id -> job map, clock, failures
"""

from __future__ import annotations

import time
from collections.abc import Callable
from dataclasses import dataclass, field


@dataclass(order=True)
class Job:
    run_at: float
    neg_priority: int
    seq: int
    job_id: str = field(compare=False)
    name: str = field(compare=False)
    fn: Callable[[], None] = field(compare=False, repr=False)
    interval: float | None = field(default=None, compare=False)
    cancelled: bool = field(default=False, compare=False)


class Scheduler:
    def __init__(self, clock: Callable[[], float] = time.monotonic) -> None:
        raise NotImplementedError

    def schedule(
        self,
        name: str,
        fn: Callable[[], None],
        *,
        delay: float = 0,
        priority: int = 0,
        interval: float | None = None,
    ) -> str:
        raise NotImplementedError

    def cancel(self, job_id: str) -> bool:
        raise NotImplementedError

    def run_pending(self) -> list[str]:
        raise NotImplementedError

    def failures(self) -> list[tuple[str, str]]:
        raise NotImplementedError

    def pending_count(self) -> int:
        raise NotImplementedError

    def next_run_time(self) -> float | None:
        raise NotImplementedError


# ---- scenario tests
def run_scenario() -> None:
    now = [0.0]
    sched = Scheduler(clock=lambda: now[0])
    log: list[str] = []

    def task(label: str) -> Callable[[], None]:
        return lambda: log.append(label)

    assert sched.next_run_time() is None and sched.run_pending() == []

    a = sched.schedule("a", task("a"), priority=1)
    b = sched.schedule("b", task("b"), priority=5)
    c = sched.schedule("c", task("c"), delay=10, priority=2)
    d = sched.schedule("d", task("d"), delay=5, interval=5)
    e = sched.schedule("e", task("e"))  # default priority 0
    assert len({a, b, c, d, e}) == 5
    assert sched.pending_count() == 5 and sched.next_run_time() == 0.0

    assert sched.run_pending() == [b, a, e]  # priority 5, 1, then 0
    assert log == ["b", "a", "e"]
    assert sched.pending_count() == 2 and sched.next_run_time() == 5.0

    now[0] = 4.9
    assert sched.run_pending() == []
    now[0] = 5.0
    assert sched.run_pending() == [d]  # next d at 10
    now[0] = 10.0
    assert sched.run_pending() == [c, d]  # same time: c has higher priority
    assert log[-2:] == ["c", "d"]

    # fixed-delay: run late at t=17 -> next at 22, and only once per call
    now[0] = 17.0
    assert sched.run_pending() == [d]
    now[0] = 21.9
    assert sched.run_pending() == []
    now[0] = 22.0
    assert sched.run_pending() == [d]

    assert sched.cancel(d) is True
    assert sched.cancel(d) is False
    assert sched.cancel(a) is False  # already ran (one-shot)
    assert sched.cancel("nope") is False
    now[0] = 100.0
    assert sched.run_pending() == []
    assert sched.pending_count() == 0 and sched.next_run_time() is None

    # FIFO among equal time & priority
    x = sched.schedule("x", task("x"))
    y = sched.schedule("y", task("y"))
    z = sched.schedule("z", task("z"))
    assert sched.run_pending() == [x, y, z]

    # failures are isolated; recurring failing job keeps recurring
    def boom() -> None:
        raise RuntimeError("boom")

    f = sched.schedule("f", boom, interval=1)
    ok = sched.schedule("ok", task("ok"))
    assert sched.run_pending() == [f, ok]
    assert len(sched.failures()) == 1 and sched.failures()[0][0] == f
    assert "boom" in sched.failures()[0][1]
    now[0] = 101.0
    assert sched.run_pending() == [f]
    assert len(sched.failures()) == 2
    sched.cancel(f)

    for bad in (lambda: sched.schedule("bad", task("x"), delay=-1),
                lambda: sched.schedule("bad", task("x"), interval=0)):
        try:
            bad()
            raise AssertionError("expected ValueError")
        except ValueError:
            pass
    print("task scheduler scenario passed")


if __name__ == "__main__":
    run_scenario()
