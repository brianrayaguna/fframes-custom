"""Ukur kepadatan gambar: bagian rata, tepi kuat, jenuh dan sebaran terang.

python3 ukur_gaya.py gambar.png film.mp4@145.5 ... > hasil.csv
Semua masukan disamakan ke 1920 × 1080 supaya butir dan tepi dapat dibandingkan."""
import csv
import subprocess
import sys

import cv2
import numpy as np

from serat import _oklab

TAJUK = ["sumber", "rata_persen", "tepi_persen", "jenuh", "terang_p5", "terang_p50", "terang_p95"]


def ambil(sumber):
    film, _, detik = sumber.rpartition("@")
    if not film:
        im = cv2.imread(sumber)
    else:
        o = subprocess.run(["ffmpeg", "-v", "error", "-ss", detik, "-i", film, "-frames:v", "1", "-f", "image2pipe", "-c:v", "png", "-"], capture_output=True, check=True).stdout
        im = cv2.imdecode(np.frombuffer(o, np.uint8), 1) if o else None
    if im is None:
        raise SystemExit(f"Tidak ada gambar: {sumber}")
    return im


def ukur(im):
    """Rata: rerata gradien 9 × 9 di bawah 1,2. Tepi: gradien di atas 12. Terang memakai L OKLab."""
    im = cv2.resize(im, (1920, 1080), interpolation=cv2.INTER_AREA)
    g = cv2.cvtColor(im, cv2.COLOR_BGR2GRAY).astype(np.float32)
    m = np.hypot(cv2.Sobel(g, cv2.CV_32F, 1, 0), cv2.Sobel(g, cv2.CV_32F, 0, 1)) / 8
    jenuh = cv2.cvtColor(im, cv2.COLOR_BGR2HSV)[..., 1].mean() / 255
    terang = _oklab(im.reshape(-1, 3)[::97, ::-1] / 255.)[:, 0]
    return [(cv2.blur(m, (9, 9)) < 1.2).mean() * 100, (m > 12).mean() * 100, jenuh, *np.percentile(terang, (5, 50, 95))]


if __name__ == "__main__":
    if len(sys.argv) < 2:
        sys.exit(__doc__)
    w = csv.writer(sys.stdout, lineterminator="\n")
    w.writerow(TAJUK)
    for s in sys.argv[1:]:
        w.writerow([s.rsplit("/", 1)[-1], *(f"{x:.2f}" for x in ukur(ambil(s)))])
