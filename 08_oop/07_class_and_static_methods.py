"""Instance methods get self, class methods get cls, static methods get neither."""

import math
from datetime import date


class Pizza:
    count = 0

    def __init__(self, radius: float, toppings: list[str]):
        self.radius = radius
        self.toppings = toppings
        Pizza.count += 1

    def __repr__(self) -> str:
        return f"Pizza({self.radius}, {self.toppings})"

    def area(self) -> float:  # instance method
        return self.circle_area(self.radius)

    @classmethod
    def margherita(cls, radius: float = 12) -> "Pizza":  # alternative constructor
        return cls(radius, ["mozzarella", "tomato"])

    @classmethod
    def from_string(cls, text: str) -> "Pizza":
        radius, toppings = text.split(":")
        return cls(float(radius), toppings.split(","))

    @staticmethod
    def circle_area(r: float) -> float:  # utility that does not need the class
        return math.pi * r**2


class Person:
    def __init__(self, name: str, birth_year: int):
        self.name, self.birth_year = name, birth_year

    @classmethod
    def from_age(cls, name: str, age: int) -> "Person":
        return cls(name, date.today().year - age)


class Student(Person):
    pass


def main() -> None:
    print(Pizza.margherita(), Pizza.from_string("10:ham,olives"))
    print(f"{Pizza(4, ['bbq']).area():.2f}", Pizza.circle_area(1), "pizzas made:", Pizza.count)

    # classmethods respect subclasses
    s = Student.from_age("Peter", 17)
    print(type(s).__name__, s.name)


if __name__ == "__main__":
    main()
