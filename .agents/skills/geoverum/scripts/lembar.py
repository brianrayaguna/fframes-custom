"""Susun frame bernomor menjadi satu gambar untuk diperiksa mata.

Pakai: python lembar.py VIDEO HASIL.jpg AWAL AKHIR [LANGKAH] [KOLOM]
AKHIR tidak ikut. Nomor frame dimulai dari F0.
"""

import sys

import cv2
import numpy as np


def main(video, out, start, end, step=1, columns=12):
    start, end, step, columns = int(start), int(end), int(step), int(columns)
    cap = cv2.VideoCapture(video)
    cap.set(cv2.CAP_PROP_POS_FRAMES, start)
    tiles = []
    for i in range(start, end):
        ok, img = cap.read()
        if not ok:
            break
        if (i - start) % step:
            continue
        img = cv2.resize(img, (200, 356), interpolation=cv2.INTER_AREA)
        cv2.rectangle(img, (0, 0), (62, 20), (0, 0, 0), -1)
        cv2.putText(img, f"F{i}", (3, 15), cv2.FONT_HERSHEY_SIMPLEX, 0.5, (255, 255, 255), 1, cv2.LINE_AA)
        tiles.append(cv2.copyMakeBorder(img, 0, 4, 0, 4, cv2.BORDER_CONSTANT))
    if not tiles:
        raise SystemExit("Tidak ada frame pada rentang itu")
    tiles += [np.zeros_like(tiles[0])] * (-len(tiles) % columns)
    rows = [np.hstack(tiles[k : k + columns]) for k in range(0, len(tiles), columns)]
    cv2.imwrite(out, np.vstack(rows))


if __name__ == "__main__":
    if len(sys.argv) < 5:
        raise SystemExit(__doc__)
    main(*sys.argv[1:])
