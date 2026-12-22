import sys

message1 = input().strip()
message2 = input().strip()
message3 = input().strip()

m1 = bytes.fromhex(message1)
m2 = bytes.fromhex(message2)
m3 = bytes.fromhex(message3)

if not (len(m1) == len(m2) == len(m3)):
    raise ValueError("Перехоплені повідомлення мають різну довжину")

plain_bytes = bytes(b1 ^ b2 ^ b3 for b1, b2, b3 in zip(m1, m2, m3))
sys.stdout.write(plain_bytes.decode("ascii") + "\n")