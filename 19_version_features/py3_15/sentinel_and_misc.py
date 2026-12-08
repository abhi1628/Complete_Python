# Requires: Python 3.15+
# PEP 661: sentinel() makes unique marker values with a readable repr.
# PEP 686: UTF-8 is the default text encoding everywhere.
# PEP 791: math.integer groups the integer-only maths functions.
import math.integer
import sys

MISSING = sentinel("MISSING")


def get(mapping: dict, key: str, default=MISSING):
    if key in mapping:
        return mapping[key]
    if default is MISSING:  # None stays usable as a real default value
        raise KeyError(key)
    return default


print(MISSING, get({"a": 1}, "a"), get({}, "b", None))

print("UTF-8 mode:", sys.flags.utf8_mode)  # open() without encoding= now means UTF-8

print(math.integer.isqrt(10**20), math.integer.comb(10, 3), math.integer.gcd(84, 36))
