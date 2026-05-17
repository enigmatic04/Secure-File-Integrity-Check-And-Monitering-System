# main.py

import time

from sha1_core import sha1
from sha256_module import sha256_hash
from verification import verify_data
from file_handler import read_file
from collision_demo import collision_demo

print("\n========== SECURE HASHING SYSTEM ==========")

print("\n1. Text Message Verification")
print("2. File Verification")

choice = input("\nEnter your choice: ")

# =====================================================
# TEXT MESSAGE OPTION
# =====================================================

if choice == "1":

    message = input("\nEnter Message: ")

    print("\n========== GENERATED HASHES ==========")

    sha1_value = sha1(message)
    sha256_value = sha256_hash(message)

    print("\nSHA-1   :", sha1_value)
    print("SHA-256 :", sha256_value)

    print("\n========== PERFORMANCE ANALYSIS ==========")

    large_message = message * 1000

    start = time.time()
    sha1(large_message)
    end = time.time()

    print("\nSHA-1 Time   :", end - start, "seconds")

    start = time.time()
    sha256_hash(large_message)
    end = time.time()

    print("SHA-256 Time :", end - start, "seconds")

    print("\n========== AVALANCHE EFFECT ==========")

    modified_message = message + "!"

    print("\nOriginal Message :", message)
    print("Modified Message :", modified_message)

    print("\nOriginal SHA-1 :", sha1(message))
    print("Modified SHA-1 :", sha1(modified_message))

    print("\nOriginal SHA-256 :", sha256_hash(message))
    print("Modified SHA-256 :", sha256_hash(modified_message))

    print("\n========== VERIFICATION ==========")

    modify = input(
        "\nModify message before verification? (yes/no): "
    )

    if modify.lower() == "yes":
        received_message = message + "x"
    else:
        received_message = message

    verify_data(message, received_message)

# =====================================================
# FILE VERIFICATION OPTION
# =====================================================

elif choice == "2":

    filename = input("\nEnter file name: ")

    file_data = read_file(filename)

    if file_data:

        print("\n========== FILE HASHES ==========")

        print("\nSHA-1   :", sha1(file_data))
        print("SHA-256 :", sha256_hash(file_data))

        print("\n========== PERFORMANCE ANALYSIS ==========")

        start = time.time()
        sha1(file_data)
        end = time.time()

        print("\nSHA-1 Time   :", end - start, "seconds")

        start = time.time()
        sha256_hash(file_data)
        end = time.time()

        print("SHA-256 Time :", end - start, "seconds")

        print("\n========== FILE VERIFICATION ==========")

        modify = input(
            "\nSimulate file modification? (yes/no): "
        )

        if modify.lower() == "yes":
            modified_data = file_data + "HACKED"
        else:
            modified_data = file_data

        verify_data(file_data, modified_data)

else:

    print("\n Invalid Choice")

print("\n========== COLLISION ANALYSIS ==========")

collision_choice = input(
    "\nDo you want collision analysis? (yes/no): "
)

if collision_choice.lower() == "yes":

    collision_demo()

else:

    print("\nCollision analysis skipped")


print("\n========== PROJECT COMPLETED ==========")