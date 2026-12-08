"""Type hints document intent and let tools like mypy or pyright check code.
They are not enforced at runtime."""

from collections.abc import Callable, Iterable, Sequence
from typing import Any, Final, Literal, Optional

MAX_RETRIES: Final = 3


def greet(name: str, times: int = 1) -> str:
    return " ".join([f"Hello {name}"] * times)


def average(values: Sequence[float]) -> float:
    return sum(values) / len(values)


def find(items: Iterable[str], target: str) -> int | None:  # X | None replaces Optional[X]
    for i, item in enumerate(items):
        if item == target:
            return i
    return None


def legacy_find(items: list[str], target: str) -> Optional[int]:  # older spelling
    return items.index(target) if target in items else None


def apply(func: Callable[[int], int], value: int) -> int:
    return func(value)


def set_mode(mode: Literal["r", "w", "a"]) -> str:
    return f"mode={mode}"


def inventory() -> dict[str, list[tuple[str, int]]]:
    return {"fruit": [("apple", 3), ("pear", 5)]}


def anything(value: Any) -> Any:  # Any switches checking off; use sparingly
    return value


def main() -> None:
    print(greet("Tony", 2), average([1, 2, 3.5]), find("abc", "c"), legacy_find(["x"], "y"))
    print(apply(lambda n: n * 2, 21), set_mode("w"), inventory(), MAX_RETRIES)
    print(greet.__annotations__)
    # Hints are not checked at runtime: this runs, but a type checker reports it
    print(greet(123))  # type: ignore[arg-type]


if __name__ == "__main__":
    main()
