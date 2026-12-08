"""Dictionaries: key/value mappings that keep insertion order (3.7+)."""


def main() -> None:
    avengers = {1: "Tony", 2: "Steve", 3: "Thor"}
    avengers[4] = "Hulk"
    print(avengers, len(avengers), 3 in avengers)

    # Reading safely
    print(avengers.get(5), avengers.get(5, "unknown"))
    try:
        avengers[5]
    except KeyError as exc:
        print("KeyError:", exc)

    # Iterating
    for key, value in avengers.items():
        print(key, "->", value)
    print(list(avengers.keys()), list(avengers.values()))

    # Updating and removing
    avengers.update({5: "Natasha", 6: "Clint"})
    avengers |= {7: "Wanda"}  # 3.9+
    print(avengers.pop(7), avengers.pop(99, None), avengers.popitem())
    del avengers[1]
    print(avengers)

    # setdefault and building groups
    words = ["apple", "avocado", "banana", "blueberry", "cherry"]
    by_letter: dict[str, list[str]] = {}
    for w in words:
        by_letter.setdefault(w[0], []).append(w)
    print(by_letter)

    # Building dicts
    names = ["Tony", "Steve", "Bruce"]
    heroes = ["Iron Man", "Captain America", "Hulk"]
    print(dict(zip(names, heroes)))
    print(dict.fromkeys(names, 0))
    print({k: v for k, v in zip(names, heroes) if k != "Bruce"})

    # Unzipping
    pairs = [("Tony", "Iron Man"), ("Steve", "Captain America")]
    first, second = zip(*pairs)
    print(first, second)

    # Sorting by value
    scores = {"a": 70, "b": 95, "c": 82}
    print(sorted(scores.items(), key=lambda kv: kv[1], reverse=True))

    # Keys must be hashable
    try:
        {[1, 2]: "list key"}  # noqa: B018
    except TypeError as exc:
        print("TypeError:", exc)


if __name__ == "__main__":
    main()
