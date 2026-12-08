# Requires: Python 3.12+
# itertools.batched, Path.walk, better error suggestions, and comprehension inlining (PEP 709).
import itertools
import subprocess
import sys
import tempfile
from pathlib import Path

print(list(itertools.batched("ABCDEFG", 3)))

root = Path(tempfile.mkdtemp())
(root / "a" / "b").mkdir(parents=True)
(root / "a" / "b" / "f.txt").write_text("x", encoding="utf-8")
for dirpath, dirnames, filenames in root.walk():
    print(dirpath.relative_to(root).as_posix(), dirnames, filenames)

# Missing-import and self.attribute suggestions
for snippet in ("sys.version", "class A:\n  def __init__(self): self.blech = 1\n  def f(self): return blech\nA().f()"):
    result = subprocess.run([sys.executable, "-c", snippet], capture_output=True, text=True)
    print(result.stderr.strip().splitlines()[-1])
