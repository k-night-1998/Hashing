This project demonstratesa 3 basic cryptography concepts --
1 - SHA-256 Hashing
2 - Caesar Cipher Encryption/Decrytpion
3 - Digital signatures with OpenSSL

Run:

python hash_cipher_signature.py

Follow the menu prompts.


### SHA-256 Hashing
The program can generate SHA-256 hashes for:
- User-entered strings
- Files

### Caesar Cipher
The program can:
- Encrypt text
- Decrypt text

A user-specified shift value is used.

### Digital Signatures (OpenSSL)

Generate a private key:

openssl genrsa -out private.pem 2048

Generate a public key:

openssl rsa -in private.pem -pubout -out public.pem

Sign a file:

openssl dgst -sha256 -sign private.pem -out signature.bin message.txt

Verify a signature:

openssl dgst -sha256 -verify public.pem -signature signature.bin message.txt

Expected output:

Verified OK

## Files

- hash_cipher_signature.py
- README.md