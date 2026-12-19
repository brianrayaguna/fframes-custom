"""Find stable intervals of caption-like components."""

import sys
from pathlib import Path

import numpy as np
from scene import read, write


def groups(rows):
    run = []
    for r in rows:
        if int(r["x1"]) == 0 or float(r["iou"]) < 0.52:
            if len(run) >= 5:
                yield run
            run = []
        if int(r["x1"]) > 0:
            run.append(r)
    if len(run) >= 5:
        yield run


def summarize(rows):
    result = []
    for v in dict.fromkeys(r["video"] for r in rows):
        for run in groups([r for r in rows if r["video"] == v]):
            a, b = int(run[0]["frame"]), int(run[-1]["frame"]) + 1
            rep = run[len(run) // 2]
            frame = round(int(rep["frame"]) / 4) * 4
            if not a <= frame < b:
                frame = (a + 3) // 4 * 4
            width = [int(r["x1"]) - int(r["x0"]) for r in run]
            height = [int(r["y1"]) - int(r["y0"]) for r in run]
            if np.percentile(width, 75) - np.percentile(width, 25) > 20:
                continue
            result.append(
                dict(
                    video=v,
                    mulai=a,
                    akhir_eksklusif=b,
                    contoh=frame,
                    stabil=b - a,
                    lebar=int(np.median(width)),
                    tinggi=int(np.median(height)),
                    y0=int(np.median([int(r["y0"]) for r in run])),
                    **{
                        k: round(np.median([float(r[k]) for r in run]), 1)
                        for k in ["inti", "tepi", "luar"]
                    },
                )
            )
    return result


if __name__ == "__main__":
    out = Path(sys.argv[1])
    rows = summarize(read(out / "pita.csv"))
    write(out / "kandidat.csv", rows)
