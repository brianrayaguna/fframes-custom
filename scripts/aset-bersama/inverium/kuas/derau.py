"""Buat derau berulang untuk rembes.sksl dan penyatu.sksl di folder media."""
import argparse
from pathlib import Path

import cv2
import numpy as np


def tekstur(benih):
    rng = np.random.default_rng(benih)
    # Ukuran sesuai modulus kedua shader. Bungkus interpolasi di tepi ubin.
    y, x = np.indices((1024, 1024), dtype=np.float32)

    def lapisan(ukuran):
        grid = rng.random((ukuran, ukuran), dtype=np.float32)
        return cv2.remap(grid, x * (ukuran / 1024), y * (ukuran / 1024),
                         cv2.INTER_CUBIC, borderMode=cv2.BORDER_WRAP)

    kasar = 0.7 * lapisan(13) + 0.3 * lapisan(37)
    serat = 0.6 * lapisan(96) + 0.4 * lapisan(263)
    butir = rng.random(x.shape, dtype=np.float32)
    bgr = np.stack([butir, serat, kasar], axis=-1)
    return np.rint(np.clip(bgr, 0, 1) * 255).astype(np.uint8)


def tulis(tujuan, benih):
    if not cv2.imwrite(str(tujuan), tekstur(benih)):
        raise OSError(tujuan)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("folder", type=Path)
    parser.add_argument("--benih", type=int, required=True)
    args = parser.parse_args()
    args.folder.mkdir(parents=True, exist_ok=True)
    tulis(args.folder / "derau.png", args.benih)
