"""Decorators you will actually use: timing, memoisation, validation, access control."""

import functools
import time


def timed(func):
    @functools.wraps(func)
    def wrapper(*args, **kwargs):
        start = time.perf_counter()
        try:
            return func(*args, **kwargs)
        finally:
            elapsed = (time.perf_counter() - start) * 1000
            print(f"{func.__name__} took {elapsed:.2f} ms")

    return wrapper


def memoize(func):
    cache = {}

    @functools.wraps(func)
    def wrapper(*args):
        if args not in cache:
            cache[args] = func(*args)
        return cache[args]

    wrapper.cache = cache
    return wrapper


def validate_types(func):
    """Check positional arguments against the function's annotations."""
    hints = func.__annotations__

    @functools.wraps(func)
    def wrapper(*args):
        for name, value in zip(func.__code__.co_varnames, args):
            expected = hints.get(name)
            if expected is not None and not isinstance(value, expected):
                raise TypeError(f"{name} must be {expected.__name__}, got {type(value).__name__}")
        return func(*args)

    return wrapper


def requires_role(role):
    def decorator(func):
        @functools.wraps(func)
        def wrapper(user, *args, **kwargs):
            if role not in user.get("roles", ()):
                raise PermissionError(f"{user['name']} needs role {role!r}")
            return func(user, *args, **kwargs)

        return wrapper

    return decorator


@memoize
def slow_fib(n):
    return n if n < 2 else slow_fib(n - 1) + slow_fib(n - 2)


@timed
def compute():
    return slow_fib(200)


@validate_types
def area(width: int, height: int) -> int:
    return width * height


@requires_role("admin")
def delete_user(user, username):
    return f"{user['name']} deleted {username}"


def main() -> None:
    print(compute(), "| cached entries:", len(slow_fib.cache))
    print(area(3, 4))
    try:
        area(3, "4")
    except TypeError as exc:
        print("TypeError:", exc)
    print(delete_user({"name": "Fury", "roles": ["admin"]}, "loki"))
    try:
        delete_user({"name": "Peter", "roles": []}, "loki")
    except PermissionError as exc:
        print("PermissionError:", exc)


if __name__ == "__main__":
    main()
