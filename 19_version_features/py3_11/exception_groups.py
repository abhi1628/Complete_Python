# Requires: Python 3.11+
# PEP 654: ExceptionGroup and except*. PEP 678: add_note().


def check_order(order: dict) -> None:
    problems = []
    if order.get("qty", 0) <= 0:
        problems.append(ValueError("qty must be positive"))
    if "sku" not in order:
        problems.append(KeyError("sku"))
    if not isinstance(order.get("price"), (int, float)):
        problems.append(TypeError("price must be a number"))
    if problems:
        raise ExceptionGroup(f"order {order.get('id')} is invalid", problems)


try:
    check_order({"id": 7, "qty": 0, "price": "free"})
except* ValueError as eg:
    print("value problems:", [str(e) for e in eg.exceptions])
except* (KeyError, TypeError) as eg:
    print("structure problems:", [repr(e) for e in eg.exceptions])

# Groups can nest; split() and subgroup() filter them
group = ExceptionGroup("outer", [ValueError(1), ExceptionGroup("inner", [TypeError(2), ValueError(3)])])
matched, rest = group.split(ValueError)
print("matched:", matched)
print("rest:", rest)

# add_note: attach context without wrapping the exception
try:
    int("12a")
except ValueError as exc:
    exc.add_note("while parsing row 3 of prices.csv")
    print(exc, "| notes:", exc.__notes__)
