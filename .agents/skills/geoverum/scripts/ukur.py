"""Ukur satu video referensi Geoverum: ucapan, potongan, kamera, caption, dan suara.

Pakai: python ukur.py KODE VIDEO DIREKTORI [--lang en|id]
Hasil: KODE-kata.csv, KODE-frame.csv, KODE-potongan.csv, KODE-gerak.csv,
KODE-caption.csv, dan KODE-ringkasan.json. Nomor frame dimulai dari F0.
Skrip hanya memberi kandidat. Cocokkan dengan gambar asli sebelum menulis temuan.
"""

import argparse
import csv
from fractions import Fraction
import json
import re
import subprocess
from pathlib import Path

import cv2
import numpy as np

W, H = 540, 960  # ukuran analisis, setengah ukuran asli
CAPTION = (slice(655, 712), slice(20, 520))  # y 1310-1424, x 40-1040 pada ukuran asli
RATE = 16000


def write(path, head, rows):
    with open(path, "w", newline="") as f:
        out = csv.writer(f, lineterminator="\n")
        out.writerow(head)
        out.writerows(rows)


def probe(video):
    data = subprocess.check_output(
        ["ffprobe", "-v", "error", "-select_streams", "v:0", "-show_entries",
         "stream=width,height,avg_frame_rate,nb_frames", "-of", "json", video]
    )
    s = json.loads(data)["streams"][0]
    fps = Fraction(s["avg_frame_rate"])
    if s["width"] * 16 != s["height"] * 9 or fps != 30:
        raise SystemExit(f"Butuh rasio 9:16 pada 30 fps (mis. 1080x1920 atau 1440x2560), dapat {s}")
    if not str(s.get("nb_frames", "")).isdigit():
        raise SystemExit("Jumlah frame tidak tersedia. Gunakan MP4 dengan jumlah frame yang diketahui.")
    return int(s["nb_frames"])


def frames(video):
    pipe = subprocess.Popen(
        ["ffmpeg", "-v", "error", "-i", video, "-an", "-vf", f"scale={W}:{H}:flags=area",
         "-f", "rawvideo", "-pix_fmt", "bgr24", "-"],
        stdout=subprocess.PIPE,
    )
    while len(raw := pipe.stdout.read(W * H * 3)) == W * H * 3:
        yield np.frombuffer(raw, np.uint8).reshape(H, W, 3)
    if pipe.wait():
        raise SystemExit("FFmpeg gagal membaca gambar")


def camera(prev, gray, mask, homografi=False):
    """Gerak kamera antarframe: geser (px pada kanvas 1080x1920), skala, porsi titik yang setuju."""
    pts = cv2.goodFeaturesToTrack(prev, 300, 0.01, 12, mask=mask)
    if pts is None or len(pts) < 12:
        return None
    new, ok, _ = cv2.calcOpticalFlowPyrLK(prev, gray, pts, None, winSize=(31, 31), maxLevel=4)
    back, ok2, _ = cv2.calcOpticalFlowPyrLK(gray, prev, new, None, winSize=(31, 31), maxLevel=4)
    good = (ok & ok2).ravel().astype(bool) & (np.abs(back - pts).max(axis=(1, 2)) < 1)
    if good.sum() < 12:
        return None
    if homografi:
        hm, inl = cv2.findHomography(pts[good], new[good], cv2.RANSAC, 2.0)
        if hm is None or inl is None:
            return None
        c = hm @ np.array([W / 2, H / 2, 1.0])
        if abs(c[2]) < 1e-6:
            return None
        cx, cy = c[0] / c[2], c[1] / c[2]
        shift = 2 * float(np.hypot(cx - W / 2, cy - H / 2))
        det = float(np.linalg.det(hm[:2, :2]) / (c[2] ** 2))
        scale = float(np.sqrt(max(det, 1e-6)))
        return shift, scale, float(inl.sum()) / len(pts)
    m, inl = cv2.estimateAffinePartial2D(pts[good], new[good], ransacReprojThreshold=1.5)
    if m is None:
        return None
    c = m @ np.array([W / 2, H / 2, 1])
    shift = 2 * float(np.hypot(c[0] - W / 2, c[1] - H / 2))
    return shift, float(np.hypot(m[0, 0], m[1, 0])), float(inl.sum()) / len(pts)


