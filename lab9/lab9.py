
import os
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes


def encrypt_aes_ctr(plaintext: bytes, key: bytes, nonce: bytes | None = None) -> tuple[bytes, bytes]:
    """Шифрує дані за допомогою AES-CTR. Повертає (nonce, ciphertext)."""
    if len(key) not in (16, 24, 32):
        raise ValueError("Ключ AES має бути 16, 24 або 32 байти (AES-128/192/256).")

    if nonce is None:
        nonce = os.urandom(16)  # 128-бітний початковий лічильник/nonce

    cipher = Cipher(algorithms.AES(key), modes.CTR(nonce))
    encryptor = cipher.encryptor()
    ciphertext = encryptor.update(plaintext) + encryptor.finalize()
    return nonce, ciphertext


def decrypt_aes_ctr(ciphertext: bytes, key: bytes, nonce: bytes) -> bytes:
    """Розшифровує дані за допомогою AES-CTR."""
    cipher = Cipher(algorithms.AES(key), modes.CTR(nonce))
    decryptor = cipher.decryptor()
    return decryptor.update(ciphertext) + decryptor.finalize()


if __name__ == "__main__":
    # Для демонстрації беремо фіксовані ключ і nonce; у проді генеруємо випадково
    key = bytes.fromhex(
        "9fbdc64fadc1f39d5e537fbb92968510"
        "9fbdc64fadc1f39d5e537fbb92968510"
    )  # 32 байти (AES-256)
    nonce = bytes.fromhex("d7c9c5af7fd1e89e83be8c9aac7ed000")  # 16 байтів

    message = "Hello, AES in CTR mode!".encode("utf-8")
    used_nonce, ciphertext = encrypt_aes_ctr(message, key, nonce)
    decrypted = decrypt_aes_ctr(ciphertext, key, used_nonce)

    print("Nonce (hex):", used_nonce.hex())
    print("Ciphertext (hex):", ciphertext.hex())
    print("Decrypted:", decrypted.decode("utf-8"))