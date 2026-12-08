"""Functions are objects: pass them around, return them, store them."""

from functools import reduce
from operator import add, itemgetter, mul


def apply_all(funcs, value):
    return [f(value) for f in funcs]


def main() -> None:
    nums = [1, 2, 3, 4, 5]

    print(list(map(lambda n: n**2, nums)), [n**2 for n in nums])
    print(list(filter(lambda n: n > 2, nums)), [n for n in nums if n > 2])
    print(reduce(mul, nums), reduce(add, nums, 100))

    print(apply_all([abs, str, float], -3))

    operations = {"+": add, "*": mul}
    print(operations["*"](6, 7))

    people = [("Tony", 48), ("Peter", 17), ("Steve", 105)]
    print(sorted(people, key=itemgetter(1)))
    print(max(people, key=lambda p: len(p[0])))

    # A lambda is a single expression. Prefer def when it needs a name.
    larger = lambda m, n: m if m > n else n  # noqa: E731
    print(larger(5, 6))


if __name__ == "__main__":
    main()