def text_mask(img):
    """Piksel huruf caption: putih atau kuning terang."""
    b, g, r = (c.astype(int) for c in cv2.split(img[CAPTION]))
    white = np.minimum(np.minimum(b, g), r) > 225
    yellow = (r > 195) & (g > 150) & (b < 160) & (r - b > 70)
    return white, yellow


def words(pcm, lang="en"):
    try:
        proc = subprocess.run(
            ["tinyasr", "--raw-f32-stdin", "--lang", lang, "--format", "csv"],
            input=pcm.tobytes(),
            capture_output=True,
            check=True,
        )
    except FileNotFoundError as exc:
        raise SystemExit("Perintah 'tinyasr' tidak ditemukan di PATH.") from exc
    except subprocess.CalledProcessError as exc:
        detail = exc.stderr.decode("utf-8", errors="replace").strip()
        raise SystemExit(f"tinyasr gagal: {detail}") from exc
    rows = csv.reader(proc.stdout.decode("utf-8").splitlines())
    next(rows, None)
    return [(round(float(a), 2), round(float(b), 2), k.strip()) for a, b, k in rows]


def runs(flags, gap=0):
    """Interval [awal, akhir) dari deret benar, celah sampai `gap` digabung."""
    out = []
    for i in np.flatnonzero(flags):
        if out and i - out[-1][1] <= gap:
            out[-1][1] = int(i) + 1
        else:
            out.append([int(i), int(i) + 1])
    return out


