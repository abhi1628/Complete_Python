"""Structured concurrency (TaskGroup), timeouts, semaphores and queues (3.11+)."""

import asyncio
import random


async def work(i: int, sem: asyncio.Semaphore, active: list[int]) -> int:
    async with sem:  # at most N coroutines inside this block
        active.append(i)
        peak = len(active)
        await asyncio.sleep(0.05)
        active.remove(i)
        return peak


async def producer(queue: asyncio.Queue, n: int) -> None:
    for i in range(n):
        await queue.put(i)
    for _ in range(2):
        await queue.put(None)


async def consumer(name: str, queue: asyncio.Queue, out: list[str]) -> None:
    while (item := await queue.get()) is not None:
        await asyncio.sleep(random.uniform(0, 0.01))
        out.append(f"{name}:{item}")


async def main() -> None:
    async with asyncio.TaskGroup() as tg:
        tasks = [tg.create_task(asyncio.sleep(0.01, result=i * i)) for i in range(5)]
    print("TaskGroup results:", [t.result() for t in tasks])

    try:
        async with asyncio.timeout(0.1):
            await asyncio.sleep(1)
    except TimeoutError:
        print("timed out after 0.1 s")

    sem, active = asyncio.Semaphore(3), []
    peaks = await asyncio.gather(*(work(i, sem, active) for i in range(10)))
    print("max tasks running at once:", max(peaks))

    queue: asyncio.Queue = asyncio.Queue(maxsize=5)
    out: list[str] = []
    async with asyncio.TaskGroup() as tg:
        tg.create_task(producer(queue, 10))
        tg.create_task(consumer("c1", queue, out))
        tg.create_task(consumer("c2", queue, out))
    print("processed", len(out), "items")


if __name__ == "__main__":
    asyncio.run(main())
