"""Susun frame bernomor menjadi satu gambar untuk diperiksa mata.

Pakai: python lembar.py VIDEO HASIL.jpg AWAL AKHIR [LANGKAH] [KOLOM]
AKHIR tidak ikut. Nomor frame dimulai dari F0.
"""

import json
import subprocess
import sys

import cv2
import numpy as np


def _ukuran_petak(video):
    raw = subprocess.check_output(
        [
            "ffprobe",
            "-v",
            "error",
            "-select_streams",
            "v:0",
            "-show_entries",
            "stream=width,height",
            "-of",
            "json",
            video,
        ]
    )
    s = json.loads(raw)["streams"][0]
    w, h = int(s["width"]), int(s["height"])
    tw = 200 if h >= w else 320
    th = max(2, int(round(tw * h / w)) // 2 * 2)
    return tw, th


def main(video, out, start, end, step=1, columns=12):
    start, end, step, columns = int(start), int(end), int(step), int(columns)
    tw, th = _ukuran_petak(video)
    pipe = subprocess.Popen(
        [
            "ffmpeg",
            "-v",
            "error",
            "-i",
            video,
            "-an",
            "-vf",
            f"scale={tw}:{th}:flags=area",
            "-fps_mode",
            "passthrough",
            "-frames:v",
            str(end),
            "-f",
            "rawvideo",
            "-pix_fmt",
            "bgr24",
            "-",
        ],
        stdout=subprocess.PIPE,
    )
    size = tw * th * 3
    tiles = []
    i = 0
    try:
        while i < end and len(raw := pipe.stdout.read(size)) == size:
            if i >= start and (i - start) % step == 0:
                img = np.frombuffer(raw, np.uint8).reshape(th, tw, 3).copy()
                cv2.rectangle(img, (0, 0), (62, 20), (0, 0, 0), -1)
                cv2.putText(img, f"F{i}", (3, 15), cv2.FONT_HERSHEY_SIMPLEX, 0.5, (255, 255, 255), 1, cv2.LINE_AA)
                tiles.append(cv2.copyMakeBorder(img, 0, 4, 0, 4, cv2.BORDER_CONSTANT))
            i += 1
    finally:
        if pipe.stdout:
            pipe.stdout.close()
        pipe.wait()
    if not tiles:
        raise SystemExit("Tidak ada frame pada rentang itu")
    tiles += [np.zeros_like(tiles[0])] * (-len(tiles) % columns)
    rows = [np.hstack(tiles[k : k + columns]) for k in range(0, len(tiles), columns)]
    cv2.imwrite(out, np.vstack(rows))


if __name__ == "__main__":
    if len(sys.argv) < 5:
        raise SystemExit(__doc__)
    main(*sys.argv[1:])