def main(code, video, folder, lang="en", homografi=False):
    out = Path(folder)
    out.mkdir(parents=True, exist_ok=True)
    count = probe(video)
    pcm = np.frombuffer(
        subprocess.check_output(["ffmpeg", "-v", "error", "-i", video, "-vn", "-ac", "1", "-ar", str(RATE), "-f", "f32le", "-"]),
        np.float32,
    )
    spoken = words(pcm, lang=lang)
    write(out / f"{code}-kata.csv", ["awal", "akhir", "kata"], spoken)

    mask = np.full((H, W), 255, np.uint8)
    mask[640:725] = 0
    rows, prev, prev_hist, prev_text = [], None, None, None
    for i, img in enumerate(frames(video)):
        gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
        small = cv2.resize(img, (90, 160), interpolation=cv2.INTER_AREA)
        hist = cv2.calcHist([small], [0, 1, 2], None, [8, 8, 8], [0, 256] * 3)
        cv2.normalize(hist, hist, 1, 0, cv2.NORM_L1)
        white, yellow = text_mask(img)
        text = white | yellow
        diff = corr = 0.0
        same = 1.0
        cam = None
        if prev is not None:
            diff = float(cv2.absdiff(prev, gray).mean())
            corr = float(cv2.compareHist(prev_hist, hist, cv2.HISTCMP_BHATTACHARYYA))
            union = (text | prev_text).sum()
            same = float((text & prev_text).sum() / union) if union else 1.0
            cam = camera(prev, gray, mask, homografi=homografi)
        part = pcm[i * RATE // 30 : (i + 1) * RATE // 30]
        level = 20 * np.log10(max(float(np.sqrt(np.mean(part**2))) if len(part) else 0, 1e-5))
        shift, scale, agree = cam or ("", "", 0)
        rows.append([i, round(diff, 2), round(corr, 3), shift and round(shift, 2), scale and round(scale, 5),
                     round(agree, 2), int(text.sum()), int(yellow.sum()), round(same, 2), round(float(level), 1)])
        prev, prev_hist, prev_text = gray, hist, text
    if len(rows) != count:
        raise SystemExit(f"Jumlah frame berbeda: {len(rows)} dan {count}")
    write(out / f"{code}-frame.csv",
          ["frame", "beda_luma", "beda_warna", "geser_px", "skala", "porsi_setuju", "piksel_huruf", "piksel_kuning", "huruf_sama", "rms_dbfs"], rows)

    # Potongan: gambar berubah mendadak dan titik lama tidak dapat diikuti.
    cuts = [r[0] for r in rows[1:] if r[2] > 0.2 and r[1] > 12 and r[5] < 0.05]
    cuts = [c for k, c in enumerate(cuts) if k == 0 or c - cuts[k - 1] > 5]
    write(out / f"{code}-potongan.csv", ["frame", "detik"], [(c, round(c / 30, 2)) for c in cuts])

    # Kamera: geser lebih dari 1,5 px atau skala berubah lebih dari 0,15% per frame.
    known = np.array([r[5] >= 0.35 for r in rows])
    moving = np.array([r[5] >= 0.35 and (r[3] > 1.5 or abs(r[4] - 1) > 0.0015) for r in rows])
    moves = []
    for a, b in runs(moving, gap=2):
        if b - a >= 6:
            seg = [r for r in rows[a:b] if r[5] >= 0.35]
            zoom = float(np.prod([r[4] for r in seg]))
            moves.append((a, b, b - a, round(zoom, 2), round(max(r[3] for r in seg), 1)))
    write(out / f"{code}-gerak.csv", ["awal", "akhir_eksklusif", "frame", "kali_skala", "geser_maks_px"], moves)

    # Caption: rentang huruf yang tetap sama.
    caps = []
    start = 0
    for r in rows[1:] + [[count, 0, 0, 0, 0, 0, 0, 0, 0, 0]]:
        if r[8] < 0.45:
            if r[0] - start >= 5 and rows[start + 2][6] > 250:
                caps.append((start, r[0], r[0] - start, max(q[7] for q in rows[start : r[0]])))
            start = r[0]
    write(out / f"{code}-caption.csv", ["awal", "akhir_eksklusif", "frame", "piksel_kuning"], caps)

    loud = subprocess.run(["ffmpeg", "-hide_banner", "-nostats", "-i", video, "-vn", "-af", "ebur128=peak=true", "-f", "null", "-"],
                          capture_output=True, text=True, check=True).stderr
    tail = loud[loud.rindex("Summary") :]
    peak = re.search(r"Peak:\s+(-inf|-?[\d.]+)", tail)[1]
    speech_duration = spoken[-1][1] - spoken[0][0] if spoken else 0
    shots = np.diff([0, *cuts, count]) / 30
    gaps = [b[0] - a[1] for a, b in zip(spoken, spoken[1:])]
    summary = {
        "frame": count,
        "detik": round(count / 30, 2),
        "potongan": len(cuts),
        "bidikan_median_detik": round(float(np.median(shots)), 2),
        "bidikan_kuartil_detik": [round(float(x), 2) for x in np.percentile(shots, [25, 75])],
        "porsi_frame_terlacak": round(float(known.mean()), 2),
        "porsi_kamera_bergerak": round(float(moving.sum() / max(known.sum(), 1)), 2),
        "caption_median_frame": float(np.median([c[2] for c in caps])) if caps else None,
        "kata": len(spoken),
        "kata_per_menit": round(len(spoken) * 60 / speech_duration) if speech_duration > 0 else None,
        "jeda_ucapan_di_atas_0,4_detik": int(sum(g > 0.4 for g in gaps)),
        "lufs": float(re.search(r"I:\s+(-?[\d.]+)", tail)[1]),
        "rentang_kenyaringan_lu": float(re.search(r"LRA:\s+(-?[\d.]+)", tail)[1]),
        "puncak_sejati_dbtp": None if peak == "-inf" else float(peak),
    }
    (out / f"{code}-ringkasan.json").write_text(json.dumps(summary, indent=2, ensure_ascii=False) + "\n")
    print(code, json.dumps(summary, ensure_ascii=False))


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("code", metavar="KODE")
    parser.add_argument("video", metavar="VIDEO")
    parser.add_argument("folder", metavar="DIREKTORI")
    parser.add_argument("--lang", default="en", choices=("en", "id"), help="Bahasa narasi video (bawaan: en)")
    parser.add_argument("--homografi", action="store_true", help="Gunakan findHomography untuk kamera perspektif miring")
    args = parser.parse_args()
    main(args.code, args.video, args.folder, lang=args.lang, homografi=args.homografi)
