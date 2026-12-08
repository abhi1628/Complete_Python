# Requires: Python 3.14+
# PEP 758: except can list several types without brackets (when there is no `as`).
# PEP 765: return/break/continue that leave a finally block emit a SyntaxWarning.
import warnings


def parse(value: str) -> int | None:
    try:
        return int(value)
    except ValueError, TypeError:  # brackets were required before 3.14
        return None


print(parse("42"), parse("x"), parse(None))  # type: ignore[arg-type]

code = """
def f():
    try:
        return 1
    finally:
        return 2   # silently replaces the result and swallows exceptions
"""
with warnings.catch_warnings(record=True) as caught:
    warnings.simplefilter("always")
    compile(code, "<example>", "exec")
print(caught[0].category.__name__, "->", caught[0].message)
