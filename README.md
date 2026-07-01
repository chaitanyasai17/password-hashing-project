# 🔓 Password Cracking and Hashing Algorithms

An educational Python project exploring how password hashing works, why weak/unsalted
hashes are vulnerable, and how dictionary and brute-force attacks crack them.

Built as part of a Cybersecurity Internship project on Password Security.

> ⚠️ **Ethical Use Notice:** This project only attacks hashes it generates itself.
> It is strictly for learning. Never attempt to crack passwords or hashes you do not
> own or have explicit written permission to test.

---

## 📌 Objective

To understand hashing algorithms, salting, and cryptographic weaknesses by building a
small "leaked password database" simulation and then cracking it using classic
techniques — the same way real-world security researchers audit password strength.

## 🛠️ Tools & Technologies

- **Python 3** (`hashlib`, `itertools`)
- Concepts modeled after tools like **Hashcat** and **John the Ripper**

## 📂 Project Structure

```
password-hashing-project/
├── hash_generator.py      # Generates MD5/SHA1/SHA256 hashes, salted + unsalted
├── password_cracker.py    # Dictionary attack + brute-force attack demo
├── salting_demo.py        # Side-by-side salted vs unsalted comparison
├── wordlist.txt           # Sample dictionary of common weak passwords
└── README.md
```

## 🚀 Features

### 1. Hash Generator (`hash_generator.py`)
Simulates a "leaked" user database, hashing each password with:
- MD5 (weak, broken)
- SHA-1 (weak, broken)
- SHA-256 unsalted
- SHA-256 salted (unique salt per user)

Outputs to `hashed_passwords.json`.

### 2. Password Cracker (`password_cracker.py`)
- **Dictionary attack**: tries every word from `wordlist.txt` against each hash
- **Brute-force attack**: systematically tries every combination of lowercase
  letters + digits up to a given length
- Compares crack speed/success on unsalted vs. salted hashes
- Reports attempt counts and timing for each technique

### 3. Salting Demo (`salting_demo.py`)
Shows that three users with the *identical* password get *identical* hashes when
unsalted, but completely different hashes when salted — explaining why salting
defeats rainbow-table attacks.

## ⚙️ Installation & Usage

```bash
# Clone the repository
git clone https://github.com/<your-username>/password-hashing-project.git
cd password-hashing-project

# No external dependencies needed - uses Python standard library only
python3 hash_generator.py      # Step 1: generate sample hashed database
python3 password_cracker.py    # Step 2: run dictionary + brute-force attacks
python3 salting_demo.py        # Step 3: see salting in action
```

## 📊 Sample Output

```
--- DICTIONARY ATTACK on unsalted SHA-256 hashes ---
User 1: CRACKED -> 'password123' (3 attempts, 0.0000s)
User 2: CRACKED -> 'letmein' (4 attempts, 0.0000s)
User 4: NOT FOUND in wordlist (20 attempts, 0.0000s)

--- BRUTE-FORCE ATTACK demo on a short weak password ---
Result: CRACKED -> 'abcd' (49360 attempts, 0.0280s)
```

## 📖 What I Learned

- Why **MD5 and SHA-1 are considered broken** for password storage (fast, no salting
  by default, widely precomputed in rainbow tables)
- How **dictionary attacks** exploit human tendency to reuse common/weak passwords
- How **brute-force attacks** scale exponentially with password length — and why
  password length matters more than complexity rules
- Why **salting** is essential: it doesn't make individual weak passwords stronger,
  but it prevents attackers from cracking an entire database at once
- Why real-world systems use **slow, purpose-built hash functions** (bcrypt, scrypt,
  Argon2) instead of fast general-purpose hashes like SHA-256 for password storage

## 🔮 Future Improvements

- Add bcrypt/Argon2 comparison to show why "slow hashing" defeats brute force
- Add multiprocessing to speed up brute-force search
- Integrate with real wordlists (e.g., rockyou.txt) for larger-scale testing

## 👤 Author

Built as part of a Cybersecurity Internship at CodecTechnologies.
