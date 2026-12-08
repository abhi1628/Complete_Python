# 19 Python Version Features: 3.8 to 3.15

What each release added, with a runnable example for every feature. Every script starts with a `# Requires: Python 3.X+` line; run it with that version or newer.

## Release overview

| Version | Released | Security support ends | Headline features |
| --- | --- | --- | --- |
| 3.8 | Oct 2019 | ended Oct 2024 | Walrus operator `:=`, positional-only parameters, f-string `=` |
| 3.9 | Oct 2020 | ended Oct 2025 | Dict `\|` merge, `removeprefix`/`removesuffix`, `list[int]` in hints, `zoneinfo` |
| 3.10 | Oct 2021 | ended Oct 2026 | `match` statement, `X \| Y` unions, clearer syntax errors, `zip(strict=True)` |
| 3.11 | Oct 2022 | Oct 2027 | 10-60% faster, `ExceptionGroup`/`except*`, precise error locations, `tomllib`, `TaskGroup` |
| 3.12 | Oct 2023 | Oct 2028 | `def f[T]()` and `type` aliases, f-strings with any quotes, `@override`, `itertools.batched` |
| 3.13 | Oct 2024 | Oct 2029 | New REPL, experimental free-threading and JIT, `copy.replace`, dead modules removed |
| 3.14 | Oct 2025 | Oct 2030 | t-strings, deferred annotations, `except A, B`, `compression.zstd`, multiple interpreters, free-threading supported |
| 3.15 | Oct 2026 | Oct 2031 | `lazy import`, `*` unpacking in comprehensions, `frozendict`, `sentinel`, UTF-8 by default |

Details were checked against the official "What's New" pages at https://docs.python.org/3/whatsnew/ and every script was run on CPython 3.9.25, 3.10.20, 3.11.18, 3.12.3, 3.13.18, 3.14.6 and 3.15.2 (plus the free-threaded 3.13t and 3.14t builds for `free_threading.py`).

## The same task in different versions

| Task | Before | Now | Since |
| --- | --- | --- | --- |
| Merge two dicts | `{**a, **b}` | `a \| b` | 3.9 |
| Strip a file extension | `name[:-3] if name.endswith(".py") else name` | `name.removesuffix(".py")` | 3.9 |
| Annotate a list of ints | `from typing import List; List[int]` | `list[int]` | 3.9 |
| Optional value | `Optional[int]` | `int \| None` | 3.10 |
| Branch on data shape | `if isinstance(...) and len(...) == 2 ...` | `match`/`case` | 3.10 |
| Several context managers | nested `with` or backslashes | `with (open(a) as f, open(b) as g):` | 3.10 |
| Handle several concurrent errors | first error only | `except* ValueError:` | 3.11 |
| Read a TOML config | third-party `toml` | `import tomllib` | 3.11 |
| Generic function | `T = TypeVar("T")` then `def f(x: T) -> T` | `def f[T](x: T) -> T` | 3.12 |
| Copy with changes | `dataclasses.replace`, `nt._replace`, `d.replace` | `copy.replace(obj, field=value)` | 3.13 |
| Forward reference in a hint | `"Node"` in quotes | `Node` | 3.14 |
| Catch two exceptions | `except (A, B):` | `except A, B:` | 3.14 |
| Safe string templating | manual escaping | `t"..."` templates | 3.14 |
| Flatten a list of lists | `[x for xs in lists for x in xs]` | `[*xs for xs in lists]` | 3.15 |
| Defer an expensive import | import inside the function | `lazy import json` | 3.15 |
| Immutable mapping | `types.MappingProxyType` | `frozendict(...)` | 3.15 |

## Scripts by version

### 3.8 ([py3_8](py3_8/)), from the original training

| File | Feature |
| --- | --- |
| [walrus_even_odd.py](py3_8/walrus_even_odd.py) | PEP 572 assignment expressions |
| [walrus_comprehension.py](py3_8/walrus_comprehension.py) | Walrus inside a comprehension |
| [positional_only.py](py3_8/positional_only.py) | PEP 570 positional-only parameters |
| [fstring_debug.py](py3_8/fstring_debug.py) | `f"{expr=}"` |

### 3.9 ([py3_9](py3_9/))

| File | Feature |
| --- | --- |
| [dict_merge.py](py3_9/dict_merge.py) | PEP 584 `\|` and `\|=` for dicts (original script, extended) |
| [removeprefix_removesuffix.py](py3_9/removeprefix_removesuffix.py) | PEP 616, and why `rstrip(".py")` is a bug (original script, extended) |
| [builtin_generic_types.py](py3_9/builtin_generic_types.py) | PEP 585 `list[int]`, `dict[str, int]` |
| [zoneinfo_timezones.py](py3_9/zoneinfo_timezones.py) | PEP 615 IANA time zones |
| [cache_math_graphlib.py](py3_9/cache_math_graphlib.py) | `functools.cache`, `math.lcm`, `graphlib` |

### 3.10 ([py3_10](py3_10/))

| File | Feature |
| --- | --- |
| [structural_pattern_matching.py](py3_10/structural_pattern_matching.py) | PEP 634 `match`: literals, OR, sequences, captures, guards, mappings, classes (original script, extended) |
| [better_error_tracking.py](py3_10/better_error_tracking.py) | Original hands-on script for the new syntax errors |
| [better_error_messages.py](py3_10/better_error_messages.py) | The same errors printed automatically, and "Did you mean" suggestions |
| [union_types_and_typing.py](py3_10/union_types_and_typing.py) | PEP 604 `X \| Y`, `ParamSpec`, `TypeAlias` |
| [context_managers_and_misc.py](py3_10/context_managers_and_misc.py) | Parenthesised `with`, `zip(strict=True)`, `int.bit_count`, `dataclass(slots=True)`, `aiter`/`anext` |

