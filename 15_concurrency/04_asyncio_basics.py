"""asyncio runs many I/O-bound tasks on one thread by switching at each await."""

import asyncio
import time


async def fetch(name: str, delay: float) -> str:
    await asyncio.sleep(delay)  # a non-blocking wait; other tasks run meanwhile
    return f"{name} ({delay}s)"


async def sequential() -> list[str]:
    return [await fetch("a", 0.2), await fetch("b", 0.2), await fetch("c", 0.2)]


async def concurrent() -> list[str]:
    return await asyncio.gather(fetch("a", 0.2), fetch("b", 0.2), fetch("c", 0.2))


async def main() -> None:
    for label, coro in (("sequential", sequential), ("gather", concurrent)):
        start = time.perf_counter()
        result = await coro()
        print(f"{label:10} {time.perf_counter() - start:.2f} s {result}")

    # Tasks start running as soon as they are created
    task = asyncio.create_task(fetch("background", 0.1))
    print("task done yet?", task.done())
    print("awaited:", await task)

    # Results in completion order
    for next_done in asyncio.as_completed([fetch("slow", 0.15), fetch("fast", 0.05)]):
        print("completed:", await next_done)

    # Blocking code must go to a thread so it does not freeze the event loop
    result = await asyncio.to_thread(time.sleep, 0.05)
    print("to_thread returned", result)


if __name__ == "__main__":
    asyncio.run(main())
