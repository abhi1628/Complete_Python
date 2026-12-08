"""Tuples: immutable sequences, often used as records."""

from collections import namedtuple
from typing import NamedTuple


class Point(NamedTuple):
    x: float
    y: float

    def distance_to_origin(self) -> float:
        return (self.x**2 + self.y**2) ** 0.5


def min_max(values: list[int]) -> tuple[int, int]:
    return min(values), max(values)  # returning several values returns a tuple


def main() -> None:
    t = (1, 2, 3)
    single = (1,)  # the comma makes the tuple, not the parentheses
    empty = ()
    print(t, single, empty, type(single).__name__)

    lo, hi = min_max([4, 9, 1])
    print("min:", lo, "max:", hi)

    # Tuples are hashable if their items are, so they can be dict keys
    distances = {("Delhi", "Mumbai"): 1400, ("Delhi", "Agra"): 230}
    print(distances[("Delhi", "Agra")])

    # A tuple can hold a mutable object; the tuple itself still cannot change
    holder = ([1, 2], "x")
    holder[0].append(3)
    print(holder)

    Employee = namedtuple("Employee", ["name", "role", "salary"])
    emp = Employee("Tony", "engineer", 100)
    print(emp, emp.name, emp._asdict())
    print(emp._replace(salary=120))

    p = Point(3, 4)
    print(p, p.distance_to_origin(), p._fields)


if __name__ == "__main__":
    main()
