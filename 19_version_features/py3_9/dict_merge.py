# Requires: Python 3.9+
# PEP 584: | and |= merge dictionaries.

# Before 3.9
a = {"apple": 1, "pear": 2}
b = {"orange": 3}
merged = {**a, **b}
print(merged, a)

c = {"apple": 1, "pear": 2}
d = {"orange": 3}
print(c.update(d))  # update() changes c in place and returns None
print(c)

# From 3.9
a = {"apple": 1, "pear": 2}
b = {"orange": 3, "apple": 10}
print(a | b)  # new dict; the right-hand side wins on duplicate keys
print(a)  # unchanged

c = {"apple": 1, "pear": 2}
c |= {"orange": 3}  # in place
print(c)
