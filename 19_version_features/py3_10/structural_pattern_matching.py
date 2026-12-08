# Requires: Python 3.10+
# PEP 634: match/case matches on values, sequences, mappings and class shapes.
from dataclasses import dataclass

rich_avenger = "Tony"

# Example 01: literal pattern with a wildcard
match rich_avenger:
    case "Tony":
        print(f"{rich_avenger} is the richest avenger")
    case _:
        print("He is not the richest avenger")

# Example 02: OR patterns
match rich_avenger:
    case "Tony" | "IronMan":
        print(f"{rich_avenger} is the richest avenger")
    case _:
        print("He is not the richest avenger")

# Example 03: sequence patterns
avengers = ("Peter", "Stephen", "Wong")
match avengers:
    case ("Tony", "Steve", "Thor"):
        print("Old Avengers")
    case ("Peter", "Stephen", "Wong"):
        print("New Avengers")
    case _:
        print("Not an Avenger")


# Example 04: capture, star patterns and guards
def describe(command: str) -> str:
    match command.split():
        case ["go", direction]:
            return f"moving {direction}"
        case ["pick", "up", *items] if items:
            return f"picking up {', '.join(items)}"
        case ["quit" | "exit"]:
            return "bye"
        case _:
            return f"unknown command: {command!r}"


for cmd in ("go north", "pick up sword shield", "exit", "dance"):
    print(describe(cmd))


# Example 05: mapping and class patterns
@dataclass
class Point:
    x: int
    y: int


def where(obj) -> str:
    match obj:
        case Point(x=0, y=0):
            return "origin"
        case Point(x=0, y=y):
            return f"on the y axis at {y}"
        case Point():
            return "somewhere else"
        case {"type": "circle", "radius": r}:
            return f"circle of radius {r}"
        case [int() | float() as a, int() | float() as b]:
            return f"pair of numbers {a}, {b}"
        case _:
            return "unknown"


for obj in (Point(0, 0), Point(0, 5), Point(2, 3), {"type": "circle", "radius": 4}, [1, 2.5], "x"):
    print(where(obj))
