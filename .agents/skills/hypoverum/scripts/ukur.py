"""Ukur distribusi terang dan perubahan gambar pada video vertikal berlaju tetap."""

import argparse
import csv
import hashlib
import json
import subprocess
from fractions import Fraction
from pathlib import Path

import numpy as np


def ukur(path):
    with path.open("rb") as stream:
        sha = hashlib.file_digest(stream, "sha256").hexdigest()
    meta = json.loads(subprocess.check_output([
        "ffprobe", "-v", "error", "-select_streams", "v:0", "-show_entries",
        "stream=width,height,avg_frame_rate,nb_frames", "-of", "json", str(path),
    ]))["streams"][0]
    fps = Fraction(meta["avg_frame_rate"])
    if fps <= 0 or meta["width"] * 16 != meta["height"] * 9:
        raise ValueError(f"{path}: gunakan video 9:16 dengan laju frame yang diketahui")
    hist = np.zeros(256, dtype=np.int64)
    perubahan = []
    sebelumnya = None
    ukuran = 144 * 256
    with subprocess.Popen([
        "ffmpeg", "-v", "error", "-i", str(path), "-map", "0:v:0",
        "-vf", "scale=144:256:flags=area,format=gray", "-fps_mode", "passthrough",
        "-f", "rawvideo", "-",
    ], stdout=subprocess.PIPE) as proses:
        while raw := proses.stdout.read(ukuran):
            if len(raw) != ukuran:
                raise ValueError(f"{path}: frame tidak lengkap")
            piksel = np.frombuffer(raw, dtype=np.uint8)
            hist += np.bincount(piksel, minlength=256)
            if sebelumnya is not None:
                perubahan.append(np.abs(piksel - sebelumnya).mean())
            sebelumnya = piksel.astype(np.int16)
        if proses.wait():
            raise ValueError(f"{path}: dekode gagal")
    n = len(perubahan) + 1
    if not perubahan or int(meta.get("nb_frames", n)) != n:
        raise ValueError(f"{path}: periksa jumlah frame")
    kuantil = np.searchsorted(hist.cumsum(), hist.sum() * np.array([.1, .5, .9]))
    return dict(video=path.stem, sha256=sha, lebar=meta["width"], tinggi=meta["height"],
                fps=str(fps), frame=n, detik=round(float(n / fps), 3),
                y10=kuantil[0], y50=kuantil[1], y90=kuantil[2],
                beda_median=round(float(np.median(perubahan)), 3),
                puncak_frame=int(np.argmax(perubahan)) + 1)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("video", nargs="+", type=Path)
    parser.add_argument("-o", required=True, type=Path, help="Berkas CSV baru")
    args = parser.parse_args()
    rows = [ukur(p) for p in args.video]
    for key in ("video", "sha256"):
        if len({r[key] for r in rows}) != len(rows):
            parser.error(f"{key} berulang")
    with args.o.open("x", newline="", encoding="utf-8") as out:
        writer = csv.DictWriter(out, fieldnames=rows[0], lineterminator="\n")
        writer.writeheader()
        writer.writerows(rows)


if __name__ == "__main__":
    main()
