"""Ukur video referensi Geografi asli. Urutkan masukan sesuai nomor video."""

import csv
import sys
from pathlib import Path

import av
import numpy as np

HEADER = (
    "video",
    "frame",
    "pts",
    "detik",
    "luma",
    "delta_luma",
    "berubah_pct",
    "putih_pita_px",
    "delta_pita_px",
    "rms_dbfs",
    "peak_dbfs",
)
RATE = 44100
STEP = RATE // 30


def levels(samples):
    def db(value):
        return round(20 * np.log10(max(value, 1e-6)), 2)

    return db(np.sqrt(np.mean(samples**2))), db(np.max(np.abs(samples)))


def measure(path, number, writer):
    with av.open(path) as source:
        audio = source.streams.audio[0]
        if (
            audio.codec_context.sample_rate != RATE
            or audio.start_time != 0
            or audio.time_base * RATE != 1
        ):
            raise ValueError("Periksa waktu audio")
        data = np.concatenate([a.to_ndarray() for a in source.decode(audio=0)], axis=1)
        data = data[:, : audio.duration]
        if data.shape[1] != audio.duration or data.dtype != np.float32:
            raise ValueError("Periksa sampel AAC")
    with av.open(path) as source:
        video = source.streams.video[0]
        if (
            video.codec_context.width,
            video.codec_context.height,
            video.average_rate,
        ) != (1080, 1920, 30):
            raise ValueError("Referensi memerlukan 1080 x 1920 pada 30 fps")
        video.codec_context.thread_type = "AUTO"
        count = 0
        previous = old_white = None
        for n, frame in enumerate(source.decode(video=0)):
            if frame.pts * frame.time_base * 30 != n:
                raise ValueError(f"Waktu tayang tidak berurutan di {number}, frame {n}")
            plane = frame.planes[0]
            y = np.frombuffer(plane, np.uint8, count=plane.line_size * frame.height)
            y = y.reshape(frame.height, plane.line_size)[:, : frame.width]
            grid = y[::6, ::6].astype(np.int16)
            white = y[1344:1398, 54:1026] >= 210
            change = share = band = ""
            if n:
                diff = np.abs(grid - previous)
                change = round(diff.mean(), 3)
                share = round(100 * (diff >= 20).mean(), 2)
                band = np.count_nonzero(white != old_white)
            segment = data[:, n * STEP : (n + 1) * STEP]
            if segment.shape[1] != STEP:
                raise ValueError("Audio berakhir sebelum frame terakhir")
            writer.writerow(
                [
                    number,
                    n,
                    frame.pts,
                    f"{frame.time:.6f}",
                    round(grid.mean(), 2),
                    change,
                    share,
                    white.sum(),
                    band,
                    *levels(segment),
                ]
            )
            previous, old_white = grid, white
            count += 1
        if count != video.frames or count / 30 != float(
            video.duration * video.time_base
        ):
            raise ValueError("Jumlah frame berbeda dari metadata")
        tail = data[:, count * STEP :]
        return [
            number,
            count,
            str(video.time_base),
            f"{count / 30:.6f}",
            data.shape[1],
            tail.shape[1],
            *levels(tail),
        ]


if __name__ == "__main__":
    if len(sys.argv) != 7:
        sys.exit("python ukur.py folder_hasil 1.mp4 2.mp4 3.mp4 4.mp4 5.mp4")
    folder = Path(sys.argv[1])
    folder.mkdir(parents=True, exist_ok=True)
    with (
        (folder / "frames.csv").open("w", newline="") as frames,
        (folder / "sumber.csv").open("w", newline="") as sources,
    ):
        writer = csv.writer(frames, lineterminator="\n")
        writer.writerow(HEADER)
        summary = csv.writer(sources, lineterminator="\n")
        summary.writerow(
            [
                "video",
                "frames",
                "time_base",
                "durasi_gambar_s",
                "sampel_per_kanal",
                "sisa_per_kanal",
                "sisa_rms_dbfs",
                "sisa_peak_dbfs",
            ]
        )
        for number, path in enumerate(sys.argv[2:], 1):
            row = measure(path, number, writer)
            summary.writerow(row)
            print(row, flush=True)
