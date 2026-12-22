import hashlib


def crack(target_hash: str) -> str | None:
    target = target_hash.strip().lower()
    for i in range(100_000):
        pin = str(i).zfill(5)
        hash_value = hashlib.md5(pin.encode("ascii")).hexdigest()
        if hash_value == target:
            return pin
    return None