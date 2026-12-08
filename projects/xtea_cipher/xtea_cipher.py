"""XTEA block cipher with padding, CBC mode and an integrity check.

A cleaned-up, tested version of the code in dynamic_xtea.ipynb (from the
"Dynamic XTEA" session). For learning only: real systems should use a vetted
library and an authenticated cipher such as AES-GCM or ChaCha20-Poly1305.

    python xtea_cipher.py "Hello123SecretMessage"
"""

from __future__ import annotations

import hashlib
import hmac
import os
import struct
import sys

BLOCK_SIZE = 8
DELTA = 0x9E3779B9
MASK = 0xFFFFFFFF


def _key_words(key: bytes) -> tuple[int, int, int, int]:
    if len(key) != 16:
        raise ValueError("XTEA keys are exactly 16 bytes")
    return struct.unpack(">4L", key)


def encrypt_block(block: bytes, key: bytes, rounds: int = 32) -> bytes:
    k = _key_words(key)
    v0, v1 = struct.unpack(">2L", block)
    total = 0
    for _ in range(rounds):
        v0 = (v0 + ((((v1 << 4) ^ (v1 >> 5)) + v1) ^ (total + k[total & 3]))) & MASK
        total = (total + DELTA) & MASK
        v1 = (v1 + ((((v0 << 4) ^ (v0 >> 5)) + v0) ^ (total + k[(total >> 11) & 3]))) & MASK
    return struct.pack(">2L", v0, v1)


def decrypt_block(block: bytes, key: bytes, rounds: int = 32) -> bytes:
    k = _key_words(key)
    v0, v1 = struct.unpack(">2L", block)
    total = (DELTA * rounds) & MASK
    for _ in range(rounds):
        v1 = (v1 - ((((v0 << 4) ^ (v0 >> 5)) + v0) ^ (total + k[(total >> 11) & 3]))) & MASK
        total = (total - DELTA) & MASK
        v0 = (v0 - ((((v1 << 4) ^ (v1 >> 5)) + v1) ^ (total + k[total & 3]))) & MASK
    return struct.pack(">2L", v0, v1)


def pkcs7_pad(data: bytes, size: int = BLOCK_SIZE) -> bytes:
    n = size - len(data) % size
    return data + bytes([n]) * n


def pkcs7_unpad(data: bytes, size: int = BLOCK_SIZE) -> bytes:
    if not data or len(data) % size:
        raise ValueError("invalid padded length")
    n = data[-1]
    if not 1 <= n <= size or data[-n:] != bytes([n]) * n:
        raise ValueError("invalid padding")
    return data[:-n]


def _xor(a: bytes, b: bytes) -> bytes:
    return bytes(x ^ y for x, y in zip(a, b))


def _blocks(data: bytes):
    return (data[i : i + BLOCK_SIZE] for i in range(0, len(data), BLOCK_SIZE))


def cbc_encrypt(plaintext: bytes, key: bytes, iv: bytes, rounds: int = 32) -> bytes:
    out, prev = [], iv
    for block in _blocks(pkcs7_pad(plaintext)):
        prev = encrypt_block(_xor(block, prev), key, rounds)
        out.append(prev)
    return b"".join(out)


def cbc_decrypt(ciphertext: bytes, key: bytes, iv: bytes, rounds: int = 32) -> bytes:
    if len(ciphertext) % BLOCK_SIZE:
        raise ValueError("ciphertext length is not a multiple of the block size")
    out, prev = [], iv
    for block in _blocks(ciphertext):
        out.append(_xor(decrypt_block(block, key, rounds), prev))
        prev = block
    return pkcs7_unpad(b"".join(out))


def _subkeys(key: bytes) -> tuple[bytes, bytes]:
    """Separate keys for encryption and authentication, derived from one secret."""
    enc = hashlib.sha256(b"enc" + key).digest()[:16]
    mac = hashlib.sha256(b"mac" + key).digest()
    return enc, mac


def seal(plaintext: bytes, key: bytes, rounds: int = 32) -> bytes:
    """Encrypt-then-MAC. Output: rounds (4) | IV (8) | ciphertext | HMAC-SHA256 tag (32)."""
    enc_key, mac_key = _subkeys(key)
    iv = os.urandom(BLOCK_SIZE)
    body = struct.pack(">L", rounds) + iv + cbc_encrypt(plaintext, enc_key, iv, rounds)
    return body + hmac.new(mac_key, body, hashlib.sha256).digest()


def open_sealed(data: bytes, key: bytes) -> bytes:
    if len(data) < 4 + BLOCK_SIZE + BLOCK_SIZE + 32:
        raise ValueError("message too short")
    enc_key, mac_key = _subkeys(key)
    body, tag = data[:-32], data[-32:]
    # Check the tag before decrypting, in constant time: this is what stops
    # padding-oracle attacks, because tampered data never reaches the unpadding step.
    if not hmac.compare_digest(tag, hmac.new(mac_key, body, hashlib.sha256).digest()):
        raise ValueError("authentication failed: data was modified or the key is wrong")
    (rounds,) = struct.unpack(">L", body[:4])
    iv, ciphertext = body[4 : 4 + BLOCK_SIZE], body[4 + BLOCK_SIZE :]
    return cbc_decrypt(ciphertext, enc_key, iv, rounds)


def main(argv: list[str]) -> None:
    message = (argv[1] if len(argv) > 1 else "Hello123SecretMessage").encode()
    key = b"1234567890abcdef"
    sealed = seal(message, key)
    print("plaintext :", message)
    print("sealed    :", sealed.hex())
    print("opened    :", open_sealed(sealed, key))
    tampered = bytearray(sealed)
    tampered[15] ^= 1
    try:
        open_sealed(bytes(tampered), key)
    except ValueError as exc:
        print("tampered  :", exc)


if __name__ == "__main__":
    main(sys.argv)
