"""multiprocessing: separate processes, each with its own interpreter and memory."""

import multiprocessing as mp
import os


def square(n: int) -> int:
    return n * n


def producer(queue: mp.Queue, count: int) -> None:
    for i in range(count):
        queue.put(i)
    queue.put(None)  # sentinel tells the consumer to stop


def consumer(queue: mp.Queue, results: mp.Queue) -> None:
    total = 0
    while (item := queue.get()) is not None:
        total += item
    results.put(total)


def add_to_shared(counter, lock, times: int) -> None:
    for _ in range(times):
        with lock:
            counter.value += 1


def main() -> None:
    print("parent pid:", os.getpid(), "| cpus:", os.cpu_count())

    with mp.Pool(processes=4) as pool:
        print(pool.map(square, range(10)))

    queue, results = mp.Queue(), mp.Queue()
    p1 = mp.Process(target=producer, args=(queue, 100))
    p2 = mp.Process(target=consumer, args=(queue, results))
    p1.start()
    p2.start()
    p1.join()
    p2.join()
    print("sum via queue:", results.get())

    counter, lock = mp.Value("i", 0), mp.Lock()
    workers = [mp.Process(target=add_to_shared, args=(counter, lock, 250)) for _ in range(4)]
    for w in workers:
        w.start()
    for w in workers:
        w.join()
    print("shared counter:", counter.value)


if __name__ == "__main__":
    main()
