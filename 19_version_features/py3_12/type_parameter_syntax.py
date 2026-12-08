# Requires: Python 3.12+
# PEP 695: type parameters in brackets and the `type` statement.
# Before 3.12 you needed T = TypeVar("T") and Generic[T].
from collections.abc import Callable, Iterable


def first[T](items: list[T]) -> T:
    return items[0]


def largest[T: (int, float)](a: T, b: T) -> T:  # constrained
    return a if a > b else b


class Stack[T]:
    def __init__(self) -> None:
        self.items: list[T] = []

    def push(self, item: T) -> None:
        self.items.append(item)

    def pop(self) -> T:
        return self.items.pop()


class Sized[K: str, V]:  # K is bounded to str
    def __init__(self, data: dict[K, V]) -> None:
        self.data = data


type Pair[T] = tuple[T, T]  # generic type alias, evaluated lazily
type Handler = Callable[[str], None]
type Tree = dict[str, Tree] | None  # recursive alias works without quotes


def apply_all[T, R](func: Callable[[T], R], values: Iterable[T]) -> list[R]:
    return [func(v) for v in values]


s = Stack[int]()
s.push(1)
s.push(2)
print(first(["a", "b"]), largest(3, 7.5), s.pop())
print(Pair, Pair.__value__, Pair[int])
print(first.__type_params__, Stack.__type_params__)
print(apply_all(len, ["one", "three"]))
