"""List, dict and set comprehensions compared with the equivalent loops."""


def main() -> None:
    nums = [10, 1, 0, 5, -1, -2, 6, 7]

    squares_loop = []
    for n in nums:
        squares_loop.append(n**2)
    squares = [n**2 for n in nums]
    assert squares == squares_loop
    print("squares:", squares)

    # filter with a trailing if
    print("divisible by 10:", [n for n in nums if n % 2 == 0 and n % 5 == 0])

    # transform with a conditional expression (if/else goes before for)
    print("square if > 2:", [n**2 if n > 2 else n for n in nums])

    # dict comprehension
    names = ["Tony", "Steve", "Bruce"]
    print({name: len(name) for name in names})
    letters = {1: "a", 2: "b", 3: "c", 4: "d", 5: "e", 6: "f"}
    print({k: v for k, v in letters.items() if k > 3 and k % 3 == 0})

    # invert a mapping
    codes = {"IN": "India", "JP": "Japan"}
    print({v: k for k, v in codes.items()})

    # set comprehension removes duplicates
    print({w.lower() for w in ["Apple", "apple", "APPLE", "Banana"]})

    # walrus inside a comprehension keeps a computed value (3.8+)
    data = ["3", "x", "10", "", "7"]
    print([v for s in data if s.isdigit() and (v := int(s)) > 5])


if __name__ == "__main__":
    main()
