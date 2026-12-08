"""The same kind of tests in unittest style. pytest runs these too."""

import unittest

from shopping_cart import Cart, CartError


class CartTests(unittest.TestCase):
    def setUp(self) -> None:
        self.cart = Cart(tax_rate=0.1)
        self.cart.add("book", 10.0)

    def test_total_includes_tax(self) -> None:
        self.assertAlmostEqual(self.cart.total(), 11.0)

    def test_remove(self) -> None:
        self.cart.remove("book")
        self.assertEqual(self.cart.items, {})

    def test_remove_missing_raises(self) -> None:
        with self.assertRaises(CartError):
            self.cart.remove("pen")


if __name__ == "__main__":
    unittest.main()
