def encode(text: str) -> str:
    if not text:
        return ""

    encoded_parts: list[str] = []
    for ch in text:
        value = ord(ch)  
        for bit in range(7, -1, -1):
            b = "1" if ((value >> bit) & 1) == 1 else "0"
            encoded_parts.append(b * 3)

    return "".join(encoded_parts)


def decode(bits: str) -> str:
    if not bits:
        return ""

    # 1. Відновлюємо біти голосуванням більшості
    decoded_bits: list[str] = []
    for i in range(0, len(bits) - 2, 3):
        ones = bits[i : i + 3].count("1")
        decoded_bits.append("1" if ones >= 2 else "0")

    # 2. Збираємо біти у 8-бітні байти (ASCII)
    data = bytearray()
    for i in range(0, len(decoded_bits) - 7, 8):
        byte_val = int("".join(decoded_bits[i : i + 8]), 2)
        data.append(byte_val)

    return data.decode("ascii")


if __name__ == "__main__":
    sample = "hey"
    encoded = encode(sample)
    print("ENCODED:", encoded)
    print("DECODED:", decode(encoded))

    # Перевірка виправлення одиночних помилок у трійках
    corrupted = list(encoded)
    corrupted[0] = "1" if corrupted[0] == "0" else "0"
    print("DECODED WITH FLIP:", decode("".join(corrupted)))