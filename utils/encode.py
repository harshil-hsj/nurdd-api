import hashlib

def sha256_encode(text: str) -> str:
    """
    Converts a string to SHA-256 encoded hex string
    """
    return hashlib.sha256(text.encode("utf-8")).hexdigest()

print(sha256_encode("123456"))