"""Stacking decorators, decorating classes, and classes used as decorators."""

import functools

REGISTRY: dict[str, type] = {}


def bold(func):
    @functools.wraps(func)
    def wrapper():
        return f"<b>{func()}</b>"

    return wrapper


def italic(func):
    @functools.wraps(func)
    def wrapper():
        return f"<i>{func()}</i>"

    return wrapper


@bold
@italic  # applied first: bold(italic(text))
def text():
    return "hello"


def register(cls):
    """Class decorator: record the class and return it unchanged."""
    REGISTRY[cls.__name__.lower()] = cls
    return cls


@register
class CsvExporter:
    pass


@register
class JsonExporter:
    pass


class CountCalls:
    """A class with __call__ can be used as a decorator that keeps state."""

    def __init__(self, func):
        functools.update_wrapper(self, func)
        self.func = func
        self.calls = 0

    def __call__(self, *args, **kwargs):
        self.calls += 1
        return self.func(*args, **kwargs)


@CountCalls
def ping():
    return "pong"


def main() -> None:
    print(text())
    print(sorted(REGISTRY))
    ping()
    ping()
    print("ping called", ping.calls, "times")


if __name__ == "__main__":
    main()
