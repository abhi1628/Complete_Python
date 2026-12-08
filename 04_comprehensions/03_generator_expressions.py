"""Generator expressions produce values lazily instead of building a list."""

import sys


def main() -> None:
    squares_list = [n * n for n in range(100_000)]
    squares_gen = (n * n for n in range(100_000))
    print("list size:", sys.getsizeof(squares_list), "bytes")
    print("generator size:", sys.getsizeof(squares_gen), "bytes")

    # Pass a generator straight into a function: no extra parentheses needed
    print("sum:", sum(n * n for n in range(10)))
    print("any negative:", any(n < 0 for n in [3, 1, -2]))
    print("longest word:", max((w for w in "a quick brown fox".split()), key=len))

    # A generator can only be consumed once
    gen = (c.upper() for c in "abc")
    print(list(gen), list(gen))


if __name__ == "__main__":
    main()
