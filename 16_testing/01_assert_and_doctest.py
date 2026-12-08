"""The simplest checks: assert statements and doctests embedded in docstrings."""

import doctest

import shopping_cart


def celsius_to_fahrenheit(c: float) -> float:
    """
    >>> celsius_to_fahrenheit(0)
    32.0
    >>> celsius_to_fahrenheit(100)
    212.0
    """
    return c * 9 / 5 + 32


def main() -> None:
    assert celsius_to_fahrenheit(-40) == -40, "the scales cross at -40"
    # assert is removed when Python runs with -O, so never use it to validate user input

    results = doctest.testmod()
    print(f"this module: {results.attempted} doctests, {results.failed} failed")
    results = doctest.testmod(shopping_cart)
    print(f"shopping_cart: {results.attempted} doctests, {results.failed} failed")


if __name__ == "__main__":
    main()
