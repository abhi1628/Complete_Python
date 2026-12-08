"""Inheritance, super(), method overriding and the method resolution order."""


class Employee:
    raise_rate = 1.05

    def __init__(self, first: str, last: str, salary: int):
        self.first, self.last, self.salary = first, last, salary

    @property
    def full_name(self) -> str:
        return f"{self.first} {self.last}"

    def apply_raise(self) -> None:
        self.salary = int(self.salary * self.raise_rate)


class Developer(Employee):
    raise_rate = 1.10  # overrides the class attribute

    def __init__(self, first, last, salary, language):
        super().__init__(first, last, salary)
        self.language = language


class Manager(Employee):
    def __init__(self, first, last, salary, reports=None):
        super().__init__(first, last, salary)
        self.reports = list(reports or [])

    def add(self, emp: Employee) -> None:
        if emp not in self.reports:
            self.reports.append(emp)


# Diamond inheritance: MRO uses C3 linearisation
class Base:
    def hello(self):
        return ["Base"]


class Left(Base):
    def hello(self):
        return ["Left", *super().hello()]


class Right(Base):
    def hello(self):
        return ["Right", *super().hello()]


class Child(Left, Right):
    def hello(self):
        return ["Child", *super().hello()]


def main() -> None:
    dev = Developer("Tony", "Stark", 1000, "Python")
    dev.apply_raise()
    print(dev.full_name, dev.salary, dev.language)

    mgr = Manager("Nick", "Fury", 5000, [dev])
    mgr.add(Developer("Peter", "Parker", 500, "JavaScript"))
    print([e.full_name for e in mgr.reports])

    print(isinstance(dev, Employee), issubclass(Manager, Employee), issubclass(Developer, Manager))

    # super() follows the MRO, not just the direct parent
    print(Child().hello())
    print([cls.__name__ for cls in Child.__mro__])


if __name__ == "__main__":
    main()
