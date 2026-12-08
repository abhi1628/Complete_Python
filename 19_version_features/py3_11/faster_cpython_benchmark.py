# Requires: Python 3.9+ (run it under several versions to compare)
# 3.11 was the first "Faster CPython" release: the interpreter specialises
# bytecode while it runs (PEP 659), and is 10-60% faster than 3.10 on many
# workloads (25% on average for the pyperformance suite).
#
#   python3.10 faster_cpython_benchmark.py
#   python3.11 faster_cpython_benchmark.py
import platform
import time
import timeit


def fib(n):
    return n if n < 2 else fib(n - 1) + fib(n - 2)


def loops():
    total = 0
    for i in range(200_000):
        if i % 3 == 0:
            total += i * 2
    return total


class Point:
    def __init__(self, x, y):
        self.x, self.y = x, y

    def norm2(self):
        return self.x * self.x + self.y * self.y


def objects():
    return sum(Point(i, i).norm2() for i in range(50_000))


print(f"Python {platform.python_version()}")
start = time.perf_counter()
for name, func in (("recursion", lambda: fib(22)), ("loops", loops), ("objects", objects)):
    best = min(timeit.repeat(func, number=3, repeat=3)) / 3
    print(f"  {name:10} {best * 1000:7.1f} ms")
print(f"  total     {(time.perf_counter() - start):7.2f} s")
