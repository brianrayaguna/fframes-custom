"""Bandingkan dua wilayah pilihan penata gambar pada bingkai 16:9."""
import argparse
import csv
from pathlib import Path
import subprocess
import sys

import cv2
import numpy as np


def bingkai(video, detik):
    # Kotak ditandai di pratinjau 384 x 216. Ukur pada dua kali resolusi itu.
    data = subprocess.check_output([
        "ffmpeg", "-v", "error", "-ss", str(detik), "-i", str(video), "-frames:v", "1",
        "-vf", "scale=768:432:flags=area", "-pix_fmt", "rgb24", "-f", "rawvideo", "-",
    ])
    if len(data) != 768 * 432 * 3:
        raise ValueError(f"Tidak ada gambar pada {detik} detik di {video}")
    rgb = np.frombuffer(data, np.uint8).reshape(432, 768, 3)
    return rgb @ np.array([.2126, .7152, .0722], np.float32)


def ukur(y, x, atas, w, h):
    """Median luma, rentang P90 dikurangi P10 dan rerata selisih absolut dari pengaburan."""
    if min(x, atas) < 0 or min(w, h) <= 0 or x+w > 384 or atas+h > 216:
        raise ValueError("Kotak di luar bingkai 384 × 216")
    kotak = np.s_[2*atas:2*(atas+h), 2*x:2*(x+w)]
    rendah, tengah, tinggi = np.percentile(y[kotak], [10, 50, 90])
    detail = np.abs(y - cv2.GaussianBlur(y, (0, 0), 1.5))
    return [round(float(v), 2) for v in (tengah, tinggi-rendah, detail[kotak].mean())]


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("daftar", type=Path, help="CSV berisi kolom film sampai h")
    p.add_argument("folder", type=Path, help="folder dengan FILM.mp4")
    args = p.parse_args()
    kolom = "film detik fokus sekitar x1 y1 x2 y2 w h".split()
    hasil = csv.writer(sys.stdout, lineterminator="\n")
    hasil.writerow(kolom + [f"{m}_{i}" for i in (1, 2) for m in ("median", "rentang", "detail")])
    with args.daftar.open(encoding="utf-8") as f:
        for r in csv.DictReader(f):
            y = bingkai(args.folder / (r["film"] + ".mp4"), float(r["detik"]))
            nilai = [r[k] for k in kolom]
            for i in ("1", "2"):
                nilai.extend(ukur(y, int(r["x"+i]), int(r["y"+i]), int(r["w"]), int(r["h"])))
            hasil.writerow(nilai)


if __name__ == "__main__":
    main()
