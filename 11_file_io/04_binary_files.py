"""Binary files, struct packing and checksums."""

import hashlib
import struct
import tempfile
from pathlib import Path

RECORD = struct.Struct("<I10sf")  # little-endian: uint32, 10-byte string, float32


def main() -> None:
    path = Path(tempfile.mkdtemp()) / "records.bin"
    records = [(1, b"Tony", 99.5), (2, b"Steve", 88.25)]

    with open(path, "wb") as f:
        for rec in records:
            f.write(RECORD.pack(*rec))
    print(path.stat().st_size, "bytes =", len(records), "x", RECORD.size)

    with open(path, "rb") as f:
        while chunk := f.read(RECORD.size):
            rid, name, score = RECORD.unpack(chunk)
            print(rid, name.rstrip(b"\0").decode(), score)

    data = path.read_bytes()
    print("sha256:", hashlib.sha256(data).hexdigest()[:16], "| first bytes:", data[:4].hex())


if __name__ == "__main__":
    main()
