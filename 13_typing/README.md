# 13 Type Hints

Annotating code so editors and type checkers (mypy, pyright) can catch mistakes before it runs.

## Key points

- Hints are not checked at runtime. They are documentation that tools can verify.
- Built-in generics: `list[int]`, `dict[str, list[int]]`, `tuple[int, ...]` (3.9+). Unions: `int | None` (3.10+).
- Prefer abstract types for parameters (`Sequence`, `Iterable`, `Mapping` from `collections.abc`) and concrete types for return values.
- `TypeVar` and `Generic` write functions and classes that work with any type while keeping the link between input and output. 3.12 added the shorter `def first[T](items: list[T]) -> T` syntax.
- `Protocol` describes "anything with these methods" without inheritance.
- `TypedDict` types dictionaries with known keys; `NamedTuple` and dataclasses type records.
- `Literal`, `Final`, `Self`, `overload` and `TypeGuard` express more precise contracts.
- Libraries read hints at runtime with `typing.get_type_hints` (dataclasses, pydantic, FastAPI).

Try a checker on this folder: `pip install mypy && mypy 13_typing`.

## Programs

| File | Covers |
| --- | --- |
| [01_annotations_basics.py](01_annotations_basics.py) | Parameter and return hints, unions, `Callable`, `Literal`, `Final`, `Any` |
| [02_generics_and_protocols.py](02_generics_and_protocols.py) | `TypeVar`, a generic `Stack`, a bounded type variable with a `Protocol` |
| [03_typeddict_and_overloads.py](03_typeddict_and_overloads.py) | `TypedDict`, `NotRequired`, `Self`, `@overload`, `TypeGuard` |
| [04_runtime_introspection.py](04_runtime_introspection.py) | `get_type_hints`, `get_origin`, `get_args`, coercing form data |
