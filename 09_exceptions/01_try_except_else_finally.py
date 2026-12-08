"""try / except / else / finally and choosing which exceptions to catch."""


def safe_divide(a: float, b: float) -> float | None:
    try:
        result = a / b
    except ZeroDivisionError as exc:
        print(f"  cannot divide: {exc}")
        return None
    else:  # runs only when no exception was raised
        print("  division ok")
        return result
    finally:  # always runs, even after return
        print("  finally runs")


def parse_age(text: str) -> int:
    try:
        age = int(text)
    except ValueError:
        raise ValueError(f"not a number: {text!r}") from None
    if age < 0:
        raise ValueError("age cannot be negative")
    return age


def first_item(data):
    try:
        return data[0]
    except (IndexError, KeyError, TypeError) as exc:  # several types in one clause
        return f"{type(exc).__name__}: {exc}"


def main() -> None:
    print(safe_divide(10, 2))
    print(safe_divide(10, 0))

    for raw in ("42", "abc", "-1"):
        try:
            print(parse_age(raw))
        except ValueError as exc:
            print("ValueError:", exc)

    print(first_item([]), "|", first_item({}), "|", first_item(None))

    # Exception hierarchy: catch specific classes before general ones
    print(ZeroDivisionError.__mro__)
    print(issubclass(FileNotFoundError, OSError), issubclass(KeyError, LookupError))

    # Avoid a bare `except:`; it also catches KeyboardInterrupt and SystemExit.


if __name__ == "__main__":
    main()
