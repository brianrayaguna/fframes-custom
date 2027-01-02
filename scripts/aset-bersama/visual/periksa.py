#!/usr/bin/env python3
"""Audit visual otomatis untuk gambar tokoh (film/*.png) dan hasil render MP4 memakai OpenCV."""
import argparse
from fractions import Fraction
import json
from pathlib import Path
import subprocess
import sys

import cv2
import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from kontrak import EKSPOR, PROFIL, ekspor_terakhir


def video_proyek(root: Path) -> Path | None:
    """Pilih nomor ekspor terbesar untuk proyek ini. out.mp4 hanya untuk pratinjau."""
    _, video = ekspor_terakhir(root)
    if video:
        return video
    draf = root / "out.mp4"
    return draf if draf.is_file() else None


def probe_video(path: Path) -> dict:
    raw = subprocess.check_output(
        [
            "ffprobe",
            "-v",
            "error",
            "-select_streams",
            "v:0",
            "-show_entries",
            "stream=width,height,avg_frame_rate,nb_frames,pix_fmt,color_space,codec_name,profile",
            "-of",
            "json",
            str(path),
        ]
    )
    stream = json.loads(raw)["streams"][0]
    fps = float(Fraction(stream["avg_frame_rate"]))
    return {
        "lebar": int(stream["width"]),
        "tinggi": int(stream["height"]),
        "fps": round(fps, 3),
        "nb_frames": int(stream["nb_frames"]) if str(stream.get("nb_frames", "")).isdigit() else None,
        "pix_fmt": stream.get("pix_fmt"),
        "color_space": stream.get("color_space"),
        "codec": stream.get("codec_name"),
        "profil_codec": stream.get("profile"),
    }


def decode_frames(path: Path, width: int, height: int):
    pipe = subprocess.Popen(
        [
            "ffmpeg",
            "-v",
            "error",
            "-i",
            str(path),
            "-an",
            "-vf",
            f"scale={width}:{height}:flags=area",
            "-fps_mode",
            "passthrough",
            "-f",
            "rawvideo",
            "-pix_fmt",
            "bgr24",
            "-",
        ],
        stdout=subprocess.PIPE,
    )
    size = width * height * 3
    try:
        while len(raw := pipe.stdout.read(size)) == size:
            yield np.frombuffer(raw, np.uint8).reshape(height, width, 3)
    finally:
        if pipe.stdout:
            pipe.stdout.close()
        rc = pipe.wait()
    if rc != 0:
        raise RuntimeError(f"FFmpeg gagal mendekode {path}")


def audit_png(path: Path, info: list | None = None) -> dict:
    img = cv2.imread(str(path), cv2.IMREAD_UNCHANGED)
    if img is None:
        return {"berkas": path.name, "masalah": ["gagal_dibaca"]}
    if img.ndim == 2 or img.shape[2] < 4:
        return {"berkas": path.name, "lebar": int(img.shape[1]), "tinggi": int(img.shape[0]), "masalah": []}

    bgr = img[..., :3]
    alpha = img[..., 3]
    mask = (alpha > 16).astype(np.uint8)
    n_labels, _, stats, _ = cv2.connectedComponentsWithStats(mask, connectivity=8)
    areas = sorted(
        (int(stats[i, cv2.CC_STAT_AREA]) for i in range(1, n_labels)),
        reverse=True,
    )
    main_area = areas[0] if areas else 0
    min_sig = max(24, int(main_area * 0.001))
    komponen = [a for a in areas if a >= min_sig]

    gray = cv2.cvtColor(bgr, cv2.COLOR_BGR2GRAY)
    tinta_mask = ((alpha > 200) & (gray < 55)).astype(np.uint8)
    dist = cv2.distanceTransform(tinta_mask, cv2.DIST_L2, 3) if tinta_mask.any() else np.zeros_like(gray, np.float32)
    tinta_vals = dist[tinta_mask > 0] * 2.0
    tebal_p90 = float(np.percentile(tinta_vals, 90)) if len(tinta_vals) else 0.0
    tebal_maks = float(tinta_vals.max()) if len(tinta_vals) else 0.0

    tepi = (alpha > 16) & (alpha < 220)
    terang_tepi = tepi & (bgr.min(axis=2) > 235)
    tinta_dekat = cv2.dilate(tinta_mask, np.ones((5, 5), np.uint8)) > 0
    halo_px = int((terang_tepi & tinta_dekat).sum())
    halo_rasio = halo_px / max(1, int(tepi.sum()))

    masalah: list[str] = []
    if len(komponen) > 1:
        masalah.append(f"komponen_terpisah:{len(komponen)}")
    if halo_px >= 20 and halo_rasio > 0.08:
        masalah.append(f"halo_putih:{halo_px}px")

    hasil: dict = {
        "berkas": path.name,
        "lebar": int(img.shape[1]),
        "tinggi": int(img.shape[0]),
        "komponen_utama": len(komponen),
        "tebal_tinta_p90_px": round(tebal_p90, 2),
        "tebal_tinta_maks_px": round(tebal_maks, 2),
        "halo_putih_px": halo_px,
        "masalah": masalah,
    }
    if info and len(info) >= 7 and isinstance(info[6], list) and len(info[6]) >= 3:
        r = float(info[6][2])
        if r > 0:
            rasio = tebal_p90 / (2.0 * r)
            hasil["rasio_tinta_kepala"] = round(rasio, 4)
            if tebal_maks / (2.0 * r) > 0.12:
                masalah.append("gumpalan_tinta")
            if rasio < 0.012 and len(tinta_vals) > 0:
                masalah.append("tinta_terlalu_tipis")
    return hasil


