from sha256_module import sha256_hash


def verify_data(original, received):

    print("\n========== VERIFICATION RESULT ==========")

    original_hash = sha256_hash(original)
    received_hash = sha256_hash(received)

    print("\nOriginal Hash :", original_hash)
    print("Received Hash :", received_hash)

    if original_hash == received_hash:

        print("\nData Integrity Maintained")

    else:

        print("\nWarning: Data Has Been Modified")