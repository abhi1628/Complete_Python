# Requires: Python 3.11+
# PEP 657: tracebacks point at the exact sub-expression that failed with ^^^ markers.
import traceback

data = {"user": {"profile": None}}

try:
    city = data["user"]["profile"]["address"]["city"]
except TypeError:
    print("".join(traceback.format_exc().splitlines(keepends=True)[-4:]))


def ratio(a, b, c, d):
    return (a / b) + (c / d)


try:
    ratio(1, 2, 3, 0)
except ZeroDivisionError:
    print("".join(traceback.format_exc().splitlines(keepends=True)[-4:]))
