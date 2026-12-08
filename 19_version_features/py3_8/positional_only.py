# Requires: Python 3.8+
# PEP 570: parameters before / are positional-only.
# Parameters after / can be passed by position or keyword.


def raised_to(x, y, /, z=None):
    w = x**y
    if z is not None:
        w %= z
    return w


print(raised_to(3, 5, z=6))
print(raised_to(3, 5, 6))
try:
    raised_to(x=3, y=5)
except TypeError as exc:
    print("TypeError:", exc)
