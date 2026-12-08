# Requires: Python 3.9+
# PEP 585: use list[int], dict[str, int] etc. directly in annotations,
# instead of typing.List, typing.Dict.


def group_lengths(words: list[str]) -> dict[int, list[str]]:
    groups: dict[int, list[str]] = {}
    for w in words:
        groups.setdefault(len(w), []).append(w)
    return groups


print(group_lengths(["a", "bb", "cc", "ddd"]))
print(list[int], type(list[int]))
