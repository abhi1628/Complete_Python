# 12 Modules and Packages

Organising code into files and folders, and how `import` finds them.

## Key points

- A module is a `.py` file. A package is a folder of modules, usually with an `__init__.py` that runs on first import and defines what the package exposes.
- Python searches `sys.path` for imports. The folder of the script being run comes first, then the standard library and installed packages.
- A module runs once per process; later imports reuse the cached object from `sys.modules`.
- `if __name__ == "__main__":` separates code that should run as a script from code that runs on import.
- Inside a package, use relative imports (`from .shapes import Circle`). `python -m package` runs `package/__main__.py`.
- `__all__` lists the public names for `from module import *`. A leading underscore marks internal modules and names.
- `importlib.import_module` imports by name at runtime (plugins); `importlib.util.find_spec` checks if something is installed.

## Programs

| File | Covers |
| --- | --- |
| [geometry/](geometry/) | A small package: `__init__.py`, public modules, an internal module, `__main__.py` |
| [01_import_styles.py](01_import_styles.py) | `import`, `from ... import`, aliases, `sys.modules`, `sys.path` |
| [02_main_guard.py](02_main_guard.py) | `__name__`, running a package with `python -m geometry` |
| [03_dynamic_imports.py](03_dynamic_imports.py) | Optional dependencies, `importlib`, `find_spec` |

Run the scripts from any folder; Python adds the script's own folder to `sys.path`, which is how they find `geometry`.
