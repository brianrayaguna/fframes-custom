"""Measure every decoded pixel and track a grid of background features at 30 fps."""

import csv
import sys
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path

import cv2 as cv
import numpy as np


def run(args):
    v, path, n, out = args
    cv.setNumThreads(1)
    cap = cv.VideoCapture(path, cv.CAP_FFMPEG)
    assert cap.isOpened() and abs(cap.get(cv.CAP_PROP_FPS) - 30) < 1e-5
    grid = np.float32(
        [
            (x, y)
            for y in range(60, 1920, 120)
            if y != 1380
            for x in range(60, 1080, 120)
        ]
    )
    old = previous = None
    with open(out / f"v{v}.csv", "w") as result:
        w = csv.writer(result, lineterminator="\n")
        w.writerow(
            "video frame y8 delta_y8 ubah20_pct tepi_pct putih_pita delta_mask dx dy skala putar_deg inlier".split()
        )
        for i in range(n):
            ok, im = cap.read()
            assert ok and im.shape == (1920, 1080, 3), (v, i)
            g = cv.cvtColor(im, cv.COLOR_BGR2GRAY)
            mask = cv.inRange(im[1320:1410, 40:1040], (225, 225, 225), (255, 255, 255))
            edge = cv.morphologyEx(g, cv.MORPH_GRADIENT, None)
            row = [
                v,
                i,
                round(cv.mean(g)[0], 2),
                "",
                "",
                round(
                    cv.countNonZero(cv.threshold(edge, 39, 255, cv.THRESH_BINARY)[1])
                    / 20736,
                    3,
                ),
                cv.countNonZero(mask),
                "",
                "",
                "",
                "",
                "",
                0,
            ]
            if old is not None:
                delta = cv.absdiff(g, old)
                row[3:5] = (
                    round(cv.mean(delta)[0], 3),
                    round(
                        cv.countNonZero(
                            cv.threshold(delta, 19, 255, cv.THRESH_BINARY)[1]
                        )
                        / 20736,
                        3,
                    ),
                )
                row[7] = cv.countNonZero(cv.absdiff(mask, previous))
                end, valid, error = cv.calcOpticalFlowPyrLK(
                    old,
                    g,
                    grid,
                    None,
                    winSize=(21, 21),
                    maxLevel=3,
                    criteria=(cv.TERM_CRITERIA_COUNT | cv.TERM_CRITERIA_EPS, 15, 0.02),
                )
                idx = (valid.ravel() > 0) & (error.ravel() < 17)
                if idx.sum() >= 12:
                    matrix, good = cv.estimateAffinePartial2D(
                        grid[idx], end[idx], ransacReprojThreshold=2.5
                    )
                    if matrix is not None:
                        points = grid[idx][good.ravel() > 0]
                        row[12] = len(points)
                        if (
                            len(points) >= 12
                            and len(points) >= idx.sum() * 0.5
                            and np.ptp(points[:, 0]) >= 480
                            and np.ptp(points[:, 1]) >= 600
                        ):
                            dx, dy = matrix @ [540, 960, 1] - [540, 960]
                            a, b = matrix[:, 0]
                            row[8:12] = (
                                round(dx, 2),
                                round(dy, 2),
                                round(np.hypot(a, b), 6),
                                round(np.degrees(np.arctan2(b, a)), 3),
                            )
            w.writerow(row)
            old, previous = g, mask

        assert not cap.read()[0]
    cap.release()


if __name__ == "__main__":
    out = Path(sys.argv[1])
    if len(sys.argv) != 7 or any(out.iterdir()):
        raise SystemExit("Use a new empty directory followed by five source videos.")

    with ProcessPoolExecutor(3) as pool:
        list(
            pool.map(
                run,
                [
                    (v, p, n, out)
                    for v, (p, n) in enumerate(
                        zip(sys.argv[2:], [2568, 2498, 2374, 1987, 3061]), 1
                    )
                ],
            )
        )
    with open(out / "piksel.csv", "w") as dest:
        for i in range(1, 6):
            part = out / f"v{i}.csv"
            with part.open() as src:
                if i > 1:
                    next(src)
                dest.writelines(src)
            part.unlink()
