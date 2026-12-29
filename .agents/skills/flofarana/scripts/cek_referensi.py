"""Periksa tabel Flofarana, lalu cocokkan dengan MP4 asli jika tersedia."""

import argparse
import csv
import hashlib
import json
import statistics
import subprocess
from collections import Counter
from fractions import Fraction
from pathlib import Path

PROFIL = Path(__file__).resolve().parents[1]
DATA = PROFIL.parents[2] / "research" / PROFIL.name / "data"


def tabel(nama):
    with (DATA / f"{nama}.csv").open(encoding="utf-8", newline="") as f:
        return list(csv.DictReader(f))


def cek(kondisi, pesan):
    if not kondisi:
        raise ValueError(pesan)


def rentang(baris, fps, banyak, jumlah, label):
    cek(len(baris) == jumlah, label)
    indeks = [0] * banyak
    batas = 0
    for nomor, r in enumerate(baris, 1):
        awal, akhir = int(r["awal"]), int(r["akhir_eksklusif"])
        cek(int(r["id"]) == nomor and batas <= awal < akhir <= banyak, (label, r))
        for key, f in [("mulai_s", awal), ("hingga_s", akhir)]:
            cek(abs(float(r[key]) - f / fps) < 1e-6, (label, r))
        indeks[awal:akhir] = [nomor] * (akhir - awal)
        batas = akhir
    return indeks


def periksa_tabel(sumber, data):
    durasi = []
    awal_aksi = Counter()
    jauh_dari_batas = 0
    for s in sumber:
        video = s["video"]
        n, fps = int(s["frame"]), float(Fraction(s["fps"]))
        baris = {k: [r for r in v if r["video"] == video] for k, v in data.items()}
        cek(len(baris["frame"]) == n and abs(n / fps - float(s["gambar_s"])) < 1e-6, video)
        aksi = rentang(baris["adegan"], fps, n, int(s["aksi"]), video)
        teks = rentang(baris["frasa"], fps, n, int(s["caption"]), video)
        for f, row in enumerate(baris["frame"]):
            cek(int(row["F"]) == f and abs(float(row["PTS_s"]) - f / fps) < 1e-6, (video, f))
            cek(int(row["aksi_id"]) == aksi[f] > 0 and int(row["caption_id"]) == teks[f], (video, f))
        for r in baris["adegan"]:
            f = int(r["awal"])
            cek(int(r["caption_awal_id"]) == teks[f], (video, f))
            if f:
                jenis = "kosong" if not teks[f] else "lanjut" if teks[f] == teks[f - 1] else "baru"
                awal_aksi[jenis] += 1
                if jenis == "lanjut":
                    frasa = baris["frasa"][teks[f] - 1]
                    jarak = min(f - int(frasa["awal"]), int(frasa["akhir_eksklusif"]) - f)
                    jauh_dari_batas += jarak / fps >= 0.1
        waktu = []
        for r in baris["frasa"]:
            f = int(r["sampel_F"])
            cek(teks[f] == int(r["id"]) and len(r["teks"].split()) == int(r["kata"]), (video, f))
            waktu.append((int(r["akhir_eksklusif"]) - int(r["awal"])) / fps)
        cek(abs(statistics.median(waktu) - float(s["median_caption_s"])) < 1e-6, video)
        durasi.extend(waktu)
        cek(len(baris["bunyi"]) == int(s["anotasi"]), video)
        for r in baris["bunyi"]:
            awal, akhir = float(r["mulai_s"]), float(r["hingga_s"])
            t = int(r["acuan_F"]) / fps
            puncak = float(r["puncak_s"])
            cek(0 <= awal <= t < akhir <= n / fps and awal <= puncak < akhir, r)
            cek(abs(t - float(r["acuan_s"])) < 1e-6, r)
            cek(abs((puncak - t) * 1000 - float(r["selisih_ms"])) < 0.056, r)
        for r in baris["label"]:
            cek(0 <= int(r["F"]) < n and abs(int(r["F"]) / fps - float(r["detik"])) < 1e-6, r)
    print("Jumlah baris", {k: len(v) for k, v in data.items()})
    print("Median detik per caption", round(statistics.median(durasi), 3))
    print("Awal aksi setelah pembuka", dict(awal_aksi))
    print("Aksi berjarak minimal 0,1 detik dari kedua batas caption", jauh_dari_batas)


def periksa_huruf(frasa):
    lebar = {(r["video"], r["id"]): int(r["lebar_px"]) for r in frasa}
    nilai = {(font, px): {} for font in ("Arial", "Inter 24pt") for px in (52, 53, 54)}
    for r in tabel("huruf"):
        uji = (r["font"], int(r["px"]))
        key = (r["video"], r["id"])
        cek(uji in nilai and key in lebar and key not in nilai[uji], r)
        cek(int(r["lebar_asli"]) == lebar[key] and int(r["lebar_render"]) > 0, r)
        cek(all(-2 <= int(r[sumbu]) <= 2 for sumbu in ["dx", "dy"]), r)
        cek(0 <= float(r["iou"]) <= 1 and int(r["tinggi"]) > 0, r)
        nilai[uji][key] = abs(int(r["lebar_render"]) - lebar[key]), float(r["iou"])
    for (font, px), hasil in nilai.items():
        cek(hasil.keys() == lebar.keys(), (font, px))
        selisih, skor = zip(*hasil.values())
        print(font, px, "px, median selisih lebar", statistics.median(selisih),
              "piksel, median IoU", round(statistics.median(skor), 3))


