# Requires: Python 3.13+
# PEP 703: an optional free-threaded build (python3.13t / python3.14t) runs
# without the GIL, so CPU-bound threads can use several cores. It was
# experimental in 3.13 and became officially supported in 3.14 (PEP 779).
# The default build still has the GIL.
#
#   python3.13  free_threading.py   -> threads give no speed-up
#   python3.13t free_threading.py   -> threads scale with cores
import os
import sys
import sysconfig
import time
from concurrent.futures import ThreadPoolExecutor


def cpu_work(n: int) -> int:
    total = 0
    for i in range(n):
        total += i * i % 7
    return total


def run(workers: int, jobs: int = 4, size: int = 1_500_000) -> float:
    start = time.perf_counter()
    with ThreadPoolExecutor(max_workers=workers) as pool:
        list(pool.map(cpu_work, [size] * jobs))
    return time.perf_counter() - start


free_threaded_build = bool(sysconfig.get_config_var("Py_GIL_DISABLED"))
print(f"Python {sys.version.split()[0]}, free-threaded build: {free_threaded_build}, GIL enabled: {sys._is_gil_enabled()}")
print(f"CPU cores: {os.cpu_count()}")
one = run(workers=1)
four = run(workers=4)
print(f"4 jobs on 1 thread : {one:.2f} s")
print(f"4 jobs on 4 threads: {four:.2f} s  (speed-up {one / four:.1f}x)")
