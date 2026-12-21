FREQUENCY = {
    "A": 8.08, "B": 1.67, "C": 3.18, "D": 3.99,
    "E": 12.56, "F": 2.17, "G": 1.80, "H": 5.27,
    "I": 7.24, "J": 0.14, "K": 0.63, "L": 4.04,
    "M": 2.60, "N": 7.38, "O": 7.47, "P": 1.91,
    "Q": 0.09, "R": 6.42, "S": 6.59, "T": 9.15,
    "U": 2.79, "V": 1.00, "W": 1.89, "X": 0.21,
    "Y": 1.65, "Z": 0.07,
}

ALPHABET = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"


def apply_shift(text: str, shift: int) -> str:
    result = []
    for ch in text:
        upper = ch.upper()
        if upper in ALPHABET:
            new_idx = (ALPHABET.index(upper) - shift) % 26
            decoded = ALPHABET[new_idx]
            result.append(decoded.lower() if ch.islower() else decoded)
        else:
            result.append(ch)
    return "".join(result)


def chi_squared(text: str) -> float:
    counts = {letter: 0 for letter in ALPHABET}
    total = 0

    for ch in text.upper():
        if ch in counts:
            counts[ch] += 1
            total += 1

    if total == 0:
        return float("inf")

    score = 0.0
    for letter in ALPHABET:
        observed = (counts[letter] / total) * 100.0
        expected = FREQUENCY[letter]
        score += ((observed - expected) ** 2) / expected
    return score


def decrypt(message: str) -> str:
    best_shift = 0
    best_score = float("inf")

    for shift in range(26):
        candidate = apply_shift(message, shift)
        score = chi_squared(candidate)
        if score < best_score:
            best_score = score
            best_shift = shift

    return apply_shift(message, best_shift)


def main() -> None:
    message = input()
    print(decrypt(message))


if __name__ == "__main__":
    main()