# 04 Comprehensions

Building lists, dicts and sets from other iterables in one expression.

## Key points

- Shape: `[expression for item in iterable if condition]`. Dict: `{k: v for ...}`. Set: `{x for ...}`.
- A filter goes at the end (`if n > 0`). A transformation with a fallback goes at the front (`n if n > 0 else 0`).
- Multiple `for` clauses read left to right, like nested loops.
- Parentheses give a generator expression, which produces items lazily and uses almost no memory. Pass it straight to `sum()`, `any()`, `max()` and friends.
- Comprehensions have their own scope, so the loop variable does not leak.
- If it needs more than two loops or a long condition, write a normal loop.

## Programs

| File | Covers |
| --- | --- |
| [01_list_dict_set.py](01_list_dict_set.py) | Loop vs comprehension, filtering, conditional expressions, dict and set comprehensions, walrus |
| [02_nested.py](02_nested.py) | Flattening, transposing, cartesian products, multiplication tables |
| [03_generator_expressions.py](03_generator_expressions.py) | Lazy evaluation, memory use, single-pass behaviour |
