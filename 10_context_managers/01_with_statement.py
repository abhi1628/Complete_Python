"""The with statement guarantees cleanup through __enter__ and __exit__."""

import os
import tempfile
import threading


def main() -> None:
    path = os.path.join(tempfile.mkdtemp(), "notes.txt")

    # Files close automatically, even if the block raises
    with open(path, "w", encoding="utf-8") as f:
        f.write("hello\n")
    print("closed after block:", f.closed)

    # Several context managers in one statement (parenthesised form is 3.10+)
    with (
        open(path, encoding="utf-8") as src,
        open(path + ".bak", "w", encoding="utf-8") as dst,
    ):
        dst.write(src.read())
    print(open(path + ".bak", encoding="utf-8").read().strip())

    # Locks are context managers too
    lock = threading.Lock()
    with lock:
        print("lock held:", lock.locked())
    print("lock held:", lock.locked())


if __name__ == "__main__":
    main()
