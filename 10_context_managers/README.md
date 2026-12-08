# 10 Context Managers

Guaranteed setup and cleanup with the `with` statement.

## Key points

- `with obj as x:` calls `obj.__enter__()` (its return value becomes `x`) and always calls `obj.__exit__(exc_type, exc, tb)` when the block ends, even after an exception.
- Returning `True` from `__exit__` suppresses the exception; return `False` (or nothing) to let it propagate.
- `contextlib.contextmanager` turns a generator into a context manager: code before `yield` is setup, code in `finally` after it is cleanup.
- Files, locks, database transactions, temporary directories and network connections all use this pattern.
- Ready-made helpers in `contextlib`: `suppress`, `redirect_stdout`, `closing`, `chdir` (3.11+) and `ExitStack` for a variable number of resources.

## Programs

| File | Covers |
| --- | --- |
| [01_with_statement.py](01_with_statement.py) | Files, several managers in one `with`, locks |
| [02_class_based.py](02_class_based.py) | A timer and a transaction that rolls back on error |
| [03_contextlib.py](03_contextlib.py) | `@contextmanager`, temporary environment variables, `suppress`, `redirect_stdout`, `ExitStack` |
