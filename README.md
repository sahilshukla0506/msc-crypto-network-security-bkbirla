# Cryptography & Network Security — M.Sc. Cyber Security Part 1

Clean Python implementations of classical ciphers, symmetric block encryption, cryptanalysis, and cryptographic hash functions for **Cryptography & Network Security** (*B. K. Birla College of Arts, Science & Commerce (Autonomous), Kalyan*).

## Algorithms Included (`algorithms/`)

| File | Category | Dependency | Summary |
|---|---|---|---|
| [`substitution_cipher.py`](algorithms/substitution_cipher.py) | Classical Cipher | Stdlib | Caesar/shift substitution encrypt & decrypt preserving case |
| [`caesar_cryptanalysis.py`](algorithms/caesar_cryptanalysis.py) | Cryptanalysis | Stdlib | Brute-forces all 26 shift keys on ciphertext |
| [`transposition_cipher.py`](algorithms/transposition_cipher.py) | Classical Cipher | Stdlib | Columnar matrix transposition encrypt & decrypt |
| [`blowfish_algorithm.py`](algorithms/blowfish_algorithm.py) | Symmetric Block | `pycryptodome` | Blowfish encryption/decryption with random 16-byte key |
| [`md5_algorithm.py`](algorithms/md5_algorithm.py) | Hash Function | Stdlib | Computes MD5 digest for user input |
| [`sha1_algorithm.py`](algorithms/sha1_algorithm.py) | Hash Function | Stdlib | Computes SHA-1 digest using `hashlib` |

## How to Run

```bash
# Stdlib scripts
python3 algorithms/caesar_cryptanalysis.py
python3 algorithms/substitution_cipher.py
python3 algorithms/transposition_cipher.py
python3 algorithms/md5_algorithm.py
python3 algorithms/sha1_algorithm.py

# Blowfish (requires pycryptodome)
pip install pycryptodome
python3 algorithms/blowfish_algorithm.py
```

## Educational Security Notes
- **Blowfish (ECB mode)** is used here strictly to demonstrate block cipher APIs — ECB leaks plaintext patterns, and Blowfish's 64-bit block size is legacy (SWEET32). Use **AES-256-GCM** or **ChaCha20-Poly1305** in production.
- **MD5** and **SHA-1** are broken against collision attacks. Use **SHA-256 / SHA-3** for integrity verification and **Argon2id / bcrypt** for passwords.
- Classical ciphers (Caesar, simple transposition) provide no real security today and are studied for historical & cryptanalysis fundamentals.
