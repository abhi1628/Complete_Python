# Requires: Python 3.14+
# PEP 649/749: annotations are no longer evaluated at definition time. They are
# computed on demand, so forward references need no quotes and no
# `from __future__ import annotations`.
from annotationlib import Format, get_annotations


class Node:
    def __init__(self, value: int, next: Node | None = None):  # Node is not defined yet: fine
        self.value = value
        self.next = next


def connect(a: Database, b: Cache) -> None:  # neither name exists yet  # noqa: F821
    pass


print(get_annotations(Node.__init__))

# Undefined names: choose how to see them
print(get_annotations(connect, format=Format.STRING))
print(get_annotations(connect, format=Format.FORWARDREF))
try:
    get_annotations(connect, format=Format.VALUE)
except NameError as exc:
    print("NameError:", exc)


class Database: ...


class Cache: ...


print(get_annotations(connect))  # evaluates now that the names exist
