"""
Password Cracker (Educational)
-----------------------------------------
Demonstrates two classic password-cracking techniques against hashes we
generated ourselves (hash_generator.py). This is for learning how weak
hashing/passwords are broken - NEVER use these techniques against systems
or accounts you don't own or have explicit permission to test.

Techniques:
1. Dictionary Attack - tries every word in a wordlist
2. Brute-Force Attack - tries every combination up to a given length
3. Salted-hash cracking - shows why salting makes attacks dramatically slower
"""

import hashlib
import itertools
import json
import string
import time


def hash_matches(candidate: str, target_hash: str, algo: str, salt: str = "") -> bool:
    if algo == "md5":
        return hashlib.md5(candidate.encode()).hexdigest() == target_hash
    elif algo == "sha1":
        return hashlib.sha1(candidate.encode()).hexdigest() == target_hash
    elif algo == "sha256":
        return hashlib.sha256(candidate.encode()).hexdigest() == target_hash
    elif algo == "sha256_salted":
        return hashlib.sha256((salt + candidate).encode()).hexdigest() == target_hash
    return False


def dictionary_attack(target_hash: str, algo: str, wordlist_path: str, salt: str = ""):
    """Try every word in the wordlist against the target hash."""
    start = time.time()
    attempts = 0
    with open(wordlist_path, "r") as f:
        for line in f:
            word = line.strip()
            attempts += 1
            if hash_matches(word, target_hash, algo, salt):
                elapsed = time.time() - start
                return word, attempts, elapsed
    elapsed = time.time() - start
    return None, attempts, elapsed


def brute_force_attack(target_hash: str, algo: str, max_length: int = 4, salt: str = ""):
    """Try every combination of lowercase letters + digits up to max_length."""
    charset = string.ascii_lowercase + string.digits
    start = time.time()
    attempts = 0

    for length in range(1, max_length + 1):
        for combo in itertools.product(charset, repeat=length):
            candidate = "".join(combo)
            attempts += 1
            if hash_matches(candidate, target_hash, algo, salt):
                elapsed = time.time() - start
                return candidate, attempts, elapsed
    elapsed = time.time() - start
    return None, attempts, elapsed


def run_demo():
    print("=" * 65)
    print("PASSWORD CRACKING DEMO (Educational - own generated data only)")
    print("=" * 65)

    with open("hashed_passwords.json", "r") as f:
        database = json.load(f)

    print("\n--- DICTIONARY ATTACK on unsalted SHA-256 hashes ---")
    for record in database:
        target = record["sha256_unsalted"]
        result, attempts, elapsed = dictionary_attack(target, "sha256", "wordlist.txt")
        status = f"CRACKED -> '{result}'" if result else "NOT FOUND in wordlist"
        print(f"User {record['user_id']}: {status} "
              f"({attempts} attempts, {elapsed:.4f}s)")

    print("\n--- DICTIONARY ATTACK on SALTED SHA-256 hashes ---")
    print("(Each hash needs its own salt-aware attempt - this is why per-user")
    print(" salts defeat precomputed rainbow tables.)")
    for record in database:
        target = record["sha256_salted"]
        salt = record["salt"]
        result, attempts, elapsed = dictionary_attack(
            target, "sha256_salted", "wordlist.txt", salt
        )
        status = f"CRACKED -> '{result}'" if result else "NOT FOUND in wordlist"
        print(f"User {record['user_id']}: {status} "
              f"({attempts} attempts, {elapsed:.4f}s)")

    print("\n--- BRUTE-FORCE ATTACK demo on a short weak password ---")
    weak_password = "abcd"
    weak_hash = hashlib.sha256(weak_password.encode()).hexdigest()
    print(f"Target hash (for password '****', unknown to attacker): {weak_hash}")
    result, attempts, elapsed = brute_force_attack(weak_hash, "sha256", max_length=4)
    status = f"CRACKED -> '{result}'" if result else "NOT FOUND"
    print(f"Result: {status} ({attempts} attempts, {elapsed:.4f}s)")

    print("\n" + "=" * 65)
    print("KEY TAKEAWAY:")
    print("- Unsalted hashes of common passwords fall almost instantly to")
    print("  dictionary attacks.")
    print("- Salting doesn't stop weak passwords from being guessed, but it")
    print("  DOES stop attackers from cracking many accounts at once using")
    print("  precomputed rainbow tables.")
    print("- Brute force works but scales exponentially - a 4-char password")
    print("  falls in seconds, but each extra character multiplies the search")
    print("  space by ~36x. This is why long, random passwords matter, and")
    print("  why real systems use slow hash functions like bcrypt/Argon2.")
    print("=" * 65)


if __name__ == "__main__":
    run_demo()
