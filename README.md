# Complete Python

Notes, notebooks and programs from a Python training that started in July 2022, organised by topic and extended to cover the language from the basics to concurrency, the changes in every release from 3.8 to 3.15, and a few complete projects.

Each topic folder has a README with a short explanation and a table of its programs. The original Colab notebooks sit next to new `.py` scripts that can be run and are tested.

## Getting started

Python 3.11 or newer is needed for the topic scripts and projects. The version-feature scripts need the version they demonstrate.

```
git clone https://github.com/abhi1628/Complete_python.git
cd Complete_python
python -m venv .venv
source .venv/bin/activate        # Windows: .venv\Scripts\activate
pip install -r requirements.txt

python 08_oop/05_dataclasses.py  # run any example
pytest                           # run every example and test
```

The notebooks open in Google Colab through the badge at the top of each one, or locally with `pip install jupyter` and `jupyter notebook`. Cells that use `input()` wait for you to type a value.

## Contents

| # | Topic | Highlights |
| --- | --- | --- |
| 01 | [Basics](01_basics/) | Numbers, identity vs equality, unpacking, control flow, classic number programs |
| 02 | [Strings](02_strings/) | Slicing, methods, f-strings and format specs, Unicode and bytes |
| 03 | [Collections](03_collections/) | Lists, tuples, dicts, sets, `collections`, shallow vs deep copy |
| 04 | [Comprehensions](04_comprehensions/) | List, dict and set comprehensions, nesting, generator expressions |
| 05 | [Functions and closures](05_functions/) | Argument kinds, LEGB scope, closures, lambda, `functools` |
| 06 | [Decorators](06_decorators/) | Writing decorators, arguments, stacking, retry, timing, caching |
| 07 | [Iterators and generators](07_iterators_and_generators/) | The iterator protocol, `yield`, `yield from`, `send`, `itertools`, pipelines |
| 08 | [OOP](08_oop/) | Classes, inheritance and MRO, properties, dunder methods, dataclasses, ABCs, protocols, descriptors, enums |
| 09 | [Exceptions](09_exceptions/) | try/except/else/finally, custom exceptions, chaining, `ExceptionGroup` |
| 10 | [Context managers](10_context_managers/) | `with`, `__enter__`/`__exit__`, `contextlib`, `ExitStack` |
| 11 | [File I/O](11_file_io/) | Text and binary files, `pathlib`, CSV, JSON, `struct` |
| 12 | [Modules and packages](12_modules_and_packages/) | Imports, `sys.path`, packages, `__main__`, `importlib` |
| 13 | [Type hints](13_typing/) | Annotations, generics, protocols, `TypedDict`, runtime introspection |
| 14 | [Regular expressions](14_regex/) | `re` functions, groups, lookarounds, tested validators |
| 15 | [Concurrency](15_concurrency/) | Threads, processes, `concurrent.futures`, asyncio, `TaskGroup` |
| 16 | [Testing](16_testing/) | pytest fixtures and parametrize, mocks, unittest, doctest |
| 17 | [NumPy](17_numpy/) | Arrays, axes, broadcasting, views, linear algebra |
| 18 | [Practice problems](18_practice_problems/) | Interview questions as tested functions |
| 19 | [Version features](19_version_features/) | What changed in 3.8, 3.9, 3.10, 3.11, 3.12, 3.13, 3.14 and 3.15, with a script per feature |

### Projects

| Project | Description |
| --- | --- |
| [todo_cli](projects/todo_cli/) | JSON-backed todo list with priorities, due dates and tags |
| [expense_tracker](projects/expense_tracker/) | SQLite expense tracker with monthly budgets and CSV export |
| [web_scraper](projects/web_scraper/) | Polite paginated scraper using only the standard library |
| [async_downloader](projects/async_downloader/) | Concurrent downloader with retries, streaming and checksums |
| [xtea_cipher](projects/xtea_cipher/) | XTEA block cipher with CBC mode and HMAC, from the Dynamic XTEA session |

## Tests

`pytest` from the repository root runs:

- [tests/test_scripts.py](tests/test_scripts.py), which executes every example script and fails if any of them exits with an error. Version-feature scripts newer than the running interpreter are skipped.
- The unit tests in `14_regex`, `16_testing`, `18_practice_problems` and each project.

Everything passes on CPython 3.11, 3.12, 3.13, 3.14 and 3.15. The GitHub Actions workflow runs the same matrix and checks the code with `ruff`.

## Repository layout

```
NN_topic/
    README.md          theory and a table of the programs
    *.ipynb            original training notebooks
    NN_name.py         runnable examples
    test_*.py          tests, where the topic has reusable code
projects/<name>/       one module, a test file and a README per project
tests/                 runs every example script
```

[CHANGES.md](CHANGES.md) lists where each original file moved and the bugs fixed in them.

## License

MIT, see [LICENSE](LICENSE).
