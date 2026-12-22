def _reserved_mask(size: int = 21) -> set[tuple[int, int]]:
    reserved: set[tuple[int, int]] = set()

    finder_origins = [(0, 0), (0, size - 7), (size - 7, 0)]
    for r0, c0 in finder_origins:
        for r in range(r0 - 1, r0 + 8):
            for c in range(c0 - 1, c0 + 8):
                if 0 <= r < size and 0 <= c < size:
                    reserved.add((r, c))

    for i in range(size):
        reserved.add((6, i))
        reserved.add((i, 6))

    for i in range(9):
        reserved.add((8, i))
        reserved.add((i, 8))
    for i in range(size - 8, size):
        reserved.add((8, i))
        reserved.add((i, 8))

    reserved.add((size - 8, 8))
    return reserved


def scanner(qrcode) -> str:
    size = len(qrcode)
    reserved = _reserved_mask(size)

    bits: list[str] = []
    up = True
    col = size - 1

    while col > 0:
        if col == 6:  
            col -= 1
            continue

        rows = range(size - 1, -1, -1) if up else range(size)
        for row in rows:
            for c in (col, col - 1):
                if c < 0 or (row, c) in reserved:
                    continue
                bit = int(qrcode[row][c])
                if (row + c) % 2 == 0:  # маска 0
                    bit ^= 1
                bits.append(str(bit))

        up = not up
        col -= 2

    bitstream = "".join(bits)
 
    length = int(bitstream[4:12], 2)

    data_bytes = bytearray()
    for i in range(length):
        start = 12 + i * 8
        data_bytes.append(int(bitstream[start:start + 8], 2))

    return data_bytes.decode("ascii")