def runs(flags: list[bool]) -> list[tuple[int, int]]:
    out: list[tuple[int, int]] = []
    start = None
    for i, flag in enumerate(flags):
        if flag and start is None:
            start = i
        elif not flag and start is not None:
            out.append((start, i))
            start = None
    if start is not None:
        out.append((start, len(flags)))
    return out


def audit_video(video: Path, profil: str, banding: Path | None = None, out_dir: Path | None = None) -> dict:
    meta = probe_video(video)
    tegak = meta["tinggi"] >= meta["lebar"]
    aw, ah = (540, 960) if tegak else (960, 540)
    fps = meta["fps"] or PROFIL[profil]["fps"]

    prev = None
    prev2 = None
    luma_mean: list[float] = []
    diff_prev: list[float] = []
    flicker: list[int] = []
    zona_bawah_aktif: list[bool] = []
    zona_kanan_aktif: list[bool] = []

    y_bawah = int(ah * 0.83)
    y_kanan = int(ah * 0.48)
    x_kanan = int(aw * 0.84)

    for idx, bgr in enumerate(decode_frames(video, aw, ah)):
        gray = cv2.cvtColor(bgr, cv2.COLOR_BGR2GRAY)
        luma_mean.append(float(gray.mean()))
        if prev is not None:
            d1 = float(cv2.absdiff(prev, gray).mean())
            diff_prev.append(d1)
            if prev2 is not None and len(diff_prev) >= 2:
                d_prev = diff_prev[-2]
                d_skip = float(cv2.absdiff(prev2, gray).mean())
                if d_prev > 18.0 and d1 > 18.0 and d_skip < 6.0:
                    flicker.append(idx - 1)
        if tegak:
            sx = cv2.Sobel(gray, cv2.CV_32F, 1, 0, ksize=3)
            sy = cv2.Sobel(gray, cv2.CV_32F, 0, 1, ksize=3)
            tepi = cv2.magnitude(sx, sy) > 120.0
            terang = gray > 215
            teks_kandidat = tepi & cv2.dilate(terang.astype(np.uint8), np.ones((3, 3), np.uint8)).astype(bool)
            zona_bawah_aktif.append(float(teks_kandidat[y_bawah:, int(aw * 0.12) : int(aw * 0.88)].mean()) > 0.008)
            zona_kanan_aktif.append(float(teks_kandidat[y_kanan:y_bawah, x_kanan:].mean()) > 0.012)
        prev2, prev = prev, gray

    n = len(luma_mean)
    hitam = [i for i, m in enumerate(luma_mean) if m < 2.0]
    batas_beku_s = 5.0 if not tegak else 2.5
    beku_min_frame = max(2, int(round(batas_beku_s * fps)))
    beku_flags = [d < 0.25 for d in diff_prev]
    rentang_beku = [
        {"awal": a, "akhir": b + 1, "detik": round((b - a + 1) / fps, 2)}
        for a, b in runs(beku_flags)
        if (b - a) >= beku_min_frame
    ]

    min_zona_frame = max(2, int(round(0.4 * fps)))
    zona_masalah = []
    if tegak:
        for nama, flags in (("bawah_9x16", zona_bawah_aktif), ("kanan_9x16", zona_kanan_aktif)):
            for a, b in runs(flags):
                if b - a >= min_zona_frame:
                    zona_masalah.append({"zona": nama, "awal": a, "akhir": b, "detik": round((b - a) / fps, 2)})

    hasil: dict = {
        "berkas": str(video),
        "meta": meta,
        "frame_dibaca": n,
        "frame_hitam": hitam[:20],
        "jumlah_frame_hitam": len(hitam),
        "flicker": flicker,
        "rentang_beku": rentang_beku,
        "peringatan_zona_aman": zona_masalah,
    }

    if banding is not None:
        hasil["banding"] = compare_videos(banding, video, aw, ah, out_dir)
    return hasil


