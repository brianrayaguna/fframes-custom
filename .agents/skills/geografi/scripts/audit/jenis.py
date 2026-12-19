"""Measure glyphs in reviewed regions. Run from the original source frames."""

import csv
import sys
from pathlib import Path

import cv2 as c
import numpy as np

# source, frame, role, label, left,top,right,bottom, mask
areas = [
    (1, 180, "judul", "Nauru", 300, 620, 780, 790, "putih"),
    (1, 305, "ucapan", "presiden", 245, 508, 535, 575, "putih"),
    (1, 870, "angka", "gaji", 170, 666, 496, 770, "putih"),
    (1, 2190, "tahun", "dekade", 176, 65, 890, 310, "putih"),
    (2, 265, "tempat", "England", 720, 1035, 885, 1089, "putih"),
    (2, 265, "tempat", "Wales", 574, 1103, 724, 1149, "putih"),
    (2, 265, "tempat", "Scotland", 556, 639, 812, 758, "putih"),
    (2, 1375, "ucapan", "Wales-dua-baris", 206, 624, 654, 750, "putih"),
    (3, 420, "angka", "persen", 182, 500, 517, 654, "kuning"),
    (3, 1405, "judul", "Inland-Seas", 312, 877, 766, 956, "putih"),
    (3, 2355, "judul", "Great-Lakes", 153, 492, 906, 649, "putih"),
    (4, 755, "judul", "Holland", 304, 695, 790, 826, "putih"),
    (4, 150, "judul", "koreksi", 164, 735, 880, 814, "merah"),
    (4, 1540, "balon", "Holland", 496, 636, 675, 689, "gelap"),
    (4, 1540, "balon", "from", 534, 602, 652, 644, "gelap"),
    (4, 1540, "balon", "Dutch", 157, 580, 432, 650, "putih-balon"),
    (5, 725, "tahun", "1765", 315, 592, 401, 637, "kuning"),
    (5, 725, "tempat", "Port-Egmont", 95, 595, 319, 642, "putih"),
    (5, 2180, "ucapan", "baris-1", 293, 445, 860, 539, "putih"),
    (5, 2180, "ucapan", "baris-2", 293, 540, 607, 615, "putih"),
    (5, 2900, "angka", "99.8", 389, 346, 634, 455, "kuning"),
    (5, 2900, "angka", "simbol-persen", 627, 362, 741, 458, "putih"),
]


def measure(img, area):
    v, i, role, name, x, y, r, b, K = area
    roi = img[y:b, x:r]

    if K == "kuning":
        mask = c.inRange(roi, (0, 148, 170), (144, 255, 255))
    elif K == "merah":
        mask = c.inRange(roi, (142, 142, 210), (255, 255, 255))
    elif K == "putih-balon":
        # Separate the white letters from the pink highlight behind them.
        mask = c.inRange(roi, (225, 225, 225), (255, 255, 255))
    elif K == "gelap":
        mask = c.inRange(roi, (0, 0, 0), (125, 125, 125))
    else:
        mask = c.inRange(roi, (182, 182, 182), (255, 255, 255))
    n, labels, boxes, _ = c.connectedComponentsWithStats(mask)
    keep = (boxes[:, 4] > 20) & (boxes[:, 3] > 4)
    keep[0] = False
    mask = keep[labels].astype("uint8") * 255
    a, d, w, h = c.boundingRect(mask)
    if a == 0 or d == 0 or a + w == r - x or d + h == b - y:
        raise ValueError(f"Review crop or mask for {name} in video {v} frame {i}")
    inside = roi[c.erode(mask, None) > 0]
    if not inside.size:
        raise ValueError(f"No glyph core for {name} in video {v} frame {i}")
    color = "#%02X%02X%02X" % tuple(np.median(inside, axis=0).astype(int)[::-1])
    return [
        v,
        i,
        role,
        name,
        x + a,
        y + d,
        w,
        h,
        round(w / 10.8, 1),
        round(h / 19.2, 2),
        color,
    ], mask


def main(out, paths):
    rows = []
    for v, path in enumerate(paths, 1):
        cap = c.VideoCapture(path)
        for area in [a for a in areas if a[0] == v]:
            cap.set(c.CAP_PROP_POS_FRAMES, area[1])
            ok, im = cap.read()
            assert ok and cap.get(c.CAP_PROP_POS_FRAMES) == area[1] + 1
            rows.append(measure(im, area)[0])
        cap.release()
    with open(out / "huruf.csv", "w") as f:
        w = csv.writer(f, lineterminator="\n")
        w.writerow(
            "video frame peran sampel x y lebar tinggi lebar_pct tinggi_pct warna_inti".split()
        )
        w.writerows(rows)


if __name__ == "__main__":
    main(Path(sys.argv[1]), sys.argv[2:])
