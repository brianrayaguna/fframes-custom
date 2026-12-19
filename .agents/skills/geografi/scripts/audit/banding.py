"""Measure a 1080 × 1920, 30 fps episode against the Geografi references."""

import argparse
import json
import subprocess
from pathlib import Path
from tempfile import TemporaryDirectory

import kandidat
import numpy as np
import piksel
import pita
from scene import read, write


def measure(path, number, offset, tmp):
    probe = json.loads(
        subprocess.check_output(
            [
                "ffprobe",
                "-v",
                "error",
                "-select_streams",
                "v:0",
                "-show_entries",
                "frame=best_effort_timestamp_time:stream=width,height,avg_frame_rate,nb_frames",
                "-of",
                "json",
                path,
            ]
        )
    )
    stream = probe["streams"][0]
    count = int(stream["nb_frames"])
    times = [float(r["best_effort_timestamp_time"]) for r in probe["frames"]]
    if (stream["width"], stream["height"], stream["avg_frame_rate"]) != (
        1080,
        1920,
        "30/1",
    ):
        raise ValueError("Expected portrait 1080p at 30 fps")
    if len(times) != count or not np.allclose(
        times, np.arange(count) / 30, atol=1e-6, rtol=0
    ):
        raise ValueError("Missing or irregular timestamps")
    pcm = np.frombuffer(
        subprocess.check_output(
            [
                "ffmpeg",
                "-v",
                "error",
                "-i",
                path,
                "-vn",
                "-ar",
                "44100",
                "-ac",
                "2",
                "-f",
                "f32le",
                "-",
            ]
        ),
        np.float32,
    )
    samples = pcm[: count * 2940].reshape(count, 2940)
    levels = 10 * np.log10(np.maximum(1e-12, np.mean(samples**2, axis=1)))
    piksel.run((number, str(path), count, tmp))
    pixels = read(tmp / f"v{number}.csv")
    for row, db in zip(pixels, levels, strict=True):
        row["rms_dbfs"] = f"{db:.2f}"
    keys = [
        "video",
        "frame",
        "x0",
        "y0",
        "x1",
        "y1",
        "komponen",
        "iou",
        "inti",
        "tepi",
        "luar",
    ]
    band = pita.scan((number, str(path)), offset)
    if len(band) != count:
        raise ValueError("Incomplete caption scan")
    cues = kandidat.summarize([dict(zip(keys, map(str, r), strict=True)) for r in band])
    return pixels, cues


def report(rows, cues):
    valid = [r for r in rows if r["dx"]]
    shift = [np.hypot(float(r["dx"]), float(r["dy"])) for r in valid]
    area = [float(r["ubah20_pct"]) for r in rows if r["ubah20_pct"]]
    print(f"V{rows[0]['video']} | {len(rows)} frame | {len(valid)} pasangan terlacak")
    if shift:
        print(
            f"Median pergeseran {np.median(shift):.3f} px | P95 {np.percentile(shift, 95):.2f} px"
        )
    if area:
        print(f"Median persentase piksel yang berubah {np.median(area):.3f}%")
    if cues:
        width = np.median([r["lebar"] for r in cues])
        stable = np.median([r["stabil"] for r in cues])
        print(
            f"{len(cues)} kandidat caption | median lebar {width:g} px | median durasi stabil {stable:g} frame"
        )
    if len(cues) * 120 < len(rows):
        print("Skrip menemukan sedikit kandidat caption. Periksa dialog, warna teks, dan posisi area pencarian pada cuplikan PNG.")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("out", type=Path)
    parser.add_argument("videos", nargs="+", type=Path)
    parser.add_argument("--start", type=int, default=1)
    parser.add_argument("--offset", nargs="+", type=int)
    args = parser.parse_args()
    offsets = args.offset or [0] * len(args.videos)
    if len(offsets) != len(args.videos) or any(abs(o) > 500 for o in offsets):
        parser.error(
            "Provide one vertical offset per video, in pixels between -500 and 500"
        )
    args.out.mkdir(parents=True, exist_ok=True)
    if any(args.out.iterdir()):
        parser.error("Choose an empty output folder")
    pixels, cues = [], []
    with TemporaryDirectory() as tmp:
        for i, (path, offset) in enumerate(zip(args.videos, offsets), args.start):
            rows, candidates = measure(path, i, offset, Path(tmp))
            report(rows, candidates)
            pixels.extend(rows)
            cues.extend(candidates)
    write(args.out / "bidang.csv", pixels)
    if cues:
        write(args.out / "frasa.csv", cues)


if __name__ == "__main__":
    main()
