# Requires: Python 3.13+
# PEP 696 type parameter defaults, PEP 702 @deprecated, PEP 705 ReadOnly,
# PEP 742 TypeIs.
import warnings
from typing import ReadOnly, TypedDict, TypeIs


class Box[T = int]:  # T defaults to int when not given
    def __init__(self, item: T) -> None:
        self.item = item


class Movie(TypedDict):
    title: ReadOnly[str]  # type checkers reject assignments to this key
    rating: float


def is_str(value: object) -> TypeIs[str]:  # narrows in both the if and the else branch
    return isinstance(value, str)


@warnings.deprecated("use new_api() instead")
def old_api() -> str:
    return "old"


print(Box.__type_params__[0].__default__)
m: Movie = {"title": "Dune", "rating": 8.0}
print(m, [v for v in (1, "a", 2.0, "b") if is_str(v)])

with warnings.catch_warnings(record=True) as caught:
    warnings.simplefilter("always")
    old_api()
print(caught[0].category.__name__, caught[0].message)
