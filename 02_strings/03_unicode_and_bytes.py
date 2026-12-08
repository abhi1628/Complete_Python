"""str holds Unicode code points; bytes holds raw 8-bit values."""

import unicodedata


def main() -> None:
    s = "café ☕"
    print(len(s), [hex(ord(c)) for c in s])
    print(chr(0x1F40D), "\N{SNAKE}", "\u00e9")

    # Encoding turns str into bytes, decoding goes back
    encoded = s.encode("utf-8")
    print(encoded, len(encoded), "bytes")
    print(encoded.decode("utf-8") == s)

    # Bad bytes: choose an error handler
    raw = b"caf\xe9"  # latin-1, not valid UTF-8
    print(raw.decode("utf-8", errors="replace"), raw.decode("latin-1"))

    # Normalisation: the same text can have different code points
    composed = "é"
    decomposed = "e\u0301"
    print(composed == decomposed, unicodedata.normalize("NFC", decomposed) == composed)

    # bytes and bytearray
    b = bytes([72, 105])
    ba = bytearray(b"hello")
    ba[0] = ord("j")
    print(b, ba, b.hex(), bytes.fromhex("4869"))


if __name__ == "__main__":
    main()
