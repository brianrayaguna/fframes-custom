"""Ukur lima rentang pada salinan 1280 x 640, 60 fps. Hanya membaca video masukan."""
import argparse
import csv
import hashlib
from pathlib import Path

import cv2
import numpy as np

SUM = "fa341ab27ac51f7db818b458d67aca7ddead24373b7c03952d6a2188cb98cfa5"


def rentang(mask):
    d = np.diff(np.r_[False, mask, False].astype(int))
    return list(zip(np.flatnonzero(d == 1), np.flatnonzero(d == -1)))


def abu(im):
    return cv2.cvtColor(im, cv2.COLOR_BGR2GRAY)


def tertawa(im):
    g = abu(im)
    q = g[:330, 637:644].mean(1)
    putih = rentang(q > 229)
    akhir, dagu = [(a, b) for a, b in putih if a > 41 and b - a > 3][1]
    awal = [b for a, b in rentang(q[:akhir] < 75) if b - a >= 9][-1]
    rambut, atas = next((a, b) for a, b in putih if 35 < a < 157 and b - a > 12)
    tepi = [(a, b) for a, b in rentang(g[178, 437:844] < 102) if b - a >= 5]
    lebar = tepi[-1][1] - tepi[0][0]
    return [awal, akhir, akhir - awal, dagu, atas, atas - rambut, lebar]


def lidah(im):
    b, g, r = cv2.split(im[188:297, 416:551].astype(float))
    yy, xx = np.where((r - g > 49) & (r > b + 55) & (r > 132) & (g < 202))
    y = 188 + int(yy.min())
    x = round(416 + xx[yy < yy.min() + 14].mean(), 1)
    q = abu(im)[y + 19]
    def tengah(a, b):
        p, s = max(rentang(q[a:b] < 121), key=lambda t: t[1] - t[0])
        return a + (p + s - 1) / 2
    kiri, kanan = tengah(421, 455), tengah(510, 543)
    return [x, y, len(xx), round(416 + xx.mean(), 1), kiri, kanan, round(x - (kiri + kanan) / 2, 2)]


def podium(im):
    g = abu(im)
    q = g[:340, 679:682].mean(1)
    a, b = next((a, b) for a, b in rentang(q < 122) if 238 < a < 302 and b - a > 14)
    def atas(roi):
        return int(np.where(roi < 122)[0].min() + 185)
    return [atas(g[185:287, 593:619]), a, b, atas(g[185:284, 748:770])]


def tepi(im):
    g = abu(im)
    x = cv2.Sobel(g, cv2.CV_32F, 1, 0)
    y = cv2.Sobel(g, cv2.CV_32F, 0, 1)
    return round((cv2.magnitude(x, y) > 400).mean() * 100, 3)


def aula(im):
    return [tepi(im[145:412, 180:635]), tepi(im[136:474, 911:1240])]


def pasar(im):
    return [tepi(im[65:301, 55:461]), tepi(im[80:272, 802:1068])]


def banding(rows):
    h = np.array([int(row[4]) for row in rows[4:]])
    t = np.arange(len(h))
    def dua(geser):
        kelas = (t + geser) // 7 % 2
        return np.array([np.median(h[:40][kelas[:40] == k]) for k in range(2)])[kelas]
    dasar = min(map(dua, range(14)), key=lambda y: np.abs(y[:40] - h[:40]).mean())
    titik = [0, 5, 10, 15, 20, 25, 26, 31, 40]
    tinggi = [*h[titik[:-1]], h[0]]
    lengkung = np.interp(t % 40, titik, tinggi)
    for row in rows[:4]:
        row.extend(["luar", "", ""])
    for i, row in enumerate(rows[4:]):
        bagian = "kalibrasi" if i < 40 else "uji" if i < 160 else "luar"
        row.extend([bagian, int(dasar[i]), round(float(lengkung[i]), 6)])
    for nama, pred in (("dua pose", dasar), ("delapan titik", lengkung)):
        galat = abs(pred[40:160] - h[40:160])
        print(nama, "MAE", galat.mean(), "maks", galat.max())


def ukur(video, folder):
    with video.open("rb") as src:
        digest = hashlib.sha256()
        for data in iter(lambda: src.read(1 << 20), b""):
            digest.update(data)
    if digest.hexdigest() != SUM:
        raise ValueError("Salinan berbeda. Periksa versi sumber dan koordinat pengukuran.")
    v = cv2.VideoCapture(str(video))
    if not v.isOpened() or v.get(cv2.CAP_PROP_FPS) != 60:
        raise ValueError("Video 60 fps tidak terbaca.")
    folder.mkdir(parents=True, exist_ok=True)
    fokus = "tepi_kiri_persen tepi_kanan_persen"
    for a, b, fungsi, kolom in [
        (892, 1183, aula, fokus),
        (1184, 1406, podium, "y_tinta_atas_kiri y_atas_kumis y_bawah_kumis y_tinta_atas_kanan"),
        (19881, 20032, lidah, "ujung_x ujung_y area_piksel pusat_x bibir_kiri_x bibir_kanan_x selisih_x"),
        (20036, 20160, pasar, fokus),
        (66658, 66851, tertawa, "y_bawah_kumis y_akhir_mulut tinggi_px y_janggut y_atas_kumis jarak_rambut_kumis lebar_y178 bagian model_dua_px model_delapan_px"),
    ]:
        rows = []
        v.set(cv2.CAP_PROP_POS_FRAMES, a)
        for i in range(a, b + 1):
            ok, im = v.read()
            if not ok or int(v.get(cv2.CAP_PROP_POS_FRAMES)) != i + 1:
                raise ValueError(f"Frame {i} gagal dibaca")
            waktu = f"{i//3600:02}:{i//60%60:02}:{i%60:02}"
            rows.append([i, waktu, *fungsi(im)])
        if fungsi == tertawa:
            banding(rows)
        with (folder / (fungsi.__name__ + ".csv")).open("w", newline="") as out:
            w = csv.writer(out, lineterminator="\n")
            w.writerow(["frame", "mm_ss_ff", *kolom.split()])
            w.writerows(rows)
        print(fungsi.__name__, len(rows))
    v.release()


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("video", type=Path)
    parser.add_argument("folder", type=Path)
    args = parser.parse_args()
    ukur(args.video, args.folder)
