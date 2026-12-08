# Requires: Python 3.14+
# compression.zstd (PEP 784), uuid.uuid7(), heapq max-heap functions,
# Path.copy()/move(), and asyncio introspection commands.
import heapq
import tempfile
import uuid
from compression import zstd
from pathlib import Path

data = b"python " * 1000
packed = zstd.compress(data)
print(f"zstd: {len(data)} -> {len(packed)} bytes, round trip ok: {zstd.decompress(packed) == data}")

# UUIDv7 is time-ordered, so new IDs sort after older ones (good for database keys)
ids = [uuid.uuid7() for _ in range(3)]
print(ids[0], "| sorted by creation:", ids == sorted(ids))

scores = [40, 95, 70, 88]
heapq.heapify_max(scores)  # previously you negated values to fake a max-heap
print("top scores:", [heapq.heappop_max(scores) for _ in range(2)])

root = Path(tempfile.mkdtemp())
src = root / "notes.txt"
src.write_text("hello", encoding="utf-8")
copied = src.copy(root / "notes_backup.txt")  # copies data and, optionally, metadata
moved = copied.move(root / "archive.txt")
print(sorted(p.relative_to(root).as_posix() for p in root.rglob("*")))

# Not shown here: `python -m asyncio ps <PID>` and `pstree <PID>` list the
# running tasks of another process.
