"""Special (dunder) methods let objects work with operators and built-ins."""

from __future__ import annotations

import math


class Vector:
    def __init__(self, x: float, y: float):
        self.x, self.y = x, y

    def __repr__(self) -> str:  # for developers: unambiguous
        return f"Vector({self.x}, {self.y})"

    def __str__(self) -> str:  # for users: readable
        return f"({self.x}, {self.y})"

    def __eq__(self, other: object) -> bool:
        if not isinstance(other, Vector):
            return NotImplemented
        return (self.x, self.y) == (other.x, other.y)

    def __hash__(self) -> int:  # defining __eq__ removes the default __hash__
        return hash((self.x, self.y))

    def __add__(self, other: Vector) -> Vector:
        return Vector(self.x + other.x, self.y + other.y)

    def __mul__(self, scalar: float) -> Vector:
        return Vector(self.x * scalar, self.y * scalar)

    __rmul__ = __mul__  # so 3 * v works as well as v * 3

    def __abs__(self) -> float:
        return math.hypot(self.x, self.y)

    def __bool__(self) -> bool:
        return bool(self.x or self.y)

    def __iter__(self):
        yield self.x
        yield self.y


class Playlist:
    """A container: len(), indexing, membership and iteration."""

    def __init__(self, *songs: str):
        self._songs = list(songs)

    def __len__(self) -> int:
        return len(self._songs)

    def __getitem__(self, index):
        return self._songs[index]

    def __contains__(self, song: str) -> bool:
        return song in self._songs

    def __call__(self) -> str:
        return f"playing {self._songs[0]}"


def main() -> None:
    v, w = Vector(3, 4), Vector(1, 1)
    print(repr(v), str(v), v + w, v * 2, 3 * w, abs(v), bool(Vector(0, 0)))
    print(v == Vector(3, 4), {v, Vector(3, 4)}, list(v))
    x, y = v
    print(x, y)

    p = Playlist("Back in Black", "Thunderstruck", "Highway to Hell")
    print(len(p), p[0], p[-1], p[1:], "Thunderstruck" in p, p())
    for song in p:  # __getitem__ alone is enough for iteration
        print(" -", song)


if __name__ == "__main__":
    main()
