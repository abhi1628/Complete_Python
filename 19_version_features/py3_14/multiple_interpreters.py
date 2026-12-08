# Requires: Python 3.14+
# PEP 734: concurrent.interpreters runs isolated interpreters in one process.
# Each has its own GIL, so they run CPU-bound code in parallel like processes,
# with lower start-up cost. InterpreterPoolExecutor wraps them in the
# familiar concurrent.futures API.
import time
from concurrent import interpreters
from concurrent.futures import InterpreterPoolExecutor, ThreadPoolExecutor


def cpu_work(n: int) -> int:
    total = 0
    for i in range(n):
        total += i * i % 7
    return total


interp = interpreters.create()
interp.exec("import sys; print('hello from interpreter', id(sys))")
print("main interpreter id:", interpreters.get_main().id, "| new one:", interp.id)
interp.close()

jobs = [1_500_000] * 4
for label, executor in (("threads", ThreadPoolExecutor), ("interpreters", InterpreterPoolExecutor)):
    start = time.perf_counter()
    with executor(max_workers=4) as pool:
        results = list(pool.map(cpu_work, jobs))
    print(f"4 CPU jobs with {label:12}: {time.perf_counter() - start:.2f} s")
