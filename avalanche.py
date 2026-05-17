def bit_difference(hash1, hash2):

    b1 = bin(int(hash1, 16))[2:].zfill(len(hash1) * 4)
    b2 = bin(int(hash2, 16))[2:].zfill(len(hash2) * 4)

    diff = sum(bit1 != bit2 for bit1, bit2 in zip(b1, b2))

    return round((diff / len(b1)) * 100, 2)