"""Decorator factories: a function that takes arguments and returns a decorator."""

import functools
import time


def repeat(times):
    def decorator(func):
        @functools.wraps(func)
        def wrapper(*args, **kwargs):
            return [func(*args, **kwargs) for _ in range(times)]

        return wrapper

    return decorator


def retry(attempts=3, delay=0.01, exceptions=(Exception,)):
    def decorator(func):
        @functools.wraps(func)
        def wrapper(*args, **kwargs):
            for attempt in range(1, attempts + 1):
                try:
                    return func(*args, **kwargs)
                except exceptions as exc:
                    print(f"attempt {attempt} failed: {exc}")
                    if attempt == attempts:
                        raise
                    time.sleep(delay * 2 ** (attempt - 1))

        return wrapper

    return decorator


@repeat(times=3)
def roll():
    return "rolled"


calls = {"count": 0}


@retry(attempts=4, exceptions=(ConnectionError,))
def flaky_request():
    calls["count"] += 1
    if calls["count"] < 3:
        raise ConnectionError("server busy")
    return "200 OK"


def main() -> None:
    print(roll())
    print(flaky_request(), "after", calls["count"], "calls")


if __name__ == "__main__":
    main()
