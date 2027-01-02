"""Ukur pergeseran gambar, skala dan warna per setengah detik pada kanvas 1920 × 1080."""
import argparse
import csv
import subprocess

import cv2
import numpy as np


def bingkai(video, fps, w, h):
    cmd = [
        "ffmpeg", "-v", "error", "-i", video, "-an", "-vf",
        f"fps={fps},scale={w}:{h}:flags=area", "-f", "rawvideo", "-pix_fmt", "bgr24", "-",
    ]
    with subprocess.Popen(cmd, stdout=subprocess.PIPE) as p:
        size = w * h * 3
        while len(data := p.stdout.read(size)) == size:
            yield np.frombuffer(data, np.uint8).reshape(h, w, 3)
    if p.returncode or data:
        raise RuntimeError("FFmpeg gagal atau mengirim frame tidak lengkap")


def gerak(lama, kini):
    """Median titik lacak mencakup gerak lokal objek dan pergeseran seluruh gambar."""
    p = cv2.goodFeaturesToTrack(lama, 160, .01, 7)
    if p is None:
        return None
    q, status, _ = cv2.calcOpticalFlowPyrLK(lama, kini, p, None)
    ok = status[:, 0] == 1
    if ok.sum() <= 12:
        return None
    a, b = p[ok][:, 0], q[ok][:, 0]
    dx, dy = np.median(b - a, 0)
    bagian = (np.linalg.norm(b - a, axis=1) > .2).mean()
    ra, rb = (np.linalg.norm(v - np.median(v, 0), axis=1) for v in (a, b))
    skala = np.median((rb + 1) / (ra + 1))
    return float(dx), float(dy), float(skala), bagian


def warna(frame):
    h, s, v = cv2.split(cv2.cvtColor(frame, cv2.COLOR_BGR2HSV))
    krem = (h > 12) & (h < 36) & (s < 75) & (v > 225)
    putih = (s < 14) & (v > 245)
    return s.mean() / 255, v.mean() / 255, (krem | putih).mean()


def main(video, keluaran, fps=8, w=320, h=180):
    if fps < 2 or fps % 2:
        raise ValueError("Gunakan laju sampel genap positif")
    lama = None
    kumpul = []
    with open(keluaran, "w", newline="") as out:
        csv_out = csv.writer(out)
        csv_out.writerow("detik geser_x_px_s geser_y_px_s zum_persen_s beda_maks saturasi kecerahan krem bagian_bergerak pasangan_terlacak".split())
        for i, frame in enumerate(bingkai(video, fps, w, h)):
            kini = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
            beda = cv2.absdiff(kini, lama).mean() if lama is not None else 0.
            hasil = gerak(lama, kini) if lama is not None else None
            dx, dy, z, bagian = hasil or (0., 0., 1., 0.)
            kumpul.append((dx * 1920 / w * fps, dy * 1080 / h * fps, (z - 1) * fps * 100,
                           beda, *warna(frame), bagian, hasil is not None))
            lama = kini
            if len(kumpul) == fps // 2:
                a = np.array(kumpul)
                m = np.median(a, 0)
                csv_out.writerow([(i + 1) / fps - .5, *np.round(m[:3], 1),
                                  round(a[:, 3].max(), 1), *np.round(m[4:8], 3), int(a[:, 8].sum())])
                kumpul.clear()


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("video")
    parser.add_argument("keluaran")
    args = parser.parse_args()
    main(args.video, args.keluaran)
