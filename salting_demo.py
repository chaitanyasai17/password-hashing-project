"""
Salting Demo
-----------------------------------------
Shows, side by side, why the SAME password produces the SAME hash without
a salt (making rainbow-table attacks possible), but a DIFFERENT hash for
every user when a unique salt is used.
"""

import hashlib
import os


def unsalted_hash(password: str) -> str:
    return hashlib.sha256(password.encode()).hexdigest()


def salted_hash(password: str, salt: str) -> str:
    return hashlib.sha256((salt + password).encode()).hexdigest()


def demo():
    password = "password123"

    print("=" * 60)
    print("SALTING DEMO")
    print("=" * 60)
    print(f"\nThree different users all pick the same password: '{password}'\n")

    print("--- WITHOUT salting ---")
    for user in ["Alice", "Bob", "Carol"]:
        h = unsalted_hash(password)
        print(f"{user}: {h}")
    print("\n>> Notice: all three hashes are IDENTICAL.")
    print(">> An attacker who cracks one hash instantly knows all matching accounts,")
    print(">> and can precompute a rainbow table of common passwords once and reuse")
    print(">> it against every leaked database in the world.")

    print("\n--- WITH salting ---")
    for user in ["Alice", "Bob", "Carol"]:
        salt = os.urandom(8).hex()
        h = salted_hash(password, salt)
        print(f"{user}: salt={salt}  hash={h}")
    print("\n>> Notice: all three hashes are now COMPLETELY DIFFERENT, even though")
    print(">> the underlying password is identical. An attacker must now crack")
    print(">> each hash individually - rainbow tables become useless.")


if __name__ == "__main__":
    demo()
