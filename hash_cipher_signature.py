"""
Security Toolkit
Author: Kaleb Nightenhelser

Features:
1. Generate SHA-256 hashes for strings
2. Generate SHA-256 hashes for files
3. Encrypt text using a Caesar cipher
4. Decrypt text using a Caesar cipher

Digital Signature Demonstration:
See README.md for OpenSSL commands used to generate keys,
sign files, and verify signatures.
"""

import hashlib
import os


# ==========================
# SHA-256 HASH FUNCTIONS
# ==========================

def hash_string(text):
    """
    Returns the SHA-256 hash of a string.
    """
    return hashlib.sha256(text.encode("utf-8")).hexdigest()


def hash_file(filename):
    """
    Returns the SHA-256 hash of a file.
    """
    sha256 = hashlib.sha256()

    with open(filename, "rb") as file:
        while True:
            chunk = file.read(4096)
            if not chunk:
                break
            sha256.update(chunk)

    return sha256.hexdigest()


# ==========================
# CAESAR CIPHER FUNCTIONS
# ==========================

def encrypt(text, shift):
    """
    Encrypt text using a Caesar cipher.
    """
    result = ""

    for char in text:
        if char.isalpha():

            if char.isupper():
                start = ord('A')
            else:
                start = ord('a')

            result += chr((ord(char) - start + shift) % 26 + start)

        else:
            result += char

    return result


def decrypt(text, shift):
    """
    Decrypt text encrypted with a Caesar cipher.
    """
    return encrypt(text, -shift)


# ==========================
# MENU FUNCTIONS
# ==========================

def hash_string_menu():
    text = input("\nEnter text to hash: ")

    print("\nSHA-256 Hash:")
    print(hash_string(text))


def hash_file_menu():
    filename = input("\nEnter filename: ")

    if not os.path.exists(filename):
        print("\nError: File not found.")
        return

    print("\nSHA-256 Hash:")
    print(hash_file(filename))


def encrypt_menu():
    text = input("\nEnter plaintext: ")
    shift = int(input("Enter shift value: "))

    encrypted = encrypt(text, shift)

    print("\nEncrypted Text:")
    print(encrypted)


def decrypt_menu():
    text = input("\nEnter ciphertext: ")
    shift = int(input("Enter shift value: "))

    decrypted = decrypt(text, shift)

    print("\nDecrypted Text:")
    print(decrypted)


# ==========================
# MAIN PROGRAM
# ==========================

def main():

    while True:

        print("\n===================================")
        print("         SECURITY TOOLKIT")
        print("===================================")
        print("1. SHA-256 Hash a String")
        print("2. SHA-256 Hash a File")
        print("3. Encrypt Text (Caesar Cipher)")
        print("4. Decrypt Text (Caesar Cipher)")
        print("5. Exit")

        choice = input("\nSelect an option: ")

        if choice == "1":
            hash_string_menu()

        elif choice == "2":
            hash_file_menu()

        elif choice == "3":
            encrypt_menu()

        elif choice == "4":
            decrypt_menu()

        elif choice == "5":
            print("\nExiting Security Toolkit...")
            break

        else:
            print("\nInvalid option. Please try again.")


if __name__ == "__main__":
    main()