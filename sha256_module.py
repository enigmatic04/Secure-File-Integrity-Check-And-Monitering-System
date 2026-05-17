import hashlib

def sha256_hash(message):
    return hashlib.sha256(message.encode()).hexdigest()