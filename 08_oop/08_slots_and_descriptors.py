"""__slots__ saves memory and blocks new attributes; descriptors power properties."""

import sys


class PointDict:
    def __init__(self, x, y):
        self.x, self.y = x, y


class PointSlots:
    __slots__ = ("x", "y")

    def __init__(self, x, y):
        self.x, self.y = x, y


class Positive:
    """A reusable validating descriptor."""

    def __set_name__(self, owner, name):
        self.private = f"_{name}"

    def __get__(self, obj, objtype=None):
        if obj is None:
            return self
        return getattr(obj, self.private)

    def __set__(self, obj, value):
        if value <= 0:
            raise ValueError(f"{self.private[1:]} must be positive, got {value}")
        setattr(obj, self.private, value)


class Product:
    price = Positive()
    stock = Positive()

    def __init__(self, name, price, stock):
        self.name, self.price, self.stock = name, price, stock


def main() -> None:
    a, b = PointDict(1, 2), PointSlots(1, 2)
    print("with __dict__:", sys.getsizeof(a) + sys.getsizeof(a.__dict__), "bytes")
    print("with __slots__:", sys.getsizeof(b), "bytes")
    try:
        b.z = 3
    except AttributeError as exc:
        print("AttributeError:", exc)

    p = Product("pen", 10, 5)
    print(p.price, p.stock)
    try:
        p.stock = 0
    except ValueError as exc:
        print("ValueError:", exc)


if __name__ == "__main__":
    main()
