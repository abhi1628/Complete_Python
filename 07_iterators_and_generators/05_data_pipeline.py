"""Chaining generators into a lazy pipeline that processes one line at a time."""

import io

LOG = """\
2026-12-01 INFO  user=tony action=login ms=120
2026-12-01 ERROR user=steve action=upload ms=3400
2026-12-02 INFO  user=tony action=upload ms=800
2026-12-02 WARN  user=bruce action=login ms=1500
2026-12-03 ERROR user=tony action=login ms=5000
"""


def read_lines(stream):
    for line in stream:
        yield line.rstrip("\n")


def parse(lines):
    for line in lines:
        day, level, *pairs = line.split()
        record = dict(pair.split("=") for pair in pairs)
        record.update(day=day, level=level, ms=int(record["ms"]))
        yield record


def only(records, level):
    return (r for r in records if r["level"] == level)


def main() -> None:
    records = parse(read_lines(io.StringIO(LOG)))
    errors = list(only(records, "ERROR"))
    for r in errors:
        print(r["day"], r["user"], r["action"], r["ms"], "ms")

    slow = sum(1 for r in parse(read_lines(io.StringIO(LOG))) if r["ms"] > 1000)
    print("requests slower than 1s:", slow)


if __name__ == "__main__":
    main()
