import csv
import sys

import av
import numpy as np

# Video, awal, akhir eksklusif, wilayah x0 y0 x1 y1, ambang, pengukuran.
TRACKS = [
    (1, 626, 641, (395, 875, 620, 1050), 220, "putih_px"),
    (2, 350, 363, (180, 600, 840, 1210), 225, "putih_px"),
    (3, 1431, 1444, (523, 0, 557, 1920), 165, "tepi_atas_y"),
    (4, 31, 53, (0, 1500, 1080, 1640), 225, "tepi_kiri_x"),
    (5, 2130, 2147, (350, 620, 760, 760), 210, "putih_px"),
]


def track(number, start, end, box, threshold, kind):
    x0, y0, x1, y1 = box
    with av.open(sys.argv[number]) as source:
        source.seek(start * av.time_base // 30)
        for frame in source.decode(video=0):
            n = round(frame.time * 30)
            if n < start:
                continue
            if n >= end:
                return
            rgb = frame.to_ndarray(format="rgb24")[y0:y1, x0:x1]
            if kind == "tepi_atas_y":
                blue = (rgb[:, :, 2] > threshold) & (rgb[:, :, 0] < 185)
                value = y0 + np.where(blue)[0].min()
            else:
                white = rgb.min(axis=2) > threshold
                if kind == "tepi_kiri_x":
                    value = x0 + np.where(white)[1].min()
                else:
                    value = white.sum()
            yield number, n, f"{frame.time:.6f}", kind, value


if __name__ == "__main__":
    if len(sys.argv) != 6:
        sys.exit("python detail.py 1.mp4 2.mp4 3.mp4 4.mp4 5.mp4 > detail.csv")
    writer = csv.writer(sys.stdout, lineterminator="\n")
    writer.writerow(["video", "frame", "detik", "ukuran", "nilai"])
    for spec in TRACKS:
        writer.writerows(track(*spec))
