"""Aggregate frame metrics and audio by narrative beat."""

import csv
import sys
from pathlib import Path

import numpy as np


def read(p):
    with p.open() as f:
        return list(csv.DictReader(f))


def write(p, rows):
    with p.open("w") as f:
        w = csv.DictWriter(f, rows[0].keys(), lineterminator="\n")
        w.writeheader()
        w.writerows(rows)


if __name__ == "__main__":
    root, out = map(Path, sys.argv[1:3])
    visual = read(out / "piksel.csv")
    src = read(root / "frames.csv")
    actions = read(root / "gerak.csv")
    index = read(root / "video-understanding.csv")
    assert (
        [(i["video"], i["frame"]) for i in visual]
        == [(i["video"], i["frame"]) for i in src]
        == [(i["video"], i["frame"]) for i in index]
    )
    results = []
    for s in read(root / "adegan.csv"):
        v = s["video"]
        a, b = int(s["mulai"]), int(s["akhir_eksklusif"])
        pix = [i for i in visual if i["video"] == v][a:b]
        levels = [float(i["rms_dbfs"]) for i in src if i["video"] == v][a:b]
        parts = sum(a <= int(i["mulai"]) < b and v == i["video"] for i in actions)
        ok = [i for i in pix if i["dx"]]
        speeds = [np.hypot(float(i["dx"]), float(i["dy"])) for i in ok]
        z = [(float(i["skala"]) - 1) * 100 for i in ok]
        results.append(
            dict(
                video=v,
                bagian=s["bagian"],
                mulai=a,
                akhir_eksklusif=b,
                fungsi=s["fungsi"],
                detik=round((b - a) / 30, 3),
                aksi_mulai=parts,
                y_median=round(np.median([float(i["y8"]) for i in pix]), 2),
                tepi_pct=round(np.median([float(i["tepi_pct"]) for i in pix]), 2),
                ubah20_median_pct=round(
                    np.median([float(i["ubah20_pct"] or 0) for i in pix]), 2
                ),
                gerak_valid=len(ok),
                geser_median_px=round(np.median(speeds), 2) if speeds else "",
                skala_median_pct=round(np.median(z), 3) if z else "",
                rms_campuran_dbfs=round(
                    10 * np.log10(np.mean(10 ** (np.array(levels) / 10))), 2
                ),
                pelan_frame=sum(x < -45 for x in levels),
            )
        )
    write(out / "tempo.csv", results)
