"""A decorator takes a function and returns a replacement function."""

import functools


def check_divisor(func):
    @functools.wraps(func)  # keep the original name and docstring
    def wrapper(a, b):
        if b == 0:
            print("The divisor is zero.")
            return None
        return func(a, b)  # return the result, otherwise it is lost

    return wrapper


@check_divisor
def divide(a, b):
    """Divide a by b."""
    return a / b


def trace(func):
    @functools.wraps(func)
    def wrapper(*args, **kwargs):
        result = func(*args, **kwargs)
        arguments = ", ".join([*map(repr, args), *(f"{k}={v!r}" for k, v in kwargs.items())])
        print(f"{func.__name__}({arguments}) -> {result!r}")
        return result

    return wrapper


@trace
def greet(name, punctuation="!"):
    return f"Hello {name}{punctuation}"


def main() -> None:
    print(divide(5, 2), divide(5, 0))
    print(divide.__name__, "|", divide.__doc__)
    greet("Tony")
    greet("Steve", punctuation=".")

    # The @ syntax is shorthand for reassignment
    def shout(text):
        return text.upper()

    shout = trace(shout)
    shout("avengers")


if __name__ == "__main__":
    main()
