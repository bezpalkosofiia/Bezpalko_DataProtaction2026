import sys

operation = input().strip()
pseudo_random_number = int(input().strip())
rotors = [input().strip() for _ in range(3)]
message = input().strip()

alphabet = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"
result = ""

if operation == "ENCODE":
    # 1. Зсув Цезаря зі зростаючим кроком
    for i, ch in enumerate(message):
        index = alphabet.index(ch)
        new_index = (index + pseudo_random_number + i) % 26
        result += alphabet[new_index]

    # 2. Пряме проходження через 3 ротори
    for rotor in rotors:
        result = "".join(rotor[alphabet.index(ch)] for ch in result)

elif operation == "DECODE":
    result = message

    # 1. Зворотне проходження через ротори
    for rotor in reversed(rotors):
        result = "".join(alphabet[rotor.index(ch)] for ch in result)

    # 2. Зворотний зсув Цезаря
    decoded = []
    for i, ch in enumerate(result):
        index = alphabet.index(ch)
        new_index = (index - pseudo_random_number - i) % 26
        decoded.append(alphabet[new_index])
    result = "".join(decoded)

print(result)