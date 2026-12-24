"""Hitung gerak pada setiap interval pengamatan dari keluaran perspektif.py."""

import argparse
import csv
import statistics
import sys
from collections import defaultdict
from decimal import Decimal
from pathlib import Path


def ringkas(pasangan, pengamatan):
    data = defaultdict(dict)
    for row in pasangan:
        video = row["video"]
        awal, akhir = int(row["dari"]), int(row["ke"])
        gerak = Decimal(row["gerak_px"])
        if awal < 0 or awal % 6 or akhir != awal + 6 or awal in data[video]:
            raise ValueError(f"Pasangan frame tidak valid pada video {video}, frame {awal}")
        if not gerak.is_finite() or gerak < 0:
            raise ValueError(f"Gerak tidak valid pada video {video}, frame {awal}")
        data[video][awal] = gerak

    for row in pengamatan:
        video = row["video"]
        awal = Decimal(row["mulai_detik"]) * 30
        akhir = Decimal(row["akhir_detik"]) * 30
        if not 0 <= awal < akhir:
            raise ValueError(f"Rentang waktu tidak valid pada video {video}")
        nilai = [v for t, v in data[video].items() if awal <= t and t + 6 <= akhir]
        median = statistics.median(nilai) if nilai else ""
        yield [video, row["mulai_detik"], row["akhir_detik"], len(nilai), median, max(nilai, default="")]


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("pasangan", type=Path)
    parser.add_argument("pengamatan", type=Path)
    args = parser.parse_args()
    writer = csv.writer(sys.stdout, lineterminator="\n")
    writer.writerow(["video", "mulai_detik", "akhir_detik", "pasangan", "median_px", "maksimum_px"])
    with (
        args.pasangan.open(encoding="utf-8", newline="") as pasangan,
        args.pengamatan.open(encoding="utf-8", newline="") as pengamatan,
    ):
        writer.writerows(ringkas(csv.DictReader(pasangan), csv.DictReader(pengamatan)))


if __name__ == "__main__":
    main()
