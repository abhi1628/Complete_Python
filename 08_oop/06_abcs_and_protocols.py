"""Abstract base classes enforce an interface; Protocols describe one structurally."""

import math
from abc import ABC, abstractmethod
from typing import Protocol, runtime_checkable


class Shape(ABC):
    @abstractmethod
    def area(self) -> float: ...

    @abstractmethod
    def perimeter(self) -> float: ...

    def describe(self) -> str:  # concrete method shared by subclasses
        return f"{type(self).__name__}: area={self.area():.2f}, perimeter={self.perimeter():.2f}"


class Circle(Shape):
    def __init__(self, r: float):
        self.r = r

    def area(self) -> float:
        return math.pi * self.r**2

    def perimeter(self) -> float:
        return 2 * math.pi * self.r


class Square(Shape):
    def __init__(self, side: float):
        self.side = side

    def area(self) -> float:
        return self.side**2

    def perimeter(self) -> float:
        return 4 * self.side


class Incomplete(Shape):
    def area(self) -> float:
        return 0.0


@runtime_checkable
class Executor(Protocol):
    def execute(self) -> str: ...


class PyCharm:  # no inheritance needed: it has execute(), so it fits
    def execute(self) -> str:
        return "compiling and executing"


class VSCode:
    def execute(self) -> str:
        return "compiling, executing, auto-completing"


def run(editor: Executor) -> str:
    return editor.execute()


def main() -> None:
    for shape in (Circle(1), Square(2)):
        print(shape.describe())

    try:
        Shape()  # type: ignore[abstract]
    except TypeError as exc:
        print("TypeError:", exc)
    try:
        Incomplete()  # type: ignore[abstract]
    except TypeError as exc:
        print("TypeError:", exc)

    for editor in (PyCharm(), VSCode()):
        print(run(editor), isinstance(editor, Executor))


if __name__ == "__main__":
    main()
