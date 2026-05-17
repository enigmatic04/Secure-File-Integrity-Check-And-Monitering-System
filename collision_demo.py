from sha1_core import sha1
from sha256_module import sha256_hash

def collision_demo():

    print("\n========== COLLISION DEMONSTRATION ==========")

    msg1 = input("\nEnter First Message  : ")
    msg2 = input("Enter Second Message : ")

    sha1_hash1 = sha1(msg1)
    sha1_hash2 = sha1(msg2)

    sha256_hash1 = sha256_hash(msg1)
    sha256_hash2 = sha256_hash(msg2)

    print("\n========== SHA-1 ==========")

    print("\nHash 1 :", sha1_hash1)
    print("Hash 2 :", sha1_hash2)

    print("\nFirst 2 Characters Comparison:")

    if sha1_hash1[:2] == sha1_hash2[:2]:
        print("⚠ Partial SHA-1 Collision Found")
    else:
        print(" No Partial SHA-1 Collision")

    print("\n========== SHA-256 ==========")

    print("\nHash 1 :", sha256_hash1)
    print("Hash 2 :", sha256_hash2)

    print("\nFirst 2 Characters Comparison:")

    if sha256_hash1[:2] == sha256_hash2[:2]:
        print("⚠ Partial SHA-256 Collision Found")
    else:
        print(" No Partial SHA-256 Collision")