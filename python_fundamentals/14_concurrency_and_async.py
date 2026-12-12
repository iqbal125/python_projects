"""14 - Concurrency: threads, process pools, asyncio.

THE GIL (CPython's Global Interpreter Lock): only one thread executes Python bytecode
at a time in a process. Consequences:
  * Threads help for I/O-bound work (network, disk, sleep): the GIL is released while waiting.
  * Threads do NOT speed up CPU-bound pure-Python work -> use processes
    (ProcessPoolExecutor / multiprocessing), or C extensions (numpy) that release the GIL.
  * asyncio = single thread, cooperative multitasking; best for many concurrent I/O waits.
  * The GIL does NOT make `x += 1` atomic across threads -> still need a Lock.
  (3.13+ has an experimental free-threaded "no-GIL" build, python3.13t.)
"""

import asyncio
import threading
import time
from concurrent.futures import ProcessPoolExecutor, ThreadPoolExecutor, as_completed


def demo_threading_lock():
    counter = 0
    lock = threading.Lock()

    def work(n):
        nonlocal counter
        for _ in range(n):
            with lock:  # read-modify-write must be protected
                counter += 1

    threads = [threading.Thread(target=work, args=(10_000,)) for _ in range(4)]
    for t in threads:
        t.start()
    for t in threads:
        t.join()  # wait for completion
    assert counter == 40_000

    # Event: one thread signals others
    ready = threading.Event()
    got = []
    t = threading.Thread(target=lambda: (ready.wait(), got.append("go")))
    t.start()
    ready.set()
    t.join()
    assert got == ["go"]


def io_task(x):
    time.sleep(0.05)  # simulated I/O; releases the GIL
    return x * 2


def cpu_task(n):
    return sum(i * i for i in range(n))  # must be top-level (picklable) for processes


def demo_executors():
    start = time.perf_counter()
    with ThreadPoolExecutor(max_workers=8) as pool:
        results = list(pool.map(io_task, range(8)))  # preserves input order
    elapsed = time.perf_counter() - start
    assert results == [0, 2, 4, 6, 8, 10, 12, 14]
    assert elapsed < 0.3  # ~0.05s in parallel, not 0.4s sequentially

    # submit() -> Future; as_completed yields in completion order
    with ThreadPoolExecutor() as pool:
        futures = {pool.submit(io_task, i): i for i in range(3)}
        done = {futures[f]: f.result() for f in as_completed(futures)}
    assert done == {0: 0, 1: 2, 2: 4}

    # Exceptions surface when calling .result()
    with ThreadPoolExecutor() as pool:
        fut = pool.submit(lambda: 1 / 0)
        try:
            fut.result()
            raise AssertionError
        except ZeroDivisionError:
            pass

    # Processes: true parallelism for CPU work. On Windows/macOS (spawn), the pool
    # MUST be created under `if __name__ == "__main__":` and functions must be importable.
    with ProcessPoolExecutor(max_workers=2) as pool:
        assert list(pool.map(cpu_task, [10, 100])) == [cpu_task(10), cpu_task(100)]


# ---------------- asyncio ----------------
async def fetch(i: int, delay: float = 0.05) -> int:
    await asyncio.sleep(delay)  # yields control to the event loop
    return i * 10


async def demo_gather_and_tasks():
    start = time.perf_counter()
    results = await asyncio.gather(*(fetch(i) for i in range(5)))  # run concurrently
    assert results == [0, 10, 20, 30, 40]  # order matches arguments
    assert time.perf_counter() - start < 0.2

    task = asyncio.create_task(fetch(7))  # starts running in background now
    assert await task == 70

    # gather(return_exceptions=True) collects errors instead of failing fast
    async def boom():
        raise ValueError("x")

    res = await asyncio.gather(fetch(1, 0), boom(), return_exceptions=True)
    assert res[0] == 10 and isinstance(res[1], ValueError)

    # TaskGroup (3.11+): structured concurrency, cancels siblings on failure
    async with asyncio.TaskGroup() as tg:
        t1 = tg.create_task(fetch(1, 0.01))
        t2 = tg.create_task(fetch(2, 0.01))
    assert (t1.result(), t2.result()) == (10, 20)


async def demo_semaphore():
    sem = asyncio.Semaphore(2)  # at most 2 concurrently (e.g., rate-limit HTTP calls)
    active = peak = 0

    async def limited(i):
        nonlocal active, peak
        async with sem:
            active += 1
            peak = max(peak, active)
            await asyncio.sleep(0.02)
            active -= 1
            return i

    assert await asyncio.gather(*(limited(i) for i in range(6))) == list(range(6))
    assert peak == 2


async def demo_timeout():
    try:
        async with asyncio.timeout(0.05):  # 3.11+; older: asyncio.wait_for(coro, 0.05)
            await asyncio.sleep(1)
        raise AssertionError
    except TimeoutError:
        pass
    assert await asyncio.wait_for(fetch(1, 0), timeout=1) == 10


async def demo_queue():
    q: asyncio.Queue[int | None] = asyncio.Queue(maxsize=3)  # bounded -> backpressure
    consumed = []

    async def producer():
        for i in range(5):
            await q.put(i)  # waits if full
        await q.put(None)  # sentinel: "no more items"

    async def consumer():
        while (item := await q.get()) is not None:
            consumed.append(item * item)
            q.task_done()

    await asyncio.gather(producer(), consumer())
    assert consumed == [0, 1, 4, 9, 16]


async def async_main():
    await demo_gather_and_tasks()
    await demo_semaphore()
    await demo_timeout()
    await demo_queue()


if __name__ == "__main__":
    demo_threading_lock()
    demo_executors()
    asyncio.run(async_main())  # entry point: creates & closes the event loop
    print("14_concurrency_and_async: all checks passed")
