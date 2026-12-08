"""dataclasses generate __init__, __repr__, __eq__ and more from type hints."""

from dataclasses import asdict, dataclass, field, replace


@dataclass
class Item:
    name: str
    price: float
    quantity: int = 1

    @property
    def total(self) -> float:
        return self.price * self.quantity


@dataclass
class Cart:
    owner: str
    items: list[Item] = field(default_factory=list)  # never use a bare [] default

    def add(self, item: Item) -> None:
        self.items.append(item)

    @property
    def total(self) -> float:
        return sum(i.total for i in self.items)


@dataclass(frozen=True, order=True, slots=True)
class Version:
    major: int
    minor: int
    patch: int = 0

    @classmethod
    def parse(cls, text: str) -> "Version":
        return cls(*map(int, text.split(".")))


@dataclass(kw_only=True)
class Config:
    host: str = "localhost"
    port: int = 8080
    debug: bool = False

    def __post_init__(self) -> None:
        if not 0 < self.port < 65536:
            raise ValueError(f"invalid port {self.port}")


def main() -> None:
    cart = Cart("Tony")
    cart.add(Item("keyboard", 49.99))
    cart.add(Item("cable", 5.0, quantity=3))
    print(cart)
    print(f"total: {cart.total:.2f}")
    print(asdict(cart)["items"][0])
    print(Item("a", 1) == Item("a", 1))

    versions = sorted(Version.parse(v) for v in ["3.12.1", "3.9.0", "3.12.0", "3.11.4"])
    print(versions[0], versions[-1])
    v = Version(3, 13)
    try:
        v.major = 4  # type: ignore[misc]
    except AttributeError as exc:  # FrozenInstanceError subclasses AttributeError
        print(type(exc).__name__, exc)
    print(replace(v, minor=14))

    print(Config(port=9000))
    try:
        Config(port=0)
    except ValueError as exc:
        print("ValueError:", exc)


if __name__ == "__main__":
    main()
