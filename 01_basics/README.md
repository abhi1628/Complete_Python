# 01 Basics

Numbers, variables, input, conditions and loops.

## Key points

- Everything is an object, and a variable is a name bound to one. `a = b` never copies; it adds a second name for the same object.
- `int` has unlimited precision. `float` is a 64-bit IEEE 754 double, so `0.1 + 0.2 != 0.3`; use `decimal.Decimal` for money and `fractions.Fraction` for exact ratios.
- `/` always returns a float, `//` floors (towards negative infinity) and `%` follows the sign of the divisor.
- `==` compares values, `is` compares identity. Use `is` only for singletons such as `None`. CPython caches small ints (-5 to 256), which is why `a is b` sometimes looks like it works for numbers.
- Empty containers, `0`, `0.0`, `""` and `None` are falsy; almost everything else is truthy.
- A loop's `else` block runs when the loop finishes without `break`, which is handy for search loops like the prime check.
- `input()` always returns a `str`; convert it with `int()` or `float()`.

## Programs

| File | Covers |
| --- | --- |
| [day1_variables_input_loops.ipynb](day1_variables_input_loops.ipynb) | Original Day 1 notebook: `id()`, identity, input, unpacking, if/else, leap year, factorial, prime check |
| [01_numbers_and_types.py](01_numbers_and_types.py) | int, float, complex, bool, Decimal, Fraction, truthiness, conversions |
| [02_variables_and_unpacking.py](02_variables_and_unpacking.py) | Names and references, swapping, star unpacking, augmented assignment, walrus |
| [03_control_flow.py](03_control_flow.py) | if/elif/else, conditional expressions, `for`/`while` with `else`, `range`, `enumerate`, `zip`, `match` |
| [04_patterns_and_number_programs.py](04_patterns_and_number_programs.py) | Factorial, Fibonacci, digit sum, star patterns, written as functions |
