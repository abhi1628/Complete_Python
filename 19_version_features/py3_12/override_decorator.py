# Requires: Python 3.12+
# PEP 698: typing.override marks methods that must override a parent method.
# A type checker reports an error if the parent method is renamed or removed.
from typing import override


class Base:
    def greet(self) -> str:
        return "hello"


class Child(Base):
    @override
    def greet(self) -> str:
        return "hi"

    @override
    def greeet(self) -> str:  # typo: mypy/pyright flag this, runtime does not
        return "oops"


print(Child().greet(), Child.greet.__override__)
