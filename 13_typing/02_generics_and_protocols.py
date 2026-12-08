"""Generic functions and classes, Protocols, and bounded type variables.
Uses the TypeVar spelling that works on 3.11; see 19_version_features/py3_12
for the newer `def first[T](...)` syntax."""

from collections.abc import Iterator
from typing import Generic, Protocol, TypeVar

T = TypeVar("T")
K = TypeVar("K")
V = TypeVar("V")


def first(items: list[T]) -> T:
    return items[0]


def invert(mapping: dict[K, V]) -> dict[V, K]:
    return {v: k for k, v in mapping.items()}


class Stack(Generic[T]):
    def __init__(self) -> None:
        self._items: list[T] = []

    def push(self, item: T) -> None:
        self._items.append(item)

    def pop(self) -> T:
        return self._items.pop()

    def __iter__(self) -> Iterator[T]:
        return reversed(self._items)

    def __len__(self) -> int:
        return len(self._items)


class SupportsLessThan(Protocol):
    def __lt__(self, other: "SupportsLessThan", /) -> bool: ...


C = TypeVar("C", bound=SupportsLessThan)


def smallest(items: list[C]) -> C:
    result = items[0]
    for item in items[1:]:
        if item < result:
            result = item
    return result


def main() -> None:
    print(first([3, 2, 1]), first(["a", "b"]))
    print(invert({"a": 1, "b": 2}))

    stack: Stack[int] = Stack()
    for n in (1, 2, 3):
        stack.push(n)
    print(list(stack), stack.pop(), len(stack))

    print(smallest([5, 2, 9]), smallest(["pear", "apple"]))


if __name__ == "__main__":
    main()
