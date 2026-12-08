# XTEA Cipher

XTEA (eXtended Tiny Encryption Algorithm) is a 64-bit block cipher with a 128-bit key, designed for small devices. This folder holds the notebook from the "Dynamic XTEA" session and a cleaned-up, tested module built from it.

> For learning only. Use a reviewed library and an authenticated cipher such as AES-GCM or ChaCha20-Poly1305 (for example from the `cryptography` package) for real data.

```
python xtea_cipher.py "Hello123SecretMessage"
```

```
plaintext : b'Hello123SecretMessage'
sealed    : 000000201ac7483c9465dfb94e7ad4df0e8c3c64...  (shortened; the IV is random, so this changes every run)
opened    : b'Hello123SecretMessage'
tampered  : authentication failed: data was modified or the key is wrong
```

The sealed format is: rounds (4 bytes) | IV (8) | ciphertext | HMAC-SHA256 tag (32).

## What the module does

| Function | Purpose |
| --- | --- |
| `encrypt_block`, `decrypt_block` | One 8-byte block, configurable rounds (32 is standard) |
| `pkcs7_pad`, `pkcs7_unpad` | Padding that can always be removed unambiguously |
| `cbc_encrypt`, `cbc_decrypt` | CBC mode with a random IV, so equal blocks do not produce equal ciphertext |
| `seal`, `open_sealed` | Encrypt-then-MAC with HMAC-SHA256; the tag is checked in constant time before decrypting |

Checking the MAC before unpadding is what defeats the padding-oracle attack described in the notebook: modified data is rejected before the padding is ever examined.

## Fixes to the notebook code

- The reference implementation did not wrap the round `sum` at 32 bits, so results drifted from standard XTEA. The module matches the published test vectors.
- `asx_em_decrypt` failed for any message whose length plus the 4-byte hash was not a multiple of 8: zero padding was added after the hash, so the hash check read the wrong bytes. The original output in the notebook shows this ("Hash verification failed" for `Hello123SecretMessage`). PKCS#7 padding fixes it.
- The adaptive-rounds example encrypted only the first 8 bytes of longer input and ignored its `key` parameter. It now processes every block with the key it is given.

The notebook also uses third-party packages (`xtea`, `pycryptodome`, `psutil`); install them in Colab with the `!pip` cells it contains.

```
pytest test_xtea.py
```
