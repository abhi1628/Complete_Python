# Requires: Python 3.15+
# PEP 814: frozendict, an immutable and hashable mapping built in.
config = frozendict(host="localhost", port=5432)
print(config, config["port"], len(config))

try:
    config["port"] = 1  # type: ignore[index]
except TypeError as exc:
    print("TypeError:", exc)

# Hashable, so it can be a dict key, a set member or an lru_cache argument
cache = {frozendict(user="tony", page=1): ["result"]}
print(cache[frozendict(page=1, user="tony")])  # equality ignores key order

# Merging returns a new frozendict; the original is untouched
updated = config | {"port": 6543}
print(updated, config, type(updated).__name__)
print(isinstance(config, dict))  # not a dict subclass
