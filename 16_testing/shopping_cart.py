"""Code under test for the examples in this folder."""

from __future__ import annotations

import json
from dataclasses import dataclass, field
from pathlib import Path


class CartError(Exception):
    pass


@dataclass
class Cart:
    tax_rate: float = 0.18
    items: dict[str, tuple[float, int]] = field(default_factory=dict)

    def add(self, name: str, price: float, quantity: int = 1) -> None:
        if price < 0 or quantity < 1:
            raise CartError("price must be >= 0 and quantity >= 1")
        _, existing = self.items.get(name, (price, 0))
        self.items[name] = (price, existing + quantity)

    def remove(self, name: str) -> None:
        try:
            del self.items[name]
        except KeyError:
            raise CartError(f"{name!r} is not in the cart") from None

    @property
    def subtotal(self) -> float:
        return round(sum(price * qty for price, qty in self.items.values()), 2)

    def total(self, coupon: str | None = None) -> float:
        """Subtotal with tax, minus an optional coupon.

        >>> cart = Cart(tax_rate=0.1)
        >>> cart.add("pen", 10.0, 2)
        >>> cart.total()
        22.0
        >>> cart.total("SAVE10")
        19.8
        """
        discount = {"SAVE10": 0.10, "HALF": 0.50}.get(coupon or "", 0.0)
        if coupon and not discount:
            raise CartError(f"unknown coupon {coupon!r}")
        return round(self.subtotal * (1 + self.tax_rate) * (1 - discount), 2)

    def save(self, path: Path) -> None:
        path.write_text(json.dumps(self.items), encoding="utf-8")

    @classmethod
    def load(cls, path: Path) -> Cart:
        raw = json.loads(path.read_text(encoding="utf-8"))
        return cls(items={k: tuple(v) for k, v in raw.items()})


def fetch_price(sku: str, client) -> float:
    """Look up a price through an injected HTTP-like client (easy to fake in tests)."""
    response = client.get(f"/prices/{sku}")
    if response.status_code != 200:
        raise CartError(f"price lookup failed for {sku}")
    return float(response.json()["price"])
