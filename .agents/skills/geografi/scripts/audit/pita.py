"""Detect candidate white narrator captions. Verify candidates visually before use."""

import csv
import sys
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path

import cv2 as cv
import numpy as np


def band(strip):
    g = cv.cvtColor(strip, cv.COLOR_BGR2GRAY)
    top = cv.morphologyEx(
        g, cv.MORPH_TOPHAT, cv.getStructuringElement(cv.MORPH_ELLIPSE, (17, 17))
    )
    return cv.bitwise_and(cv.inRange(g, 158, 255), cv.inRange(top, 52, 255))


def scan(args, offset=0):
    v, path = args
    cv.setNumThreads(1)
    video = cv.VideoCapture(path, cv.CAP_FFMPEG)
    prev = None
    measures = []
    i = 0
    while True:
        ok, img = video.read()
        if not ok:
            break
        strip = img[1316 + offset:1420 + offset, 20:1060]
        mask = band(strip)
        count, labels, boxes, _ = cv.connectedComponentsWithStats(mask)
        sel = [
            j
            for j, (x, y, w, h, area) in enumerate(boxes)
            if j
            and 28 <= y <= 48
            and 66 <= y + h <= 84
            and 2 <= w < 85
            and 16 < h < 54
            and area > 55
        ]
        x0 = y0 = x1 = y1 = 0
        if len(sel) >= 3:
            x, y, w, h, _ = boxes[sel].T
            if abs(x.min() + (x + w).max() - 1040) < 100:
                x0, x1 = int(x.min()) + 20, int((x + w).max()) + 20
                y0 = int(y.min()) + 1316 + offset
                y1 = int((y + h).max()) + 1316 + offset
        keep = np.zeros(count, np.uint8)
        keep[sel] = 255
        bit = keep[labels]
        union = cv.countNonZero(bit | prev) if prev is not None else 0
        match = round(cv.countNonZero(bit & prev) / union, 3) if union else 0
        if x1:
            g = cv.cvtColor(strip, cv.COLOR_BGR2GRAY)
            mid = cv.mean(g, mask=cv.erode(bit, None))[0]
            outer = cv.dilate(bit, None, iterations=3)
            rim = cv.mean(g, mask=outer - bit)[0]
            far = cv.mean(
                g,
                mask=cv.dilate(bit, None, iterations=10)
                - cv.dilate(bit, None, iterations=7),
            )[0]

        else:
            mid = rim = far = 0
        measures.append(
            (
                v,
                i,
                x0,
                y0,
                x1,
                y1,
                len(sel),
                match,
                round(mid, 1),
                round(rim, 1),
                round(far, 1),
            )
        )
        prev = bit
        i += 1
    print(v, i, flush=True)
    return measures


if __name__ == "__main__":
    out = Path(sys.argv[1])
    with ProcessPoolExecutor(3) as pool, open(out / "pita.csv", "w") as f:
        w = csv.writer(f, lineterminator="\n")
        w.writerow(
            [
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
        )
        for rows, n in zip(
            pool.map(scan, enumerate(sys.argv[2:], 1)),
            [2568, 2498, 2374, 1987, 3061],
            strict=True,
        ):
            if len(rows) != n:
                raise ValueError("Missing source frames")
            w.writerows(rows)
