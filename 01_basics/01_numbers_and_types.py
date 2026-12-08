"""Core numeric types: int, float, complex, bool, Decimal and Fraction."""

from decimal import Decimal
from fractions import Fraction


def main() -> None:
    # int has arbitrary precision
    big = 2**100
    print("2**100 =", big, "| bits:", big.bit_length())

    # Literals: underscores, binary, octal, hex
    print(1_000_000, 0b1010, 0o17, 0xFF)

    # Division
    print("7 / 2 =", 7 / 2, "| 7 // 2 =", 7 // 2, "| 7 % 2 =", 7 % 2)
    print("-7 // 2 =", -7 // 2, "(floor division rounds towards -inf)")
    print("divmod(17, 5) =", divmod(17, 5))

    # float is IEEE 754 double precision
    print("0.1 + 0.2 =", 0.1 + 0.2, "| == 0.3?", 0.1 + 0.2 == 0.3)
    print("round(2.5) =", round(2.5), "| round(3.5) =", round(3.5), "(banker's rounding)")
    print("Decimal('0.1') + Decimal('0.2') =", Decimal("0.1") + Decimal("0.2"))
    print("Fraction(1, 3) + Fraction(1, 6) =", Fraction(1, 3) + Fraction(1, 6))

    # complex
    z = 3 + 4j
    print("z =", z, "| abs(z) =", abs(z), "| z.conjugate() =", z.conjugate())

    # bool is a subclass of int
    print("True + True =", True + True, "| isinstance(True, int):", isinstance(True, int))

    # Truthiness: these are all falsy
    falsy = [0, 0.0, 0j, "", [], (), {}, set(), None, False]
    print("all falsy:", not any(falsy))

    # Conversions
    print(int("42"), int("ff", 16), float("1e3"), str(3.14), int(3.99))

    # Identity vs equality. Small ints (-5..256) are cached by CPython;
    # never rely on `is` for numbers, use ==.
    a, b = 256, int("256")
    c, d = 1000, int("1000")
    print("256 is 256:", a is b, "| 1000 is 1000:", c is d, "| 1000 == 1000:", c == d)


if __name__ == "__main__":
    main()
