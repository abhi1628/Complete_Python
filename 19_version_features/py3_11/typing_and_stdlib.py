# Requires: Python 3.11+
# typing.Self (PEP 673), LiteralString (PEP 675), Required/NotRequired (PEP 655),
# variadic generics (PEP 646), plus StrEnum, datetime.UTC and better fromisoformat.
from dataclasses import dataclass
from datetime import UTC, datetime
from enum import StrEnum, auto
from typing import LiteralString, NotRequired, Self, TypedDict


@dataclass
class Node:
    value: int
    next: "Node | None" = None

    def append(self, value: int) -> Self:
        self.next = type(self)(value)
        return self.next


class User(TypedDict):
    name: str
    email: NotRequired[str]


def run_query(sql: LiteralString) -> str:  # a type checker rejects strings built from user input
    return f"running: {sql}"


class Color(StrEnum):
    RED = auto()
    GREEN = auto()


head = Node(1)
head.append(2).append(3)
print(head)
user: User = {"name": "tony"}
print(user, run_query("SELECT * FROM users"))
print(Color.RED, Color.RED == "red")
print(datetime.now(UTC).tzinfo, datetime.fromisoformat("2026-12-08T10:15:00Z"))
