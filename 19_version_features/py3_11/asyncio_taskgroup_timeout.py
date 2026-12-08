# Requires: Python 3.11+
# asyncio.TaskGroup (structured concurrency) and asyncio.timeout().
import asyncio


async def fetch(name: str, delay: float) -> str:
    await asyncio.sleep(delay)
    return name


async def main() -> None:
    async with asyncio.TaskGroup() as tg:  # waits for all tasks; cancels the rest if one fails
        a = tg.create_task(fetch("a", 0.05))
        b = tg.create_task(fetch("b", 0.02))
    print(a.result(), b.result())

    try:
        async with asyncio.timeout(0.05):
            await fetch("slow", 1)
    except TimeoutError:
        print("timed out")


asyncio.run(main())
