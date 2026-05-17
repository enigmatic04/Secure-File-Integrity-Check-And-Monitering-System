# verification.py

from sha1_core import sha1
from sha256_module import sha256_hash

def verify_data(original, received):

    print("\n========== VERIFICATION ==========")

    sha1_original = sha1(original)
    sha1_received = sha1(received)

    sha256_original = sha256_hash(original)
    sha256_received = sha256_hash(received)

    print("\n--- SHA-1 ---")

    print("Original :", sha1_original)
    print("Received :", sha1_received)

    if sha1_original == sha1_received:
        print(" SHA-1 : Data Integrity Maintained")
    else:
        print(" SHA-1 : Data Modified!!")

    print("\n--- SHA-256 ---")

    print("Original :", sha256_original)
    print("Received :", sha256_received)

    if sha256_original == sha256_received:
        print(" SHA-256 : Data Integrity Maintained")
    else:
        print(" SHA-256 : Data Modified")