"""Compare planar perspective and similarity on six-frame motion, at half size."""

import csv
import sys

import cv2 as cv
import numpy as np


def measure(a, b):
    mask = np.full_like(a, 255)
    mask[640:726] = 0
    p = cv.goodFeaturesToTrack(a, 600, 0.006, 14, mask=mask)
    if p is None or len(p) < 40:
        return
    q, ok, err = cv.calcOpticalFlowPyrLK(a, b, p, None)
    back, good, _ = cv.calcOpticalFlowPyrLK(b, a, q, None)
    keep = ((ok & good) > 0) & (err < 20) & (np.linalg.norm(p - back, axis=2) < 1)
    x, y = p[keep], q[keep]
    if len(x) < 40:
        return
    h, valid = cv.findHomography(x, y, cv.RANSAC, 1.5)
    if h is None or valid.sum() < max(40, len(x) * 0.6):
        return
    x, y = x[valid.ravel() > 0], y[valid.ravel() > 0]
    if any(np.ptp(x, axis=0) < [300, 560]):
        return
    # Both fits use the same points. Errors and displacements refer to 1080p.
    src, dst = x - x.mean(0), y - y.mean(0)
    u = src[:, 0] + 1j * src[:, 1]
    v = dst[:, 0] + 1j * dst[:, 1]
    sim = np.abs(v - u * np.vdot(u, v) / np.vdot(u, u))
    proj = cv.perspectiveTransform(x[:, None], h)[:, 0]
    diff = np.linalg.norm(y - proj, axis=1)
    test = np.float32([[[120, 240], [420, 240], [120, 720], [420, 720]]])
    tl, tr, bl, br = cv.perspectiveTransform(test, h)[0]
    top, bottom = np.linalg.norm(tr - tl), np.linalg.norm(br - bl)
    if not 150 < min(top, bottom) <= max(top, bottom) < 600:
        return
    return [
        len(x),
        round(float(np.median(np.linalg.norm(y - x, axis=1))) * 2, 2),
        round(float(np.median(sim)) * 2, 2),
        round(float(np.median(diff)) * 2, 2),
        round(float(bottom - top) / 3, 3),
    ]


def scan(path, video, writer):
    cap = cv.VideoCapture(path)
    if not cap.isOpened() or cap.get(cv.CAP_PROP_FPS) != 30:
        raise ValueError(path)
    prev = None
    for i in range(int(cap.get(cv.CAP_PROP_FRAME_COUNT))):
        if not cap.grab():
            raise ValueError((path, i))
        if i % 6:
            continue
        ok, im = cap.retrieve()
        if not ok or im.shape[:2] != (1920, 1080):
            raise ValueError((path, i))
        cur = cv.cvtColor(
            cv.resize(im, (540, 960), interpolation=cv.INTER_AREA), cv.COLOR_BGR2GRAY
        )
        if prev is not None:
            result = measure(prev, cur)
            if result:
                writer.writerow([video, i - 6, i, *result])
        prev = cur
    cap.release()


if __name__ == "__main__":
    cv.setNumThreads(1)
    writer = csv.writer(sys.stdout, lineterminator="\n")
    writer.writerow(
        [
            "video",
            "dari",
            "ke",
            "titik",
            "gerak_px",
            "galat_serupa_px",
            "galat_proyeksi_px",
            "beda_skala_pp",
        ]
    )
    for number, path in enumerate(sys.argv[2:], int(sys.argv[1])):
        scan(path, number, writer)
