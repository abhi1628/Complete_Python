"""concurrent.futures gives one API for thread pools and process pools.

Threads suit I/O-bound work. CPU-bound pure Python code needs processes,
because the GIL lets only one thread run Python bytecode at a time
(free-threaded builds from 3.13 remove that limit; see 19_version_features).
"""

import math
import time
from concurrent.futures import ProcessPoolExecutor, ThreadPoolExecutor, as_completed


def io_task(n: int) -> int:
    time.sleep(0.1)
    return n * n


def cpu_task(n: int) -> int:
    return sum(math.isqrt(i) for i in range(n))


def timed(label: str, func) -> None:
    start = time.perf_counter()
    result = func()
    print(f"{label:28} {time.perf_counter() - start:.2f} s  result={result}")


def main() -> None:
    with ThreadPoolExecutor(max_workers=8) as pool:
        futures = {pool.submit(io_task, n): n for n in range(8)}
        for future in as_completed(futures):
            print(f"task {futures[future]} -> {future.result()}", end="; ")
    print()

    timed("8 I/O tasks, sequential", lambda: [io_task(n) for n in range(8)][-1])
    with ThreadPoolExecutor(max_workers=8) as pool:
        timed("8 I/O tasks, 8 threads", lambda: list(pool.map(io_task, range(8)))[-1])

    jobs = [1_500_000] * 4
    timed("4 CPU tasks, sequential", lambda: sum(map(cpu_task, jobs)))
    with ThreadPoolExecutor(max_workers=4) as pool:
        timed("4 CPU tasks, 4 threads", lambda: sum(pool.map(cpu_task, jobs)))
    with ProcessPoolExecutor(max_workers=4) as pool:
        timed("4 CPU tasks, 4 processes", lambda: sum(pool.map(cpu_task, jobs)))


if __name__ == "__main__":  # required for process pools on Windows and macOS
    main()
