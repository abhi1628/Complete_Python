# 06 Decorators

Functions that wrap other functions to add behaviour without changing their code.

## Key points

- `@decorator` above `def f` is shorthand for `f = decorator(f)`.
- A wrapper should accept `*args, **kwargs`, call the original and **return its result**.
- Always apply `functools.wraps(func)` to the wrapper so the name, docstring and signature survive.
- A decorator that takes arguments is a function that returns a decorator: three levels of nesting.
- Stacked decorators apply bottom-up: `@a` over `@b` means `a(b(f))`.
- Decorators can also wrap classes (to register or modify them), and a class with `__call__` can act as a decorator that keeps state.

## Programs

| File | Covers |
| --- | --- |
| [01_function_decorators.py](01_function_decorators.py) | The divide-by-zero guard from Day 7 (fixed), tracing, `functools.wraps` |
| [02_decorators_with_arguments.py](02_decorators_with_arguments.py) | `repeat(n)`, `retry` with exponential back-off |
| [03_stacking_and_class_decorators.py](03_stacking_and_class_decorators.py) | Stacking order, class registries, a class used as a decorator |
| [04_practical_decorators.py](04_practical_decorators.py) | Timing, memoisation, type validation, role checks |
