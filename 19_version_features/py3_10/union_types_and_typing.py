# Requires: Python 3.10+
# PEP 604: X | Y union syntax. PEP 612: ParamSpec. PEP 613: TypeAlias. PEP 647: TypeGuard.
from collections.abc import Callable
from functools import wraps
from typing import ParamSpec, TypeAlias, TypeVar

Number: TypeAlias = int | float
P = ParamSpec("P")
R = TypeVar("R")


def parse(value: str) -> Number | None:
    for kind in (int, float):
        try:
            return kind(value)
        except ValueError:
            pass
    return None


def logged(func: Callable[P, R]) -> Callable[P, R]:  # keeps the wrapped signature for type checkers
    @wraps(func)
    def wrapper(*args: P.args, **kwargs: P.kwargs) -> R:
        print(f"calling {func.__name__}{args}")
        return func(*args, **kwargs)

    return wrapper


@logged
def area(w: Number, h: Number) -> Number:
    return w * h


print(parse("3"), parse("2.5"), parse("x"))
print(isinstance(3.0, int | float), int | None)  # unions work with isinstance too
print(area(2, 3.5))
