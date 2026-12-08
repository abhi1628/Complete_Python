"""importlib: import by name at runtime, reload modules and check availability."""

import importlib
import importlib.util
import sys


def load_plugin(name: str):
    """Import a module by name, returning None if it is not installed."""
    if importlib.util.find_spec(name) is None:
        return None
    return importlib.import_module(name)


def main() -> None:
    for name in ("json", "tomllib", "surely_not_installed"):
        module = load_plugin(name)
        print(f"{name:22} ->", "available" if module else "missing")

    # Optional dependency pattern
    try:
        import numpy as np  # noqa: F401

        has_numpy = True
    except ImportError:
        has_numpy = False
    print("numpy installed:", has_numpy)

    json = importlib.import_module("json")
    print(json.dumps({"ok": True}), "| reload returns the same module:", importlib.reload(json) is sys.modules["json"])


if __name__ == "__main__":
    main()
