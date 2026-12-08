# 05 Functions and Closures

Defining functions, passing arguments, scope, closures and higher-order functions.

## Key points

- Parameter kinds, in order: positional-only (before `/`), normal, `*args`, keyword-only (after `*` or `*args`), `**kwargs`.
- Default values are evaluated once, when the function is defined. A mutable default such as `[]` is shared between calls; use `None` and create the object inside.
- Python passes references to objects ("call by sharing"). Mutating a list argument changes the caller's list; rebinding the parameter does not.
- Names are resolved in LEGB order: Local, Enclosing, Global, Built-in. Assigning to a name makes it local for the whole function unless declared `global` or `nonlocal`.
- A closure is an inner function that keeps access to variables of the function that created it. Decorators are built on closures.
- Functions are objects: store them in dicts, pass them as arguments, return them. `map`, `filter`, `sorted(key=...)` and `functools.reduce` all take functions.
- `lambda` is for short, single-expression functions. If you want to name it, use `def`.

## Programs

| File | Covers |
| --- | --- |
| [day7_functions_scope_closures.ipynb](day7_functions_scope_closures.ipynb) | Original Day 7 notebook: parameters, scope, LEGB, closures, first decorator, `*args`/`**kwargs` |
| [lambda_map_filter_reduce.ipynb](lambda_map_filter_reduce.ipynb) | Original Day 8 notebook: lambda, `map`, `filter`, `reduce` |
| [01_arguments.py](01_arguments.py) | Defaults, keyword and positional-only parameters, unpacking, mutable default pitfall |
| [02_scope_legb.py](02_scope_legb.py) | LEGB, `global`, `nonlocal`, `UnboundLocalError` |
| [03_closures.py](03_closures.py) | Function factories, closure state, late-binding pitfall |
| [04_higher_order_and_lambda.py](04_higher_order_and_lambda.py) | map/filter/reduce vs comprehensions, dispatch tables, `operator` |
| [05_functools.py](05_functools.py) | `cache`, `lru_cache`, `partial`, `singledispatch`, `total_ordering` |
