"""Assignment, shallow copy and deep copy."""

import copy


def main() -> None:
    original = [1, [2, 3]]

    alias = original  # same object
    shallow = original.copy()  # also list(original) or original[:]
    deep = copy.deepcopy(original)

    original[1].append(4)
    original.append(5)

    print("original:", original)
    print("alias:   ", alias, "(same object)")
    print("shallow: ", shallow, "(new outer list, shared inner list)")
    print("deep:    ", deep, "(fully independent)")
    print(alias is original, shallow is original, shallow[1] is original[1], deep[1] is original[1])


if __name__ == "__main__":
    main()