def cocokkan_teks(path, baris, n):
    import numpy as np

    strip = subprocess.check_output([
        "ffmpeg", "-v", "error", "-i", str(path), "-vf",
        "scale=540:960:flags=area,crop=540:380:0:490", "-pix_fmt", "gray",
        "-fps_mode", "passthrough", "-f", "rawvideo", "-",
    ])
    gambar = np.frombuffer(strip, "u1").reshape(n, 380, 540)
    dalam, luar = [], []
    for r in baris:
        a, b, f = int(r["awal"]), int(r["akhir_eksklusif"]), int(r["sampel_F"])
        x, y, w, h = (int(r[k]) for k in ["x_px", "y_px", "lebar_px", "tinggi_px"])
        area = gambar[:, (y - 980) // 2:(y + h - 979) // 2, x // 2:(x + w + 1) // 2]
        mask = area[f] > 170
        cek(mask.any(), (path, f))
        beda = (area[max(0, a - 1):min(n, b + 1)] > 170) ^ mask
        skor = beda.sum((1, 2)) / mask.sum()
        dalam.append(skor[int(a > 0):int(a > 0) + b - a].max())
        if a:
            luar.append(skor[0])
        if b < n:
            luar.append(skor[-1])
    cek(max(dalam) < 0.1 and min(luar) > 0.4, (path, max(dalam), min(luar)))
    return max(dalam), min(luar)


def periksa_bunyi(berkas, bunyi):
    import numpy as np
    from scipy.signal import butter, sosfilt

    pasangan = tabel("ulang")
    cuplikan = {}
    for nama, path in berkas.items():
        raw = subprocess.check_output(["ffmpeg", "-v", "error", "-i", str(path), "-vn", "-f", "f32le", "-"])
        x = np.frombuffer(raw, "<f4").reshape(-1, 2)
        tengah = x.mean(1)
        pita = {
            "M": tengah,
            "S": (x[:, 0] - x[:, 1]) / 2,
            "H": sosfilt(butter(3, 2600, "highpass", fs=44100, output="sos"), tengah),
        }
        for r in bunyi:
            if r["video"] != nama:
                continue
            awal, akhir = (round(44100 * float(r[k])) for k in ("mulai_s", "hingga_s"))
            sinyal = pita[r["pita"]][awal:akhir].astype("f8")
            daya = np.convolve(sinyal ** 2, np.ones(441) / 441, mode="valid")
            puncak = (awal + daya.argmax() + 220.5) / 44100
            cek(abs(puncak - float(r["puncak_s"])) < 0.00001, r)
            cek(abs(10 * np.log10(daya.max()) - float(r["RMS_puncak_dBFS"])) < 0.01, r)
        for j, r in enumerate(pasangan):
            for sisi in ("a", "b"):
                if r["video_" + sisi] != nama:
                    continue
                a, n = int(r["sampel_" + sisi]), int(r["panjang_sampel"])
                y = pita[r["pita"]][a:a + n].astype("f8")
                cek(len(y) == n and abs(a / 44100 - float(r[f"awal_{sisi}_s"])) < 1e-5, r)
                cuplikan[j, sisi] = y / np.linalg.norm(y)
    for j, r in enumerate(pasangan):
        nilai = np.dot(cuplikan[j, "a"], cuplikan[j, "b"])
        cek(abs(float(r["kosinus"]) - nilai) < 1e-4, r)
    print("Puncak audio", len(bunyi))
    print("Pasangan bunyi", len(pasangan))


def cari_mp4(folder, sumber):
    ukuran = {int(s["byte"]) for s in sumber}
    berkas = {}
    for p in folder.glob("*.mp4"):
        if p.stat().st_size in ukuran:
            with p.open("rb") as f:
                berkas[hashlib.file_digest(f, "sha256").hexdigest()] = p
    for s in sumber:
        cek(s["sha256"] in berkas, f"MP4 tidak ditemukan untuk {s['video']}")
    return {s["video"]: berkas[s["sha256"]] for s in sumber}


def periksa_frame(path, s):
    n, fps = int(s["frame"]), float(Fraction(s["fps"]))
    pts = subprocess.check_output([
        "ffprobe", "-v", "error", "-select_streams", "v:0", "-show_entries",
        "frame=best_effort_timestamp_time", "-of", "csv=p=0", str(path),
    ], text=True)
    waktu = [float(x.split(",")[0]) for x in pts.splitlines() if x.strip()]
    cek(len(waktu) == n and all(abs(x - j / fps) < 1e-6 for j, x in enumerate(waktu)), path)


def periksa_sumber(folder, sumber, data):
    berkas = cari_mp4(folder, sumber)
    for s in sumber:
        path = berkas[s["video"]]
        n = int(s["frame"])
        periksa_frame(path, s)
        log = subprocess.run([
            "ffmpeg", "-hide_banner", "-nostdin", "-i", str(path), "-vn", "-af",
            "loudnorm=print_format=json", "-f", "null", "-",
        ], check=True, capture_output=True, text=True).stderr
        hasil = json.JSONDecoder().raw_decode(log[log.rindex("{"):])[0]
        for key, field in [("input_i", "LUFS"), ("input_tp", "dBTP"), ("input_lra", "LRA_LU")]:
            cek(abs(float(hasil[key]) - float(s[field])) <= 0.05, (path, field))
        rows = [r for r in data["frasa"] if r["video"] == s["video"]]
        dalam, luar = cocokkan_teks(path, rows, n)
        print(f"{s['video']}  {n} frame  {len(rows)} caption  {dalam:.4f} / {luar:.4f}", flush=True)
    periksa_bunyi(berkas, data["bunyi"])


def periksa_daftar(*daftar):
    cek(all(daftar), "Setiap daftar sumber harus terisi")
    semua = [s for kelompok in daftar for s in kelompok]
    for kolom in ("video", "sha256"):
        nilai = {s[kolom].strip().lower() for s in semua}
        cek("" not in nilai and len(nilai) == len(semua), f"{kolom} kosong atau berulang")


def periksa_ringkas(folder, sumber):
    adegan, caption = tabel("ringkas-adegan"), tabel("ringkas-caption")
    video = {s["video"] for s in sumber}
    cek({r["video"] for r in adegan} == {r["video"] for r in caption} == video, "Kode video ringkas")
    durasi, teks = [], []
    for s in sumber:
        n, fps = int(s["frame"]), int(s["fps"])
        batas = 0
        for nomor, r in enumerate((r for r in adegan if r["video"] == s["video"]), 1):
            a, b = int(r["awal"]), int(r["akhir_eksklusif"])
            cek(int(r["id"]) == nomor and a == batas < b <= n, r)
            cek(abs(float(r["mulai_s"]) - a / fps) < 6e-4 and abs(float(r["hingga_s"]) - b / fps) < 6e-4, r)
            durasi.append((b - a) / fps)
            batas = b
        cek(batas == n, s["video"])
        akhir = 0
        for nomor, r in enumerate((r for r in caption if r["video"] == s["video"]), 1):
            a, b = float(r["mulai_s"]), float(r["hingga_s"])
            cek(int(r["id"]) == nomor and akhir <= a < b <= n / fps + 0.1, r)
            cek(len(r["teks"].split()) == int(r["kata"]), r)
            akhir = b
            if s["gaya_caption"] == "kotak":
                teks.append(b - a)
    print("Ringkas", len(adegan), "adegan, median", round(statistics.median(durasi), 2), "detik")
    if teks:
        print(len(teks), "caption berkotak, median", round(statistics.median(teks), 2), "detik")
    if folder:
        cari_mp4(folder, sumber)
        print(f"SHA-256 {len(sumber)} MP4 ringkas cocok")


def periksa_animasi(folder, sumber):
    # Hanya cuplikan terpilih. Ada jeda antarcuplikan dan lapisan dapat bertumpuk.
    cuplikan = tabel("animasi")
    panjang = {s["video"]: int(s["frame"]) for s in sumber}
    cek({r["video"] for r in cuplikan} == panjang.keys(), "Kode video animasi")
    for r in cuplikan:
        cek(0 <= int(r["awal"]) < int(r["akhir_eksklusif"]) <= panjang[r["video"]], r)
        cek(r["lapisan"].strip() and r["pengamatan"].strip(), r)
    print(f"Animasi: {len(cuplikan)} cuplikan dari {len(sumber)} video")
    if folder:
        berkas = cari_mp4(folder, sumber)
        for s in sumber:
            periksa_frame(berkas[s["video"]], s)
        print(f"SHA-256 dan waktu tayang {len(sumber)} MP4 animasi cocok")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--media", type=Path, help="Folder berisi MP4 dari daftar sumber utama dan ringkas")
    parser.add_argument("--animasi", type=Path, help="Folder berisi MP4 dari daftar sumber animasi")
    args = parser.parse_args()
    sumber = tabel("sumber")
    ringkas = tabel("ringkas-sumber")
    animasi = tabel("animasi-sumber")
    periksa_daftar(sumber, ringkas, animasi)
    data = {k: tabel(k) for k in ["frame", "frasa", "adegan", "bunyi", "label"]}
    video = {s["video"] for s in sumber}
    for k, rows in data.items():
        cek(all(r["video"] in video for r in rows), k)
    periksa_tabel(sumber, data)
    periksa_huruf(data["frasa"])
    periksa_ringkas(args.media, ringkas)
    periksa_animasi(args.animasi, animasi)
    if args.media:
        periksa_sumber(args.media, sumber, data)


if __name__ == "__main__":
    main()
