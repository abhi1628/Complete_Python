"""String formatting: f-strings, format(), % style and the format mini-language."""

from datetime import date


def main() -> None:
    name, place, pi = "Spiderman", "New York", 3.14159265

    print(f"I am {name} from {place}")
    print("I am {} from {}".format(name, place))
    print("I am {1} from {0}".format(place, name))
    print("I am %s from %s" % (name, place))

    # Format specs: [[fill]align][sign][width][,][.precision][type]
    print(f"{pi:.2f} | {pi:10.3f} | {pi:<10.1f}| {pi:e}")
    print(f"{1234567.891:,.2f} | {0.256:.1%} | {42:08b} | {255:#x} | {255:X}")
    print(f"[{name:>12}] [{name:<12}] [{name:^12}] [{name:*^12}]")
    print(f"{+5:+d} {-5:+d} {5: d}")

    # Self-documenting expressions (3.8+) and conversions
    value = [1, 2]
    print(f"{value=} {name!r} {len(name)=}")

    # Dates support their own format codes
    d = date(2026, 12, 8)
    print(f"{d:%d %B %Y} | {d:%Y-%m-%d} | {d.isoformat()}")

    # Nested format specs
    width, precision = 10, 3
    print(f"[{pi:{width}.{precision}f}]")

    # Building a simple table
    rows = [("Tony", 75_000_000), ("Steve", 65_000), ("Bruce", 120_500)]
    print(f"{'Name':<8}{'Salary':>14}")
    for who, salary in rows:
        print(f"{who:<8}{salary:>14,}")


if __name__ == "__main__":
    main()
