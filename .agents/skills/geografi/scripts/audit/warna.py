"""Median sRGB of 21 by 21 native patches. Coordinates refer to their centers."""

import csv
import sys
from pathlib import Path

import cv2 as cv
import numpy as np

PATCHES = [
    (1, 180, 160, 540, "laut-dalam"),
    (1, 180, 538, 960, "daratan"),
    (1, 305, 927, 1441, "lantai"),
    (1, 305, 180, 360, "kayu"),
    (1, 870, 258, 660, "pendar-hijau"),
    (2, 265, 897, 1024, "Inggris"),
    (2, 265, 702, 759, "Skotlandia"),
    (2, 265, 640, 1084, "Wales"),
    (2, 265, 114, 877, "laut"),
    (3, 420, 144, 221, "kisi"),
    (3, 1495, 535, 633, "langit"),
    (3, 1495, 536, 932, "laut"),
    (3, 1495, 114, 1180, "masker-lensa"),
    (3, 1495, 540, 805, "horizon"),
    (4, 55, 243, 537, "laut-kiri"),
    (4, 55, 684, 512, "laut-kanan"),
    (4, 410, 352, 1606, "kertas"),
    (4, 1540, 270, 505, "balon-merah"),
    (4, 1540, 574, 555, "balon-putih"),
    (4, 1805, 770, 950, "arsir-biru"),
    (5, 115, 328, 400, "angkasa"),
    (5, 1010, 741, 787, "peta-lama"),
    (5, 1435, 397, 780, "papan"),
    (5, 2180, 360, 945, "bendera-biru"),
    (5, 2180, 367, 878, "bendera-putih"),
    (5, 2180, 265, 625, "laut"),
]


def main(out, paths):
    with open(out / "warna.csv", "w") as file:
        w = csv.writer(file, lineterminator="\n")
        w.writerow(["video", "frame", "x", "y", "bidang", "hex_median", "simpangan_y"])
        for v, path in enumerate(paths, 1):
            cap = cv.VideoCapture(path)
            last = None
            for vid, f, x, y, desc in PATCHES:
                if vid != v:
                    continue
                if last != f:
                    cap.set(cv.CAP_PROP_POS_FRAMES, f)
                    ok, img = cap.read()
                    assert ok and cap.get(cv.CAP_PROP_POS_FRAMES) == f + 1
                    last = f
                crop = img[y - 10 : y + 11, x - 10 : x + 11]
                rgb = np.median(crop, axis=(0, 1))[::-1].astype(int)
                w.writerow(
                    [
                        v,
                        f,
                        x,
                        y,
                        desc,
                        "#%02X%02X%02X" % tuple(rgb),
                        round(cv.cvtColor(crop, cv.COLOR_BGR2GRAY).std(), 1),
                    ]
                )
            cap.release()


if __name__ == "__main__":
    main(Path(sys.argv[1]), sys.argv[2:])
