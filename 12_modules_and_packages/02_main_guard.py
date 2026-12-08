"""__name__ is "__main__" when a file is run directly, and the module name when imported."""

import importlib


def main() -> None:
    print("this file's __name__:", __name__)
    units = importlib.import_module("geometry.units")
    print("imported module's __name__:", units.__name__)
    # A package can be run as a program through its __main__.py:
    #   cd 12_modules_and_packages && python -m geometry


if __name__ == "__main__":
    main()
