# Cryptography & Network Security — M.Sc. Cyber Security Part 1

Clean Python implementations, unit lecture notes, question bank, and practical PDF for **Cryptography & Network Security** (*B. K. Birla College of Arts, Science & Commerce (Autonomous), Kalyan*).

## Algorithms Included (`algorithms/`)

| File | Category | Dependency | Summary |
|---|---|---|---|
| [`substitution_cipher.py`](algorithms/substitution_cipher.py) | Classical Cipher | Stdlib | Caesar/shift substitution encrypt & decrypt preserving case |
| [`caesar_cryptanalysis.py`](algorithms/caesar_cryptanalysis.py) | Cryptanalysis | Stdlib | Brute-forces all 26 shift keys on ciphertext |
| [`transposition_cipher.py`](algorithms/transposition_cipher.py) | Classical Cipher | Stdlib | Columnar matrix transposition encrypt & decrypt |
| [`blowfish_algorithm.py`](algorithms/blowfish_algorithm.py) | Symmetric Block | `pycryptodome` | Blowfish encryption/decryption with random 16-byte key |
| [`md5_algorithm.py`](algorithms/md5_algorithm.py) | Hash Function | Stdlib | Computes MD5 digest for user input |
| [`sha1_algorithm.py`](algorithms/sha1_algorithm.py) | Hash Function | Stdlib | Computes SHA-1 digest using `hashlib` |

## Notes & Practical Documents (`notes/`, `practicals/`)
- [`notes/unit-02-notes.pdf`](notes/unit-02-notes.pdf) — Unit II: Symmetric Key Cryptography (16p)
- [`notes/unit-04-notes.pdf`](notes/unit-04-notes.pdf) — Unit IV: Hash Functions & Integrity (20p)
- [`notes/cryptography-network-security-qb.pdf`](notes/cryptography-network-security-qb.pdf) — Question Bank (2p)
- [`practicals/crypto-practicals.pdf`](practicals/crypto-practicals.pdf) — Practical Code Sheet (6p)

## How to Run

```bash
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
- **Blowfish (ECB mode)** is legacy/pattern-leaking — use **AES-256-GCM** or **ChaCha20-Poly1305** in production.
- **MD5** and **SHA-1** are broken against collision attacks — use **SHA-256 / SHA-3** or **Argon2id / bcrypt**.
