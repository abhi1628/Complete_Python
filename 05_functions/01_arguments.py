"""Parameters and arguments: positional, keyword, defaults, *args, **kwargs."""


def power(base, exponent=2):
    return base**exponent


def describe(name, /, greeting="Hello", *, punctuation="!"):
    """name is positional-only, punctuation is keyword-only."""
    return f"{greeting}, {name}{punctuation}"


def total(*numbers, **options):
    result = sum(numbers)
    if options.get("absolute"):
        result = abs(result)
    return result


def add_member(member, team=None):
    # A mutable default ([]) is created once and shared between calls.
    # Use None and build a new list inside the function instead.
    if team is None:
        team = []
    team.append(member)
    return team


def change(items, number):
    items.append(99)  # mutates the caller's list
    number += 1  # rebinds a local name only
    return number


def main() -> None:
    print(power(3), power(3, 3), power(exponent=3, base=2))
    print(describe("Tony"), describe("Tony", "Hi", punctuation="."))
    try:
        describe(name="Tony")  # type: ignore[call-arg]
    except TypeError as exc:
        print("TypeError:", exc)

    print(total(1, 2, -10), total(1, 2, -10, absolute=True))

    values = [1, 2, 3]
    print(total(*values))  # unpack a list into positional arguments
    opts = {"absolute": True}
    print(total(-5, **opts))  # unpack a dict into keyword arguments

    print(add_member("Bruce"), add_member("Thor"))

    nums, n = [1], 10
    change(nums, n)
    print("after call:", nums, n)


if __name__ == "__main__":
    main()
