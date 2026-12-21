import numpy as np
from PIL import Image


def lfsr_stream(seed: int, n_bits: int = 16, taps=(16, 14, 13, 11)):
    """Максимально-періодичний LFSR (Фібоначчі), повертає генератор псевдовипадкових чисел."""
    state = seed & ((1 << n_bits) - 1)
    if state == 0:
        state = 0xACE1  # LFSR не може бути нульовим
    mask = (1 << n_bits) - 1
    while True:
        # Обчислюємо біт зворотного зв'язку (1-based taps -> 0-based зсув)
        fb = 0
        for t in taps:
            fb ^= (state >> (t - 1)) & 1
        state = ((state << 1) | fb) & mask
        yield state


def split_blocks(arr: np.ndarray, rows: int, cols: int):
    h, w = arr.shape[:2]
    bh, bw = h // rows, w // cols
    cropped = arr[: bh * rows, : bw * cols]
    blocks = []
    for r in range(rows):
        for c in range(cols):
            blocks.append(cropped[r * bh : (r + 1) * bh, c * bw : (c + 1) * bw].copy())
    return blocks, bh, bw


def merge_blocks(blocks, rows: int, cols: int, bh: int, bw: int):
    channels = blocks[0].shape[2] if blocks[0].ndim == 3 else 1
    out = np.zeros((rows * bh, cols * bw, channels), dtype=blocks[0].dtype) if channels > 1 else np.zeros((rows * bh, cols * bw), dtype=blocks[0].dtype)
    for idx, blk in enumerate(blocks):
        r, c = divmod(idx, cols)
        out[r * bh : (r + 1) * bh, c * bw : (c + 1) * bw] = blk
    return out


def encrypt_image(img_path: str, out_path: str, seed: int, rows: int = 12, cols: int = 16):
    arr = np.array(Image.open(img_path).convert("RGB"))
    blocks, bh, bw = split_blocks(arr, rows, cols)
    n = len(blocks)

    rng = lfsr_stream(seed)
    # Детермінований Fisher-Yates на базі LFSR (гарантує бієкцію)
    perm = list(range(n))
    for i in range(n - 1, 0, -1):
        j = next(rng) % (i + 1)
        perm[i], perm[j] = perm[j], perm[i]

    scrambled_blocks = [blocks[perm[i]] for i in range(n)]
    out_arr = merge_blocks(scrambled_blocks, rows, cols, bh, bw)
    Image.fromarray(out_arr).save(out_path)
    return perm


def decrypt_image(enc_path: str, out_path: str, seed: int, rows: int = 12, cols: int = 16):
    arr = np.array(Image.open(enc_path).convert("RGB"))
    blocks, bh, bw = split_blocks(arr, rows, cols)
    n = len(blocks)

    rng = lfsr_stream(seed)
    perm = list(range(n))
    for i in range(n - 1, 0, -1):
        j = next(rng) % (i + 1)
        perm[i], perm[j] = perm[j], perm[i]

    # Зворотна перестановка
    inv_perm = [0] * n
    for i, p in enumerate(perm):
        inv_perm[p] = i

    restored_blocks = [blocks[inv_perm[i]] for i in range(n)]
    out_arr = merge_blocks(restored_blocks, rows, cols, bh, bw)
    Image.fromarray(out_arr).save(out_path)


if __name__ == "__main__":
    seed = 44257
    encrypt_image("frame_01.png", "frame_01_enc.png", seed=seed, rows=12, cols=16)
    decrypt_image("frame_01_enc.png", "frame_01_dec.png", seed=seed, rows=12, cols=16)