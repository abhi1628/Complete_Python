# 15 Concurrency

Doing several things at once with threads, processes and asyncio.

## Key points

| Approach | Best for | Notes |
| --- | --- | --- |
| `threading` / `ThreadPoolExecutor` | I/O-bound work: network, disk, waiting | Shared memory; protect shared state with locks |
| `multiprocessing` / `ProcessPoolExecutor` | CPU-bound pure Python | Separate memory; arguments and results are pickled |
| `asyncio` | Many concurrent I/O operations (thousands of sockets) | One thread; code must use `await` and async libraries |

- In the standard (GIL) build only one thread executes Python bytecode at a time, so threads do not speed up CPU-bound Python code. They still help with I/O, because waiting releases the GIL.
- The free-threaded build (3.13 experimental, 3.14 supported) removes the GIL; see [py3_13/free_threading.py](../19_version_features/py3_13/free_threading.py).
- A race condition happens when threads read-modify-write shared data. `threading.Lock` makes the update atomic.
- Process pools need the `if __name__ == "__main__":` guard on Windows and macOS.
- In asyncio, `await` is where a task gives up control. Never call blocking functions such as `time.sleep` or `requests.get` in a coroutine; use `asyncio.sleep`, an async client, or `asyncio.to_thread`.
- `asyncio.TaskGroup` and `asyncio.timeout` (3.11+) are the modern way to run and bound groups of tasks; a `Semaphore` limits how many run at once.

## Programs

| File | Covers |
| --- | --- |
| [01_threading.py](01_threading.py) | Threads for I/O, a race condition and its fix with `Lock`, `Event` |
| [02_thread_and_process_pools.py](02_thread_and_process_pools.py) | `concurrent.futures`, timing I/O and CPU work on threads vs processes |
| [03_multiprocessing.py](03_multiprocessing.py) | `Pool`, `Process`, queues, shared values |
| [04_asyncio_basics.py](04_asyncio_basics.py) | Coroutines, `gather`, tasks, `as_completed`, `to_thread` |
| [05_asyncio_patterns.py](05_asyncio_patterns.py) | `TaskGroup`, timeouts, semaphores, producer/consumer queues |

See also [projects/async_downloader](../projects/async_downloader/).
