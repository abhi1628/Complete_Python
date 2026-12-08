"""Sets: unordered collections of unique, hashable items."""


def main() -> None:
    heroes = {"Tony", "Steve", "Thor"}
    villains = {"Thanos", "Ultron", "Thor"}
    empty = set()  # {} is an empty dict
    print(type(empty).__name__, type({}).__name__)

    print("union:", heroes | villains)
    print("intersection:", heroes & villains)
    print("difference:", heroes - villains)
    print("symmetric difference:", heroes ^ villains)

    # Operators need sets; methods accept any iterable
    print(heroes.union(["Hulk"]))
    try:
        heroes | ["Hulk"]  # type: ignore[operator]
    except TypeError as exc:
        print("TypeError:", exc)

    small, big = {"Tony"}, {"Tony", "Rhodey"}
    print(small <= big, small < big, big >= small, small.isdisjoint({"Peter"}))

    team = {"Hulk", "Steve"}
    team.add("Thor")
    team.discard("Loki")  # no error when missing
    try:
        team.remove("Loki")
    except KeyError:
        print("remove() raises KeyError for a missing item")
    print(sorted(team))

    # Membership tests are O(1) on average
    seen, duplicates = set(), set()
    for x in [1, 2, 3, 2, 1, 4]:
        if x in seen:
            duplicates.add(x)
        seen.add(x)
    print("duplicates:", sorted(duplicates))

    # frozenset is immutable and hashable, so it can be a dict key or a set member
    frozen = frozenset({"a", "b"})
    groups = {frozen: "group 1"}
    print(groups[frozenset({"b", "a"})])

    print({n % 3 for n in range(10)})


if __name__ == "__main__":
    main()
