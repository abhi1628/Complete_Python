"""functools: partial, lru_cache, cache, singledispatch, total_ordering."""

from functools import cache, lru_cache, partial, singledispatch, total_ordering


@cache
def fib(n: int) -> int:
    return n if n < 2 else fib(n - 1) + fib(n - 2)


@lru_cache(maxsize=2)
def square(n: int) -> int:
    return n * n


@singledispatch
def describe(value) -> str:
    return f"object: {value!r}"


@describe.register
def _(value: int) -> str:
    return f"int with {value.bit_length()} bits"


@describe.register
def _(value: list) -> str:
    return f"list of {len(value)} items"


@total_ordering
class Version:
    def __init__(self, major: int, minor: int):
        self.major, self.minor = major, minor

    def __eq__(self, other):
        return (self.major, self.minor) == (other.major, other.minor)

    def __lt__(self, other):
        return (self.major, self.minor) < (other.major, other.minor)


def main() -> None:
    print(fib(80), fib.cache_info())

    for n in (2, 3, 2, 4, 2):
        square(n)
    print(square.cache_info())

    to_binary = partial(int, base=2)
    print(to_binary("1011"))

    print(describe(255), "|", describe([1, 2]), "|", describe("hi"))

    print(Version(3, 12) > Version(3, 9), Version(3, 9) >= Version(3, 9))


if __name__ == "__main__":
    main()