def compare_videos(lama: Path, baru: Path, aw: int, ah: int, out_dir: Path | None) -> dict:
    berubah: list[int] = []
    tiles: list[np.ndarray] = []
    tw, th = (200, int(round(200 * ah / aw)))
    for idx, (a, b) in enumerate(zip(decode_frames(lama, aw, ah), decode_frames(baru, aw, ah))):
        diff = cv2.absdiff(a, b)
        mean_diff = float(diff.mean())
        if mean_diff > 1.5:
            berubah.append(idx)
            if len(tiles) < 24:
                heat = cv2.applyColorMap(np.clip(diff.mean(axis=2) * 4.0, 0, 255).astype(np.uint8), cv2.COLORMAP_TURBO)
                overlay = cv2.addWeighted(b, 0.55, heat, 0.45, 0)
                tile = cv2.resize(overlay, (tw, th), interpolation=cv2.INTER_AREA)
                cv2.rectangle(tile, (0, 0), (66, 20), (0, 0, 0), -1)
                cv2.putText(tile, f"F{idx}", (4, 15), cv2.FONT_HERSHEY_SIMPLEX, 0.5, (255, 255, 255), 1, cv2.LINE_AA)
                tiles.append(cv2.copyMakeBorder(tile, 0, 4, 0, 4, cv2.BORDER_CONSTANT))
    peta = None
    if tiles and out_dir is not None:
        cols = min(6, len(tiles))
        tiles += [np.zeros_like(tiles[0])] * (-len(tiles) % cols)
        rows = [np.hstack(tiles[k : k + cols]) for k in range(0, len(tiles), cols)]
        peta_path = out_dir / "beda.jpg"
        cv2.imwrite(str(peta_path), np.vstack(rows))
        peta = str(peta_path)
    return {"lama": str(lama), "jumlah_frame_berubah": len(berubah), "contoh_frame": berubah[:30], "peta_beda": peta}


