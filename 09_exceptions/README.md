# 09 Exceptions

Handling errors, raising your own, and keeping the cause of an error visible.

## Key points

- `try` / `except` / `else` / `finally`: `else` runs only if nothing was raised, `finally` always runs.
- Catch the most specific exception you can handle. A bare `except:` also catches `KeyboardInterrupt` and `SystemExit`; `except Exception:` is the broadest you normally want.
- Order `except` clauses from specific to general, because the first match wins.
- Define a base exception for your module and subclass it, so callers can catch everything from you in one clause.
- `raise NewError(...) from exc` keeps the original error as `__cause__`. A bare `raise` inside `except` re-raises with the original traceback.
- EAFP ("easier to ask forgiveness than permission") is the usual Python style: try the operation and handle the failure, rather than checking every precondition first (LBYL).
- 3.11 added `ExceptionGroup` and `except*` for several errors at once (for example from concurrent tasks), and `add_note()` for extra context.

## Programs

| File | Covers |
| --- | --- |
| [exception_handling.ipynb](exception_handling.ipynb) | Original Day 8 notebook: try/except/finally, handling input errors |
| [lbyl_vs_eafp.ipynb](lbyl_vs_eafp.ipynb) | Original notebook: the two error-handling styles |
| [01_try_except_else_finally.py](01_try_except_else_finally.py) | Full try statement, multiple exception types, the exception hierarchy |
| [02_custom_exceptions.py](02_custom_exceptions.py) | An exception hierarchy with extra attributes |
| [03_chaining_and_tracebacks.py](03_chaining_and_tracebacks.py) | `raise from`, re-raising, implicit context, logging, `add_note` |
| [04_exception_groups.py](04_exception_groups.py) | `ExceptionGroup`, `except*`, failures from an `asyncio.TaskGroup` |
