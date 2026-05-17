import hashlib


def sha256_hash(message):

    if isinstance(message, str):
        message = message.encode()

    return hashlib.sha256(message).hexdigest()