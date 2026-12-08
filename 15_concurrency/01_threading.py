"""Threads share memory. Use them for I/O-bound work; protect shared state with locks."""

import threading
import time


def download(name: str, seconds: float, results: dict) -> None:
    time.sleep(seconds)  # stands in for network I/O, which releases the GIL
    results[name] = f"{name} done"


class Counter:
    def __init__(self) -> None:
        self.value = 0
        self._lock = threading.Lock()

    def increment_unsafe(self) -> None:
        current = self.value
        time.sleep(0)  # give other threads a chance to interleave
        self.value = current + 1

    def increment_safe(self) -> None:
        with self._lock:
            current = self.value
            time.sleep(0)
            self.value = current + 1


def run_counter(method_name: str, threads: int = 8, per_thread: int = 200) -> int:
    counter = Counter()
    method = getattr(counter, method_name)

    def work():
        for _ in range(per_thread):
            method()

    workers = [threading.Thread(target=work) for _ in range(threads)]
    for w in workers:
        w.start()
    for w in workers:
        w.join()
    return counter.value


def main() -> None:
    results: dict[str, str] = {}
    start = time.perf_counter()
    threads = [threading.Thread(target=download, args=(f"file{i}", 0.2, results)) for i in range(5)]
    for t in threads:
        t.start()
    for t in threads:
        t.join()
    print(sorted(results.values()))
    print(f"5 x 0.2 s downloads took {time.perf_counter() - start:.2f} s with threads")

    print("expected 1600 | unsafe:", run_counter("increment_unsafe"), "| with lock:", run_counter("increment_safe"))

    # Event: one thread signals another
    ready = threading.Event()
    threading.Timer(0.05, ready.set).start()
    print("event set:", ready.wait(timeout=1))


if __name__ == "__main__":
    main()
