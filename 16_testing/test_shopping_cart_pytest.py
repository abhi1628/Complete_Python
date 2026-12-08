"""pytest style: plain functions and assert, fixtures, parametrize, tmp_path, mocks."""

from unittest.mock import Mock

import pytest
from shopping_cart import Cart, CartError, fetch_price


@pytest.fixture
def cart() -> Cart:
    c = Cart(tax_rate=0.0)
    c.add("book", 12.5, 2)
    c.add("pen", 1.0, 3)
    return c


def test_subtotal(cart):
    assert cart.subtotal == 28.0


def test_adding_same_item_increases_quantity(cart):
    cart.add("pen", 1.0, 2)
    assert cart.items["pen"] == (1.0, 5)


@pytest.mark.parametrize(
    ("coupon", "expected"),
    [(None, 28.0), ("SAVE10", 25.2), ("HALF", 14.0)],
)
def test_total_with_coupons(cart, coupon, expected):
    assert cart.total(coupon) == pytest.approx(expected)


def test_unknown_coupon(cart):
    with pytest.raises(CartError, match="unknown coupon"):
        cart.total("FREE")


@pytest.mark.parametrize(("price", "qty"), [(-1, 1), (5, 0)])
def test_invalid_items_rejected(price, qty):
    with pytest.raises(CartError):
        Cart().add("x", price, qty)


def test_remove_missing_item(cart):
    with pytest.raises(CartError, match="not in the cart"):
        cart.remove("laptop")


def test_save_and_load_round_trip(cart, tmp_path):
    path = tmp_path / "cart.json"
    cart.save(path)
    assert Cart.load(path).items == cart.items


def test_fetch_price_uses_client():
    client = Mock()
    client.get.return_value.status_code = 200
    client.get.return_value.json.return_value = {"price": "9.99"}
    assert fetch_price("SKU1", client) == 9.99
    client.get.assert_called_once_with("/prices/SKU1")


def test_fetch_price_error():
    client = Mock()
    client.get.return_value.status_code = 404
    with pytest.raises(CartError):
        fetch_price("SKU1", client)


def test_monkeypatch_environment(monkeypatch):
    monkeypatch.setenv("CART_CURRENCY", "INR")
    import os

    assert os.environ["CART_CURRENCY"] == "INR"