def caption_tegak_hypoverum(media: Path) -> list[dict]:
    """Ukur satu baris seperti RendererFont, dengan pembulatan per karakter."""
    from fontTools.ttLib import TTFont

    data = json.loads((media / "caption.json").read_text(encoding="utf-8"))
    fon = media / PROFIL["hypoverum"]["fon"][0]
    if not fon.is_file():
        return [{"masalah": "fon_tidak_ada", "berkas": fon.name}]
    masalah = []
    with TTFont(fon) as font:
        em = font["head"].unitsPerEm
        metrik = font["hmtx"]
        lebar = {chr(k): 72 * metrik[g][0] // em for k, g in font.getBestCmap().items()}
        for cue in data["cues"]:
            kata = cue.get("words") or [{"text": cue.get("text", "")}]
            teks = "".join(
                (" " if i and w.get("space_before", True) else "") + w["text"]
                for i, w in enumerate(kata)
            )
            besar = any((w.get("metadata") or {}).get("besar") for w in kata)
            if besar and len(kata) > 1:
                masalah.append({"awal": cue["start"], "masalah": "pisahkan_seruan"})
            # Sapuan 12 px digambar sebelum isi putih. Skala seruan berlaku pada keduanya.
            px = (sum(lebar.get(c, 0) for c in teks) + 12) * (1.6 if besar else 1)
            if px > 860 or "\n" in teks:
                masalah.append({"awal": cue["start"], "masalah": "pecah_baris", "px": round(px, 1)})
    return masalah


def audit_project(
    proyek: Path,
    profil: str,
    video: Path | None = None,
    banding: Path | None = None,
    semua_png: bool = False,
    out_dir: Path | None = None,
    final: bool = False,
) -> dict:
    root = proyek.resolve()
    out = (out_dir or (root / "tinjauan/visual")).resolve()
    out.mkdir(parents=True, exist_ok=True)

    laporan: dict = {"proyek": str(root), "profil": profil, "gambar": [], "video": None, "status": "ok"}

    daftar_json = root / "gambar/polos/daftar.json"
    info_tokoh = json.loads(daftar_json.read_text(encoding="utf-8")) if daftar_json.is_file() else {}
    film_dir = root / "film"
    if film_dir.is_dir():
        target_png = sorted(film_dir.glob("*.png"))
        # Peta, huruf dan sapuan cat boleh terdiri atas banyak komponen.
        if profil == "inverium" and not semua_png:
            target_png = [p for p in target_png if p.stem in info_tokoh or p.stem.startswith("tokoh_")]
        elif info_tokoh and not semua_png:
            target_png = [p for p in target_png if p.stem in info_tokoh]
        for png in target_png:
            laporan["gambar"].append(audit_png(png, info_tokoh.get(png.stem)))

    vid = video or video_proyek(root)
    if vid is not None:
        laporan["video"] = audit_video(vid.resolve(), profil, banding.resolve() if banding else None, out)

    ada_masalah = any(g["masalah"] for g in laporan["gambar"])
    if not laporan["gambar"] and not laporan["video"]:
        pola = "film/tokoh_*.png" if profil == "inverium" else "film/*.png"
        laporan["peringatan"] = f"Tidak ada tokoh atau video untuk diperiksa. Gunakan {pola} atau --video."
        ada_masalah = True
    if laporan["video"]:
        v = laporan["video"]
        meta = v["meta"]
        w, h = meta["lebar"], meta["tinggi"]
        aturan = PROFIL[profil]
        ukuran = [EKSPOR[nama] for nama in aturan["format"]]
        rasio = any(w * tinggi == h * lebar for lebar, tinggi in ukuran)
        v["format_sesuai"] = meta["fps"] == aturan["fps"] and rasio
        ada_masalah |= not v["format_sesuai"] or not v["frame_dibaca"]
        if final:
            syarat = {
                "resolusi": (w, h) in ukuran,
                "warna": meta["color_space"] == "bt709",
                "piksel": meta["pix_fmt"] == "yuv420p",
                "kodek": meta["codec"] == "h264" and meta["profil_codec"] == "High",
                "jumlah_frame": meta["nb_frames"] is None or meta["nb_frames"] == v["frame_dibaca"],
            }
            v["masalah_ekspor"] = [k for k, sesuai in syarat.items() if not sesuai]
            ada_masalah |= bool(v["masalah_ekspor"])
        if profil == "hypoverum" and h > w and (root / "media/caption.json").is_file():
            laporan["masalah_caption"] = caption_tegak_hypoverum(root / "media")
            ada_masalah |= bool(laporan["masalah_caption"])
        if v["flicker"] or v["rentang_beku"] or v["peringatan_zona_aman"] or v["jumlah_frame_hitam"]:
            ada_masalah = True
    laporan["status"] = "periksa" if ada_masalah else "ok"
    (out / "laporan.json").write_text(json.dumps(laporan, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    return laporan


def main() -> int:
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("proyek", type=Path)
    p.add_argument("profil", choices=PROFIL)
    p.add_argument("--video", type=Path, help="MP4 yang diperiksa. Tanpa opsi ini, pilih ekspor bernomor tertinggi, lalu out.mp4.")
    p.add_argument("--banding", type=Path, help="Berkas MP4 versi sebelumnya untuk peta selisih")
    p.add_argument("--semua-png", action="store_true", help="Periksa semua PNG di film/, bukan hanya tokoh di daftar.json")
    p.add_argument("--output", type=Path, help="Direktori keluaran laporan")
    p.add_argument("--ketat", action="store_true", help="Keluar dengan kode 1 jika ada temuan")
    p.add_argument("--final", action="store_true", help="Periksa juga ukuran, warna, kodek dan jumlah frame pada --video")
    args = p.parse_args()

    if not args.proyek.is_dir():
        p.error("Direktori proyek tidak ditemukan")
    if args.final and args.video is None:
        p.error("Gunakan --video untuk memilih berkas final")
    if args.video is not None and not args.video.is_file():
        p.error(f"Video tidak ditemukan: {args.video}")
    laporan = audit_project(args.proyek, args.profil, args.video, args.banding, args.semua_png, args.output, args.final)
    video = laporan["video"] or {}
    ringkasan = {
        "status": laporan["status"],
        "gambar_diperiksa": len(laporan["gambar"]),
        "gambar_bermasalah": [g["berkas"] for g in laporan["gambar"] if g["masalah"]],
        "flicker": video.get("flicker", []),
        "beku": len(video.get("rentang_beku", [])),
        "zona_aman": len(video.get("peringatan_zona_aman", [])),
    }
    if "peringatan" in laporan:
        ringkasan["peringatan"] = laporan["peringatan"]
    if "format_sesuai" in video:
        ringkasan["video"] = video["berkas"]
        ringkasan["frame_dibaca"] = video["frame_dibaca"]
        ringkasan["format_sesuai"] = video["format_sesuai"]
        if args.final:
            ringkasan["masalah_ekspor"] = video["masalah_ekspor"]
    if "masalah_caption" in laporan:
        ringkasan["masalah_caption"] = len(laporan["masalah_caption"])
    print(json.dumps(ringkasan, ensure_ascii=False))
    return 1 if (args.ketat and laporan["status"] != "ok") else 0


if __name__ == "__main__":
    raise SystemExit(main())
