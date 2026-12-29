"""Melukis wajah pada tokoh polos, mewarnai menurut waktu, dan memotong tepi kosong. rias.py [nama ...]

Hasilnya film/<nama>.png dan src/daftar.rs. Satu pose Blender bisa menjadi beberapa ekspresi tanpa dirender lagi.
"""
import json
import math
from pathlib import Path
import sys
import numpy as np, skia
import lokasi, daftar  # lokasi menambahkan folder daftar.py ke jalur impor
from tinta import *
from wajah import Muka, lukis


def warnai(im, waktu):
    """`siang` hangat, `malam` kebiruan, `netral` tanpa perubahan. Kulit putih tetap terang supaya wajah mudah dibaca."""
    a = im.astype(np.float32); al = a[..., 3:] / 255; q = np.where(al > 0, a[..., :3] / np.maximum(al, 1e-3), 0) / 255
    if waktu == "malam":
        p = np.clip((q.min(-1, keepdims=True) - .55) / .4, 0, 1); kali_ = np.array([.74, .76, .97]) * (1 - p) + np.array([.93, .97, 1.0]) * p; gr = q @ np.array([.3, .59, .11]); q = np.clip(gr[..., None] + (q - gr[..., None]) * 1.16, 0, 1) * kali_; h = np.linspace(0, 1, len(q))[:, None, None]; q *= 1 - h * .16
    elif waktu == "siang": q = np.clip(q * np.array([1.03, 1.01, .95]) + .01, 0, 1)
    a[..., :3] = np.clip(q, 0, 1) * 255 * al; return a.astype(np.uint8)


# WAJAH menghasilkan satu ekspresi tetap. AKTING menyiapkan kepala polos
# beserta patokannya untuk semua perubahan ekspresi dalam bidikan.
TETAP = getattr(daftar, "WAJAH", {})
AKTING = getattr(daftar, "AKTING", {})


def kerja(nama):
    if nama in AKTING:
        pose, waktu, (gx, gy), k = AKTING[nama]
    else:
        pose, ekspresi, v, waktu, (gx, gy), k = TETAP[nama]

    berkas = Path(lokasi.POLOS) / pose.replace(":", "_")
    d = json.loads(berkas.with_suffix(".json").read_text())
    im = skia.Image.open(str(berkas.with_suffix(".png")))
    sf = skia.Surface.MakeRaster(skia.ImageInfo.MakeN32Premul(im.width(), im.height()))
    c = sf.getCanvas()
    c.drawImage(im, 0, 0)
    if nama in TETAP:
        # Perbesar tinta ekspresi tetap sesuai jarak kamera.
        besar = 1.12 if d["dekat"] else 1.22
        k *= besar
        gx -= (besar - 1) * .30
        gy -= (besar - 1) * .10
    x, y = d["kepala"]
    r = d["r"]
    a = math.radians(d["miring"])
    x += (gx * math.cos(a) - gy * math.sin(a)) * r
    y += (gx * math.sin(a) + gy * math.cos(a)) * r
    if nama in TETAP:
        muka = Muka(c, x, y, r * k, d["miring"],
                    tebal=1.30 if r < 150 else 1.12, warna_kumis=d["kumis"])
        lukis(ekspresi, muka, v)

    b = sf.makeImageSnapshot().toarray(colorType=skia.kRGBA_8888_ColorType)
    al = b[..., 3:].astype(np.float32) / 255
    b = np.dstack([(b[..., :3] * al).astype(np.uint8), b[..., 3]])
    b = warnai(b, waktu)
    ys, xs = np.nonzero(b[..., 3] > 4)
    y0, y1 = max(ys.min() - 3, 0), ys.max() + 4
    x0, x1 = max(xs.min() - 3, 0), xs.max() + 4
    b = np.ascontiguousarray(b[y0:y1, x0:x1])
    skia.Image.fromarray(b, colorType=skia.kRGBA_8888_ColorType).save(f"{lokasi.FILM}/{nama}.png", skia.kPNG)
    titik = {a: (p[0] - x0, p[1] - y0) for a, p in d["titik"].items()}
    hasil = [nama, b.shape[1], b.shape[0], d["kaki"][0] - x0, d["kaki"][1] - y0, d["ppt"], titik]
    if nama in AKTING:
        hasil.append([x - x0, y - y0, r * k, d["miring"], d["kumis"], waktu])
    return hasil


def angka_kepala(v):
    """Cetak literal f32 tanpa nol tambahan. Akurasi patokan 0,001 piksel."""
    return str(np.float32(f"{v:.3f}"))


def tulis_daftar(ukuran):
    baris = ["//! Dibuat oleh `gambar.sh`: ukuran gambar, letak kaki, dan piksel per tinggi tokoh. Jangan disunting.",
             "#![allow(dead_code)]", "use hypoverum::Lembar;"]
    if AKTING:
        baris.append("use hypoverum::wajah::{Kepala, Tokoh, Waktu};")
    baris.append("")
    for nama in (*TETAP, *AKTING):
        if nama not in ukuran:
            continue
        q = ukuran[nama]
        if (nama in AKTING) != (len(q) == 7):
            sys.exit(f"Jenis gambar {nama} berubah. Jalankan tahap wajah untuk {nama}.")
        kode = nama.upper()
        lembar = (f'Lembar {{ berkas: "{nama}.png", w: {q[0]:.1f}, h: {q[1]:.1f}, '
                  f'ax: {q[2]:.1f}, ay: {q[3]:.1f}, ppt: {q[4]:.1f} }}')
        if nama in AKTING:
            x, y, r, miring, kumis, waktu = q[6]
            x, y, r, miring = map(angka_kepala, (x, y, r, miring))
            warna = f"Some({json.dumps(kumis)})" if kumis else "None"
            baris.append(f"pub const {kode}: Tokoh = Tokoh {{ lembar: {lembar}, "
                         f"kepala: Kepala {{ pusat: [{x}, {y}], r: {r}, "
                         f"miring: {miring}, kumis: {warna}, waktu: Waktu::{waktu.title()} }} }};")
        else:
            baris.append(f"pub const {kode}: Lembar = {lembar};")
        for t, p in q[5].items():
            baris.append(f"/// Titik {t} pada gambar {nama}.\npub const {kode}_{t.upper()}: (f32, f32) = ({p[0]:.1f}, {p[1]:.1f});")
    (Path(lokasi.PROYEK) / "src/daftar.rs").write_text("\n".join(baris) + "\n")


if __name__ == "__main__":
    from multiprocessing import Pool
    if TETAP.keys() & AKTING.keys():
        sys.exit("Pilih hanya satu jenis untuk setiap nama gambar di WAJAH dan AKTING.")
    for nama, (_, waktu, _, k) in AKTING.items():
        if waktu not in ("netral", "siang", "malam") or not (math.isfinite(k) and k > 0):
            sys.exit(f"Periksa waktu dan skala kepala di AKTING untuk {nama}.")
    cache = Path(lokasi.POLOS) / "daftar.json"
    aktif = {**TETAP, **AKTING}
    pilihan = lokasi.pilih(aktif, sys.argv[1:] or None, "Wajah")
    ukuran = {}
    if sys.argv[1:] and cache.exists():
        ukuran = {nama: data for nama, data in json.loads(cache.read_text()).items() if nama in aktif}
    with Pool(3) as p:
        for nama, *hasil in p.map(kerja, pilihan, 1):
            ukuran[nama] = hasil
    cache.write_text(json.dumps(ukuran))
    tulis_daftar(ukuran)
