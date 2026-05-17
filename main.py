import time

from sha256_module import sha256_hash
from verification import verify_data
from file_handler import read_file
from collision_demo import collision_demo
from risk_analysis import risk_level
from avalanche import bit_difference

print("\n========== SECURE HASH MONITORING SYSTEM ==========")

print("\n1. Verify Text Message")
print("2. Verify File")

choice = input("\nChoose an option: ")

# Text verification section
if choice == "1":

    message = input("\nEnter Message: ")

    print("\n========== GENERATED HASH ==========")

    hash_value = sha256_hash(message)

    print("\nSHA-256 :", hash_value)

    print("\n========== PERFORMANCE CHECK ==========")

    large_message = message * 1000

    start = time.time()
    sha256_hash(large_message)
    end = time.time()

    print("\nSHA-256 Execution Time :", end - start, "seconds")

    print("\n========== AVALANCHE EFFECT ==========")

    modified_message = message + "!"

    original_hash = sha256_hash(message)
    modified_hash = sha256_hash(modified_message)

    print("\nOriginal Hash :", original_hash)
    print("Modified Hash :", modified_hash)

    difference = bit_difference(original_hash, modified_hash)

    print("\nHash Difference :", difference, "%")

    print("\n========== RISK ANALYSIS ==========")

    print("Risk Level :", risk_level(difference))

    print("\n========== INTEGRITY VERIFICATION ==========")

    modify = input(
        "\nSimulate message tampering? (yes/no): "
    )

    if modify.lower() == "yes":
        received_message = message + "x"
    else:
        received_message = message

    verify_data(message, received_message)

# File verification section
elif choice == "2":

    filename = input("\nEnter file name: ")

    file_data = read_file(filename)

    if file_data:

        print("\n========== FILE HASH ==========")

        print("\nSHA-256 :", sha256_hash(file_data))

        print("\n========== PERFORMANCE CHECK ==========")

        start = time.time()
        sha256_hash(file_data)
        end = time.time()

        print("\nSHA-256 Execution Time :", end - start, "seconds")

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

    print("\nInvalid Choice")

print("\n========== COLLISION ANALYSIS ==========")

collision_choice = input(
    "\nDo you want collision analysis? (yes/no): "
)

if collision_choice.lower() == "yes":

    collision_demo()

else:

    print("\nCollision analysis skipped")

print("\n========== SYSTEM CHECK COMPLETE ==========")