# 07 Iterators and Generators

How `for` loops work, and how to produce values lazily.

## Key points

- An *iterable* has `__iter__` and can be looped over (list, str, dict, file). An *iterator* also has `__next__`, remembers its position and raises `StopIteration` when done.
- `for x in obj` calls `iter(obj)` once, then `next()` until `StopIteration`.
- A function containing `yield` is a generator function. Calling it returns a generator; the body runs only as values are requested, pausing at each `yield`.
- Generators are single-use and memory-light. They are ideal for large files, streams and pipelines.
- `yield from` delegates to another iterable. `send()` passes a value into a paused generator; `close()` triggers its `finally` blocks.
- `itertools` provides fast, composable building blocks: `islice`, `chain`, `groupby`, `product`, `batched` (3.12+) and more.

## Programs

| File | Covers |
| --- | --- |
| [iterators_and_iterables.ipynb](iterators_and_iterables.ipynb) | Original notebook: `__iter__`, `__next__`, `iter()`, `next()` |
| [generators.ipynb](generators.ipynb) | Original notebook: `yield`, generator expressions, Fibonacci generator |
| [01_iterator_protocol.py](01_iterator_protocol.py) | A custom iterable and iterator, what a `for` loop does, `iter(callable, sentinel)` |
| [02_generators.py](02_generators.py) | Generator functions, lazy execution, chunking, infinite generators |
| [03_yield_from_send_close.py](03_yield_from_send_close.py) | Recursive flattening, a running-average coroutine, cleanup on `close()` |
| [04_itertools.py](04_itertools.py) | Infinite iterators, combinatorics, grouping, batching |
| [05_data_pipeline.py](05_data_pipeline.py) | A lazy log-processing pipeline built from generators |
