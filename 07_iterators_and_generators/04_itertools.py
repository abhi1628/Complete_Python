"""itertools: building blocks for efficient looping."""

import itertools as it


def main() -> None:
    print(list(it.islice(it.count(10, 5), 4)))
    print(list(it.islice(it.cycle("AB"), 5)))
    print(list(it.repeat("x", 3)))

    print(list(it.chain([1, 2], (3,), "ab")))
    print(list(it.accumulate([1, 2, 3, 4])), list(it.accumulate([3, 1, 4], max)))
    print(list(it.pairwise("abcd")))
    print(list(it.batched(range(7), 3)) if hasattr(it, "batched") else "batched needs 3.12+")

    print(list(it.takewhile(lambda n: n < 3, [1, 2, 3, 1])))
    print(list(it.dropwhile(lambda n: n < 3, [1, 2, 3, 1])))
    print(list(it.compress("abcd", [1, 0, 1, 0])))
    print(list(it.zip_longest("ab", "xyz", fillvalue="-")))

    print(list(it.product("ab", repeat=2)))
    print(list(it.permutations("abc", 2)))
    print(list(it.combinations("abcd", 2)))

    # groupby groups consecutive items, so sort by the key first
    words = sorted(["apple", "bat", "avocado", "cherry", "banana"], key=lambda w: w[0])
    for letter, group in it.groupby(words, key=lambda w: w[0]):
        print(letter, list(group))

    a, b = it.tee(iter([1, 2, 3]))
    print(list(a), list(b))


if __name__ == "__main__":
    main()
