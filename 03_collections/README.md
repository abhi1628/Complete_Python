# 03 Collections

The four built-in containers and the `collections` module.

## Key points

| Type | Ordered | Mutable | Duplicates | Typical use |
| --- | --- | --- | --- | --- |
| `list` | yes | yes | yes | sequences that change |
| `tuple` | yes | no | yes | fixed records, dict keys, returning several values |
| `dict` | insertion order | yes | unique keys | lookup by key |
| `set` | no | yes | no | membership tests, removing duplicates, set algebra |

- Membership (`in`) is O(n) for lists and O(1) on average for sets and dicts.
- `b = a` does not copy. `a.copy()`, `list(a)` and `a[:]` make *shallow* copies: nested objects are still shared. Use `copy.deepcopy` for a full copy.
- Dict keys and set members must be hashable, which rules out lists, dicts and sets. Use tuples or `frozenset` instead.
- `dict.get(key, default)` avoids `KeyError`; `setdefault` and `defaultdict` make grouping easy; `Counter` counts.
- `[[0] * 3] * 3` creates three references to the same row. Build nested lists with a comprehension.

## Programs

| File | Covers |
| --- | --- |
| [day2_lists_and_patterns.ipynb](day2_lists_and_patterns.ipynb) | Original Day 2 notebook: LCM, HCF, star patterns, list methods, copying, list comprehensions |
| [day4_list_and_string_methods.ipynb](day4_list_and_string_methods.ipynb) | Original Day 4 notebook: `count`, `index`, `enumerate`, list exercises, string checks |
| [day5_dictionaries.ipynb](day5_dictionaries.ipynb) | Original Day 5 notebook: dict methods, `defaultdict`, `zip`, dict comprehensions |
| [day6_sets.ipynb](day6_sets.ipynb) | Original Day 6 notebook: set operations, add/remove, frozenset |
| [01_lists.py](01_lists.py) | Methods, slicing, sorting with keys, built-ins, de-duplication, nested lists |
| [02_tuples_and_namedtuples.py](02_tuples_and_namedtuples.py) | Tuple packing, hashability, `namedtuple`, `typing.NamedTuple` |
| [03_dicts.py](03_dicts.py) | Access, iteration, update and `\|=`, grouping, building and inverting dicts |
| [04_sets.py](04_sets.py) | Union, intersection, difference, subsets, `frozenset` |
| [05_collections_module.py](05_collections_module.py) | `Counter`, `defaultdict`, `deque`, `OrderedDict`, `ChainMap` |
| [06_copying.py](06_copying.py) | Aliasing vs shallow copy vs deep copy |
