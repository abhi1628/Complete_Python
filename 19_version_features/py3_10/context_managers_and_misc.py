# Requires: Python 3.10+
# Parenthesised context managers, zip(strict=True), int.bit_count,
# dataclass(slots=True, kw_only=True), aiter()/anext().
import asyncio
import tempfile
from dataclasses import dataclass
from pathlib import Path

folder = Path(tempfile.mkdtemp())
with (
    open(folder / "a.txt", "w", encoding="utf-8") as a,
    open(folder / "b.txt", "w", encoding="utf-8") as b,
):
    a.write("A")
    b.write("B")
print(sorted(p.name for p in folder.iterdir()))

try:
    list(zip([1, 2, 3], ["a", "b"], strict=True))
except ValueError as exc:
    print("ValueError:", exc)

print((255).bit_count(), (0b1011).bit_count())


@dataclass(slots=True, kw_only=True)
class Config:
    host: str
    port: int = 80


print(Config(host="example.com"), hasattr(Config(host="x"), "__dict__"))


async def numbers():
    for i in range(3):
        yield i


async def main():
    it = aiter(numbers())
    print(await anext(it), await anext(it), await anext(it, "done"), await anext(it, "done"))


asyncio.run(main())
