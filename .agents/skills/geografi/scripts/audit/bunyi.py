"""Aggregate ASR word starts by narrative beat, keep transcripts local."""

import csv
import re
import subprocess
import sys
from pathlib import Path

import numpy as np
from faster_whisper import WhisperModel
from scene import read, write


def plain(t):
    return re.sub(r"[^a-z]", "", t.lower())


def measure(root, out):
    words = []
    opens = []
    for v in "12345":
        events = read(out / f"words{v}.csv")
        cues = [s for s in read(root / "caption.csv") if s["video"] == v]
        k = 0
        for c in cues:
            f = int(c["mulai"])
            start = float(events[k]["start"])
            opens.append(
                dict(
                    video=v,
                    frasa=c["frasa"],
                    frame_teks=f,
                    awal_asr_s=start,
                    teks_minus_asr_frame=round(f - 30 * start, 1),
                )
            )
            end = k + int(c["kata"])
            if plain("".join(e["word"] for e in events[k:end])) != plain(c["frasa"]):
                raise ValueError(f"Review ASR alignment for {v} frame {f}")
            k = end
        for beat in read(root / "adegan.csv"):
            if beat["video"] != v:
                continue
            a, b = int(beat["mulai"]), int(beat["akhir_eksklusif"])
            group = [e for e in events if a <= round(float(e["start"]) * 30, 4) < b]
            words.append(
                dict(
                    video=v,
                    bagian=beat["bagian"],
                    mulai=a,
                    akhir_eksklusif=b,
                    kata_asr=len(group),
                    prob_di_bawah_05=sum(float(e["prob"]) < 0.5 for e in group),
                    kata_per_menit=round(len(group) * 1800 / (b - a), 1),
                )
            )
    write(out / "ucapan.csv", words)
    write(out / "sinkron.csv", opens)


if __name__ == "__main__":
    root, out = map(Path, sys.argv[1:3])
    if len(sys.argv) > 3:
        model = WhisperModel(
            "small",
            device="cpu",
            compute_type="int8",
            local_files_only=True,
            cpu_threads=4,
        )
        for v, p in enumerate(sys.argv[3:], 1):
            samples = np.frombuffer(
                subprocess.check_output(
                    [
                        "ffmpeg",
                        "-loglevel",
                        "error",
                        "-i",
                        p,
                        "-vn",
                        "-ac",
                        "1",
                        "-ar",
                        "16000",
                        "-f",
                        "f32le",
                        "-",
                    ]
                ),
                dtype="<f4",
            ).copy()
            segs, _ = model.transcribe(
                samples,
                language="en",
                word_timestamps=True,
                beam_size=3,
                condition_on_previous_text=False,
            )
            with open(out / f"words{v}.csv", "w") as f:
                w = csv.writer(f)
                w.writerow(["start", "end", "prob", "word"])
                for seg in segs:
                    for x in seg.words:
                        w.writerow(
                            [x.start, x.end, round(x.probability, 3), x.word.strip()]
                        )
    measure(root, out)
