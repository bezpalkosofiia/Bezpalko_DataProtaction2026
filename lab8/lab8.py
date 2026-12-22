import math
import sys


def discrete_log_bsgs(g: int, h: int, q: int) -> int:
    h %= q
    g %= q

    if h == 1:
        return 0

    m = math.isqrt(q - 1) + 1

    baby_steps: dict[int, int] = {}
    cur = h
    inv_g = pow(g, -1, q)

    for j in range(m):
        if cur not in baby_steps:
            baby_steps[cur] = j
        cur = (cur * inv_g) % q

    factor = pow(g, m, q)
    giant = 1

    for i in range(m + 1):
        if giant in baby_steps:
            x = i * m + baby_steps[giant]
            if pow(g, x, q) == h:
                return x
        giant = (giant * factor) % q

    raise ValueError("Discrete logarithm not found")


def solve() -> None:
    data = sys.stdin.read().strip().split()
    if len(data) < 3:
        return
    g, h, q = map(int, data[:3])
    print(discrete_log_bsgs(g, h, q))


if __name__ == "__main__":
    solve()