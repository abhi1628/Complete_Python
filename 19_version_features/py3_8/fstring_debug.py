# Requires: Python 3.8+
# f-string `=` specifier prints the expression and its value.
import math

radius = 2.5
print(f"{radius=}")
print(f"{math.pi * radius**2=:.2f}")
print(f"{radius = }")  # spaces around = are kept
