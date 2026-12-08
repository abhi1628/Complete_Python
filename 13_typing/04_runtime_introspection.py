"""Reading type hints at runtime, as libraries like dataclasses and pydantic do."""

from dataclasses import dataclass, fields
from typing import get_args, get_origin, get_type_hints


@dataclass
class User:
    name: str
    tags: list[str]
    manager: "User | None" = None


def coerce(cls, raw: dict):
    """Convert string values from a form into the annotated types."""
    hints = get_type_hints(cls)
    kwargs = {}
    for name, value in raw.items():
        target = hints[name]
        kwargs[name] = target(value) if target in (int, float, bool) else value
    return cls(**kwargs)


@dataclass
class Product:
    name: str
    price: float
    stock: int


def main() -> None:
    hints = get_type_hints(User)
    print(hints)
    print(get_origin(hints["tags"]), get_args(hints["tags"]), get_args(hints["manager"]))
    print([f.name for f in fields(User)])
    print(coerce(Product, {"name": "pen", "price": "9.5", "stock": "12"}))


if __name__ == "__main__":
    main()