### 3.11 ([py3_11](py3_11/))

| File | Feature |
| --- | --- |
| [exception_groups.py](py3_11/exception_groups.py) | PEP 654 `ExceptionGroup`/`except*`, PEP 678 `add_note` |
| [fine_grained_error_locations.py](py3_11/fine_grained_error_locations.py) | PEP 657 `~~~^^^` markers in tracebacks |
| [tomllib_config.py](py3_11/tomllib_config.py) | PEP 680 `tomllib` |
| [faster_cpython_benchmark.py](py3_11/faster_cpython_benchmark.py) | Run under several versions to see the speed-up |
| [typing_and_stdlib.py](py3_11/typing_and_stdlib.py) | `Self`, `LiteralString`, `NotRequired`, `StrEnum`, `datetime.UTC` |
| [asyncio_taskgroup_timeout.py](py3_11/asyncio_taskgroup_timeout.py) | `asyncio.TaskGroup`, `asyncio.timeout` |

### 3.12 ([py3_12](py3_12/))

| File | Feature |
| --- | --- |
| [type_parameter_syntax.py](py3_12/type_parameter_syntax.py) | PEP 695 `def f[T]`, `class C[T]`, `type Alias = ...` |
| [fstring_improvements.py](py3_12/fstring_improvements.py) | PEP 701 same quotes, backslashes, comments and nesting in f-strings |
| [override_decorator.py](py3_12/override_decorator.py) | PEP 698 `@typing.override` |
| [stdlib_additions.py](py3_12/stdlib_additions.py) | `itertools.batched`, `Path.walk`, "Did you forget to import" |

### 3.13 ([py3_13](py3_13/))

| File | Feature |
| --- | --- |
| [free_threading.py](py3_13/free_threading.py) | PEP 703 free-threaded build: CPU-bound threads in parallel |
| [jit_and_repl.py](py3_13/jit_and_repl.py) | The new REPL, coloured tracebacks, experimental JIT (PEP 744) |
| [copy_replace_and_misc.py](py3_13/copy_replace_and_misc.py) | `copy.replace`, PEP 667 `locals()`, docstring dedent, PEP 594 removals |
| [typing_additions.py](py3_13/typing_additions.py) | Type parameter defaults, `@warnings.deprecated`, `ReadOnly`, `TypeIs` |

### 3.14 ([py3_14](py3_14/))

| File | Feature |
| --- | --- |
| [template_strings.py](py3_14/template_strings.py) | PEP 750 t-strings: HTML escaping and SQL parameters |
| [deferred_annotations.py](py3_14/deferred_annotations.py) | PEP 649/749 lazy annotations and `annotationlib` |
| [syntax_changes.py](py3_14/syntax_changes.py) | PEP 758 `except A, B:`, PEP 765 warning for `return` in `finally` |
| [multiple_interpreters.py](py3_14/multiple_interpreters.py) | PEP 734 `concurrent.interpreters`, `InterpreterPoolExecutor` |
| [stdlib_additions.py](py3_14/stdlib_additions.py) | PEP 784 `compression.zstd`, `uuid.uuid7`, `heapq` max-heap functions, `Path.copy`/`move` |

### 3.15 ([py3_15](py3_15/))

| File | Feature |
| --- | --- |
| [lazy_imports.py](py3_15/lazy_imports.py) | PEP 810 `lazy import` |
| [comprehension_unpacking.py](py3_15/comprehension_unpacking.py) | PEP 798 `*` and `**` in comprehensions |
| [frozendict.py](py3_15/frozendict.py) | PEP 814 built-in `frozendict` |
| [sentinel_and_misc.py](py3_15/sentinel_and_misc.py) | PEP 661 `sentinel`, PEP 686 UTF-8 mode by default, PEP 791 `math.integer` |

3.15 also adds the `profiling` package with the Tachyon sampling profiler (`python -m profiling.sampling`, PEP 799), which works on running programs rather than in a script.

## Performance

`faster_cpython_benchmark.py` on one 4-core Linux VM (best of 3 runs; lower is better). Small benchmarks are noisy, so treat this as a trend rather than a precise measurement:

| Version | Recursion | Loops | Objects | Total |
| --- | --- | --- | --- | --- |
| 3.9 | 2.5 ms | 6.7 ms | 11.9 ms | 0.19 s |
| 3.10 | 3.5 ms | 8.0 ms | 11.0 ms | 0.22 s |
| 3.11 | 1.6 ms | 5.0 ms | 6.9 ms | 0.12 s |
| 3.12 | 1.4 ms | 5.7 ms | 8.5 ms | 0.14 s |
| 3.13 | 1.5 ms | 6.1 ms | 6.2 ms | 0.13 s |
| 3.14 | 1.1 ms | 4.7 ms | 5.6 ms | 0.11 s |
| 3.15 | 1.2 ms | 5.2 ms | 5.8 ms | 0.11 s |

`free_threading.py`, four CPU-bound jobs on four threads: 1.0x speed-up on the standard 3.13 build, 2.5x on 3.13t and 3.0x on 3.14t.

## Running several versions side by side

[uv](https://docs.astral.sh/uv/) installs any CPython version without touching the system Python:

```
uv python install 3.10 3.13t 3.14 3.15
uv run --python 3.14 py3_14/template_strings.py
uv run --python 3.13t py3_13/free_threading.py
```

The `pyenv` tool and the installers from python.org work too.
