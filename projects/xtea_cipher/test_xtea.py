import os

import pytest
from xtea_cipher import (
    cbc_decrypt,
    cbc_encrypt,
    decrypt_block,
    encrypt_block,
    open_sealed,
    pkcs7_pad,
    pkcs7_unpad,
    seal,
)

# Published XTEA test vectors (32 rounds, big-endian words)
VECTORS = [
    ("000102030405060708090a0b0c0d0e0f", "4142434445464748", "497df3d072612cb5"),
    ("00000000000000000000000000000000", "4142434445464748", "a0390589f8b8efa5"),
    ("00000000000000000000000000000000", "0000000000000000", "dee9d4d8f7131ed9"),
]


@pytest.mark.parametrize(("key", "plain", "cipher"), VECTORS)
def test_known_vectors(key, plain, cipher):
    key, plain = bytes.fromhex(key), bytes.fromhex(plain)
    assert encrypt_block(plain, key).hex() == cipher
    assert decrypt_block(bytes.fromhex(cipher), key) == plain


@pytest.mark.parametrize("rounds", [8, 16, 64])
def test_block_round_trip_any_rounds(rounds):
    key, block = os.urandom(16), os.urandom(8)
    assert decrypt_block(encrypt_block(block, key, rounds), key, rounds) == block


def test_wrong_key_length():
    with pytest.raises(ValueError, match="16 bytes"):
        encrypt_block(b"12345678", b"short")


@pytest.mark.parametrize("length", range(0, 20))
def test_padding_round_trip(length):
    data = os.urandom(length)
    padded = pkcs7_pad(data)
    assert len(padded) % 8 == 0 and len(padded) > len(data)
    assert pkcs7_unpad(padded) == data


@pytest.mark.parametrize("bad", [b"", b"1234567", b"1234567\x00", b"1234567\x09", b"123456\x01\x02"])
def test_invalid_padding(bad):
    with pytest.raises(ValueError):
        pkcs7_unpad(bad)


@pytest.mark.parametrize("message", [b"", b"Hello123", b"Hello123SecretMessage", os.urandom(1000)])
def test_cbc_round_trip(message):
    key, iv = os.urandom(16), os.urandom(8)
    assert cbc_decrypt(cbc_encrypt(message, key, iv), key, iv) == message


def test_cbc_hides_repeated_blocks():
    key, iv = os.urandom(16), os.urandom(8)
    ct = cbc_encrypt(b"A" * 16, key, iv)
    assert ct[:8] != ct[8:16]


@pytest.mark.parametrize("length", [0, 7, 8, 21, 100])
def test_seal_round_trip(length):
    message, key = os.urandom(length), os.urandom(16)
    assert open_sealed(seal(message, key), key) == message


def test_seal_is_randomised():
    key = os.urandom(16)
    assert seal(b"same", key) != seal(b"same", key)


def test_tampering_detected():
    key = os.urandom(16)
    sealed = bytearray(seal(b"transfer 100 to tony", key))
    sealed[14] ^= 0x01
    with pytest.raises(ValueError, match="authentication failed"):
        open_sealed(bytes(sealed), key)


def test_wrong_key_detected():
    sealed = seal(b"secret", b"k" * 16)
    with pytest.raises(ValueError, match="authentication failed"):
        open_sealed(sealed, b"x" * 16)


def test_notebook_bug_is_fixed():
    """The notebook's ASX-EM scheme failed for a 21-byte message: zero padding was
    appended after the hash, so the hash check read the wrong bytes."""
    message = b"Hello123SecretMessage"
    assert len(message) == 21
    assert open_sealed(seal(message, b"1234567890abcdef"), b"1234567890abcdef") == message
