"""ExceptionGroup and except* (3.11+) handle several errors raised together."""

import asyncio


def validate(user: dict) -> None:
    errors = []
    if not user.get("name"):
        errors.append(ValueError("name is required"))
    if not isinstance(user.get("age"), int):
        errors.append(TypeError("age must be an int"))
    if "@" not in user.get("email", ""):
        errors.append(ValueError("email is invalid"))
    if errors:
        raise ExceptionGroup("invalid user", errors)


async def fail(delay: float, exc: Exception):
    await asyncio.sleep(delay)
    raise exc


async def run_tasks() -> None:
    async with asyncio.TaskGroup() as tg:
        tg.create_task(fail(0.01, ConnectionError("db down")))
        tg.create_task(fail(0.02, TimeoutError("cache timeout")))


def main() -> None:
    try:
        validate({"name": "", "age": "x", "email": "nope"})
    except* ValueError as group:
        print("value errors:", [str(e) for e in group.exceptions])
    except* TypeError as group:
        print("type errors:", [str(e) for e in group.exceptions])

    # TaskGroup cancels the remaining tasks when one fails, so usually only
    # the first failure appears in the group.
    try:
        asyncio.run(run_tasks())
    except* (ConnectionError, TimeoutError) as group:
        print("task failures:", [repr(e) for e in group.exceptions])


if __name__ == "__main__":
    main()
