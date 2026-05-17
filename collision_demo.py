from sha256_module import sha256_hash


def collision_demo():

    print("\n========== COLLISION DEMONSTRATION ==========")

    msg1 = input("\nEnter First Message  : ")
    msg2 = input("Enter Second Message : ")

    hash1 = sha256_hash(msg1)
    hash2 = sha256_hash(msg2)

    print("\nHash 1 :", hash1)
    print("Hash 2 :", hash2)

    print("\nChecking first 2 characters...")

    if hash1[:2] == hash2[:2]:

        print("\nPartial Collision Found")

    else:

        print("\nNo Partial Collision Found")