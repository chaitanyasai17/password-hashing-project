"""
Hash Generator
-----------------------------------------
Generates password hashes using MD5, SHA-1, and SHA-256, with and without
salting, so we can later demonstrate how salting defeats precomputed
(rainbow table / dictionary) attacks.

NOTE: MD5 and SHA-1 are considered cryptographically broken/weak for
security purposes and are included here ONLY to demonstrate why they are
weak and easy to crack. Real systems should use bcrypt, scrypt, or Argon2.
"""

import hashlib
import os
import json


def md5_hash(password: str) -> str:
    return hashlib.md5(password.encode()).hexdigest()


def sha1_hash(password: str) -> str:
    return hashlib.sha1(password.encode()).hexdigest()


def sha256_hash(password: str) -> str:
    return hashlib.sha256(password.encode()).hexdigest()


def generate_salt(length: int = 16) -> str:
    return os.urandom(length).hex()


def salted_sha256_hash(password: str, salt: str) -> str:
    """Salt + hash a password. Salt is prepended before hashing."""
    return hashlib.sha256((salt + password).encode()).hexdigest()


def generate_sample_database(passwords, output_file="hashed_passwords.json"):
    """
    Simulate a small 'leaked' password database with different hashing
    strategies, so we can compare how crackable each one is.
    """
    database = []
    for i, pwd in enumerate(passwords):
        salt = generate_salt()
        database.append({
            "user_id": i + 1,
            "plaintext_for_demo_only": pwd,   # only stored here for demo verification
            "md5": md5_hash(pwd),
            "sha1": sha1_hash(pwd),
            "sha256_unsalted": sha256_hash(pwd),
            "sha256_salted": salted_sha256_hash(pwd, salt),
            "salt": salt,
        })

    with open(output_file, "w") as f:
        json.dump(database, f, indent=2)

    print(f"[OK] Generated {len(database)} sample hashed records -> {output_file}")
    return database


if __name__ == "__main__":
    sample_passwords = [
        "password123",
        "letmein",
        "admin2024",
        "Tr0ub4dor&3",
        "qwerty",
    ]
    generate_sample_database(sample_passwords)
