"""TypedDict for dict-shaped data, NamedTuple, overload, Self and TypeGuard."""

from typing import NamedTuple, NotRequired, Self, TypedDict, TypeGuard, overload


class Movie(TypedDict):
    title: str
    year: int
    rating: NotRequired[float]  # 3.11+


class Coordinate(NamedTuple):
    lat: float
    lon: float


class QueryBuilder:
    def __init__(self) -> None:
        self.parts: list[str] = []

    def where(self, clause: str) -> Self:  # 3.11+: correct return type in subclasses too
        self.parts.append(clause)
        return self

    def build(self) -> str:
        return " AND ".join(self.parts)


@overload
def double(value: int) -> int: ...
@overload
def double(value: str) -> str: ...
def double(value: int | str) -> int | str:
    return value * 2


def is_str_list(values: list[object]) -> TypeGuard[list[str]]:
    return all(isinstance(v, str) for v in values)


def main() -> None:
    movie: Movie = {"title": "Iron Man", "year": 2008}
    print(movie, Movie.__required_keys__, Movie.__optional_keys__)
    print(Coordinate(28.6, 77.2))
    print(QueryBuilder().where("age > 18").where("active = 1").build())
    print(double(21), double("ab"))
    data: list[object] = ["a", "b"]
    if is_str_list(data):
        print(", ".join(data))  # the checker now knows data is list[str]


if __name__ == "__main__":
    main()
