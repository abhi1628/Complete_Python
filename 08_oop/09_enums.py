"""Enums give names to a fixed set of values."""

from enum import Enum, Flag, IntEnum, StrEnum, auto


class Color(Enum):
    RED = 1
    GREEN = 2
    BLUE = 3


class Priority(IntEnum):
    LOW = 1
    MEDIUM = 2
    HIGH = 3


class Status(StrEnum):  # 3.11+
    OPEN = auto()  # value is the lower-case member name
    CLOSED = auto()


class Permission(Flag):
    READ = auto()
    WRITE = auto()
    EXECUTE = auto()


def main() -> None:
    print(Color.RED, Color.RED.name, Color.RED.value, Color(2), Color["BLUE"])
    print([c.name for c in Color], Color.RED is Color(1))
    print(Priority.HIGH > Priority.LOW, sorted([Priority.HIGH, Priority.LOW]))
    print(Status.OPEN == "open", f"status={Status.CLOSED}")

    rw = Permission.READ | Permission.WRITE
    print(rw, Permission.WRITE in rw, Permission.EXECUTE in rw)


if __name__ == "__main__":
    main()
