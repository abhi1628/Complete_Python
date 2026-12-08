# Requires: Python 3.13+
# copy.replace(), PEP 667 locals() semantics, docstring whitespace stripping,
# and the removal of the "dead batteries" modules (PEP 594).
import copy
import importlib.util
from dataclasses import dataclass
from datetime import date
from typing import NamedTuple


@dataclass(frozen=True)
class Settings:
    theme: str = "light"
    font_size: int = 12


class Point(NamedTuple):
    x: int
    y: int


# One function for dataclasses, namedtuples, dates and any class with __replace__
print(copy.replace(Settings(), theme="dark"))
print(copy.replace(Point(1, 2), y=5))
print(copy.replace(date(2026, 12, 8), day=25))


def f():
    x = 1
    snapshot = locals()  # PEP 667: in a function this is an independent snapshot
    snapshot["x"] = 99
    return x


print("x after editing locals():", f())


def documented():
    """First line.

    Indented details.
    """


print(repr(documented.__doc__))  # common leading indentation is stripped at compile time

for name in ("cgi", "telnetlib", "crypt", "imghdr", "pipes"):
    print(f"{name:10} available: {importlib.util.find_spec(name) is not None}")
