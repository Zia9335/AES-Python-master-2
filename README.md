# AES Python Demos

Educational AES-128 implementation in pure Python, plus demonstration scripts for:

- single-block encryption and decryption validation,
- multi-block text encryption with PKCS#7 padding,
- image red-channel encryption,
- a Double AES meet-in-the-middle attack demo.

This repository is for learning and experimentation, not production cryptography.

## What This Project Contains

### Core AES Implementation

- `aes.py`
    - Implements AES-128 with:
        - key expansion,
        - SubBytes / ShiftRows / MixColumns / AddRoundKey,
        - inverse operations for decryption.
    - Operates on 128-bit integer blocks.
    - Uses a 128-bit integer key.

### Demo and Test Scripts

- `test.py`
    - Unit tests for known AES test vectors.
    - Confirms encryption and decryption correctness for one standard example.

- `test2.py`
    - Demonstrates encrypting and decrypting a longer text message.
    - Uses PKCS#7 padding and processes data block-by-block.

- `test3.py`
    - Loads `R.jpg`, extracts RGB data, and encrypts the red channel bytes.
    - Writes encrypted output into:
        - `encrypted_image_hex.txt` (hex per 16-byte block),
        - `encrypted_image_bits.txt` (bitstring per 16-byte block).

- `test4.py`
    - Demonstrates Double AES:
        - C = E(K2, E(K1, P))
    - Demonstrates a meet-in-the-middle attack in a reduced demo key space.

### Data / Output Files

- `R.jpg`: input image used by image demo.
- `encrypted_image_hex.txt`: encrypted blocks in hex format.
- `encrypted_image_bits.txt`: encrypted blocks in binary format.
- `encrypted_red.jpg`: generated file artifact in this workspace.

## Requirements

- Python 3.8+
- Pillow (only required for image demo in `test3.py`)

Install dependencies:

```bash
pip install pillow
```

## How To Run

Run from the project root.

1) Run unit tests:

```bash
python test.py
```

2) Run text encryption/decryption demo:

```bash
python test2.py
```

3) Run image red-channel encryption demo:

```bash
python test3.py
```

4) Run Double AES + MITM demo:

```bash
python test4.py
```

## Implementation Notes

- Block handling:
    - AES works on 16-byte blocks.
    - Scripts that process variable-length input use PKCS#7 padding.

- Key format:
    - The AES class accepts integer keys.
    - For AES-128, keys are expected to fit in 128 bits.

- Data conversion:
    - Scripts convert 16-byte chunks to integers with big-endian byte order,
    - then pass integers to the AES class,
    - and convert decrypted integers back to bytes.

## Security Warning

This repository is educational.

Do not use this code directly in production systems because:

- it is a low-level teaching implementation,
- it does not provide authenticated encryption modes (such as GCM),
- there is no hardened key management,
- side-channel resistance is not addressed.

For real applications, use maintained cryptographic libraries such as PyCA cryptography.

## Suggested Future Improvements

- Add AES-192 and AES-256 support.
- Add block cipher modes (CBC, CTR, GCM) with safe APIs.
- Add more test vectors and edge-case tests.
- Add a command-line interface for encrypt/decrypt operations.
- Add deterministic examples and reproducible benchmark scripts.

## License and Attribution

The AES implementation is based on work by Bo Zhu (2012), released under the MIT License terms included in this repository source headers.

Please keep original copyright and permission notices when redistributing.

## Publishing On GitHub (Quick Checklist)

1. Verify local files:
     - Keep source and docs.
     - Remove temporary files you do not want public.
2. Confirm no secrets are present (keys, tokens, credentials).
3. Commit and push:

```bash
git add .
git commit -m "Add complete project README"
git branch -M main
git remote add origin <your-repo-url>
git push -u origin main
```

4. In your repository settings, add topics like: `aes`, `cryptography`, `python`, `education`.

