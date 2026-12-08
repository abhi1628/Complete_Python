"""Reading and writing text files. Always pass an explicit encoding."""

import tempfile
from pathlib import Path


def main() -> None:
    folder = Path(tempfile.mkdtemp())
    path = folder / "avengers.txt"

    with open(path, "w", encoding="utf-8") as f:
        f.write("Tony\n")
        f.writelines(["Steve\n", "Thor\n"])
        print("Bruce", file=f)

    with open(path, "a", encoding="utf-8") as f:  # append mode
        f.write("Natasha\n")

    with open(path, encoding="utf-8") as f:
        print(repr(f.read()))

    with open(path, encoding="utf-8") as f:  # iterate line by line: memory friendly
        for number, line in enumerate(f, start=1):
            print(number, line.rstrip())

    with open(path, encoding="utf-8") as f:
        print(f.readline().strip(), f.tell())
        f.seek(0)
        print(f.readlines()[:2])

    # Modes: r, w (truncate), a (append), x (fail if exists), + (read/write), b (binary)
    try:
        open(path, "x", encoding="utf-8")
    except FileExistsError as exc:
        print("FileExistsError:", exc.strerror)

    try:
        open(folder / "missing.txt", encoding="utf-8")
    except FileNotFoundError as exc:
        print("FileNotFoundError:", exc.strerror)


if __name__ == "__main__":
    main()
