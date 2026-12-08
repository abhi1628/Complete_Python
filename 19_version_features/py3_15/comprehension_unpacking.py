# Requires: Python 3.15+
# PEP 798: * and ** unpacking inside comprehensions.
lists = [[1, 2], [3, 4], [5]]
print([*part for part in lists])  # before: [x for part in lists for x in part]

sets = [{1, 2}, {2, 3}, {3, 4}]
print({*s for s in sets})

defaults = [{"theme": "light", "lang": "en"}, {"theme": "dark"}, {"font": 12}]
print({**d for d in defaults})  # later dicts win, like {**a, **b}

print(list(*range(n) for n in range(4)))  # generator form
