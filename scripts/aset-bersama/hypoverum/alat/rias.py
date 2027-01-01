"""Melukis wajah pada tokoh polos, mewarnai menurut waktu, dan memotong tepi kosong. rias.py [nama ...]

Hasilnya film/<nama>.png dan src/daftar.rs. Satu pose Blender bisa menjadi beberapa ekspresi tanpa dirender lagi.
"""
import json
import math
from pathlib import Path
import sys
import numpy as np, skia
try:
    import cv2
except ImportError:
    cv2 = None
import lokasi, daftar  # lokasi menambahkan folder daftar.py ke jalur impor
from tinta import *
from wajah import EKSPRESI, Muka, lukis


# Pengali sisi teduh dan sisi terang, warna garis tepi, dan arah datangnya cahaya (x ke kanan, y ke bawah).
CAHAYA = {
    "senja": ((.74, .56, .66), (1.05, .90, .72), "#ffb35c", (1, -.35)),
    "sorot": ((.42, .44, .60), (1.02, 1.0, .92), "#fff4cf", (.25, -1)),
    "api": ((.52, .36, .42), (1.08, .82, .60), "#ff9a3c", (-.7, .75)),
}
# Akhiran `:balik` mencerminkan arah cahaya, misalnya `api:balik` untuk api di kanan tokoh.
WAKTU = ("netral", "siang", "malam", *CAHAYA, *(f"{k}:balik" for k in CAHAYA))


def warnai(im, waktu, tepi=6):
    """`siang` hangat, `malam` kebiruan, `netral` tanpa perubahan. Kulit putih tetap terang supaya wajah mudah dibaca.

    `senja`, `sorot`, dan `api` meredupkan sisi yang jauh dari sumber cahaya, lalu memberi garis terang selebar
    `tepi` piksel di dalam kontur sisi yang menghadap sumbernya.
    """
    a = im.astype(np.float32); al = a[..., 3:] / 255; q = np.where(al > 0, a[..., :3] / np.maximum(al, 1e-3), 0) / 255
    if waktu == "malam":
        p = np.clip((q.min(-1, keepdims=True) - .55) / .4, 0, 1); kali_ = np.array([.74, .76, .97]) * (1 - p) + np.array([.93, .97, 1.0]) * p; gr = q @ np.array([.3, .59, .11]); q = np.clip(gr[..., None] + (q - gr[..., None]) * 1.16, 0, 1) * kali_; h = np.linspace(0, 1, len(q))[:, None, None]; q *= 1 - h * .16
    elif waktu == "siang": q = np.clip(q * np.array([1.03, 1.01, .95]) + .01, 0, 1)
    elif (dasar := waktu.removesuffix(":balik")) in CAHAYA:
        teduh, terang, garis, (dx, dy) = CAHAYA[dasar]; dx = -dx if waktu != dasar else dx; padat = al[..., 0] > .5; ys, xs = np.nonzero(padat)
        u = (np.arange(q.shape[1]) - xs.mean()) / max(np.ptp(xs), 1) * 2; v = (np.arange(q.shape[0]) - ys.mean()) / max(np.ptp(ys), 1) * 2
        d = math.hypot(dx, dy); t = (u[None] * dx + v[:, None] * dy) / d; t = np.clip((t + .22 + .05 * np.sin(v[:, None] * 5)) / .02 + .5, 0, 1)[..., None]  # dua nada bertepi tegas
        # Kulit putih hanya menerima sebagian warna teduh, jadi raut tetap terbaca.
        p = np.clip((q.min(-1, keepdims=True) - .55) / .4, 0, 1); k = np.array(teduh) * (1 - t) + np.array(terang) * t; k = k + (1 - (1 - np.minimum(k, 1)) * .34 - k) * p; q = np.clip(q * k, 0, 1)
        # Garis tepi: bidang di dalam kontur tinta yang hilang jika siluetnya digeser dari arah cahaya.
        lum = q @ np.array([.3, .59, .11])
        if cv2 is not None:
            dalam = cv2.distanceTransform(np.pad(padat.astype(np.uint8), 1), cv2.DIST_L2, cv2.DIST_MASK_PRECISE)[1:-1, 1:-1]
            halus = cv2.GaussianBlur(dalam, (0, 0), sigmaX=tepi * .4, borderType=cv2.BORDER_REFLECT)
            gx = cv2.Sobel(halus, cv2.CV_32F, 1, 0, ksize=1, scale=0.5)
            gy = cv2.Sobel(halus, cv2.CV_32F, 0, 1, ksize=1, scale=0.5)
            tinta = cv2.GaussianBlur((lum < .13).astype(np.float32), (0, 0), sigmaX=tepi * .25, borderType=cv2.BORDER_REFLECT)
        else:
            from scipy.ndimage import distance_transform_edt, gaussian_filter
            dalam = distance_transform_edt(np.pad(padat, 1))[1:-1, 1:-1]; gy, gx = np.gradient(gaussian_filter(dalam, tepi * .4))
            tinta = gaussian_filter((lum < .13).astype(np.float32), tepi * .25)
        hadap = np.clip((-(gx * dx + gy * dy) / d - .35) / .25, 0, 1)
        g = hadap * np.clip((tepi * 3.6 - dalam) / 1.5 + .5, 0, 1) * np.clip((dalam - tepi * .7) / 1.5, 0, 1) * np.clip(1.2 - tinta * 1.4, 0, 1)
        q += (np.array(rgb(garis)) / 255 - q) * (g * .92)[..., None]
    a[..., :3] = np.clip(q, 0, 1) * 255 * al; return a.astype(np.uint8)


# WAJAH menghasilkan satu ekspresi tetap. AKTING menyiapkan kepala polos
# beserta patokannya untuk semua perubahan ekspresi dalam bidikan.
TETAP = getattr(daftar, "WAJAH", {})
AKTING = getattr(daftar, "AKTING", {})

# Nilai awal dalam koordinat kepala, sebelum koreksi jarak kamera.
LETAK = {
    "curiga": ((-.10, .08), .90),
    "senyum": ((-.10, .08), .90),
    "angkuh": ((-.14, .24), .86),
    "girang": ((-.16, .04), .90),
    "syok": ((.04, .20), .78),
    "murka": ((-.15, 0.), .80),
}


def pas_raut(im, d, nama, x, y, k, tebal):
    """Cari pergeseran terkecil di bawah poni. Pakai satu letak untuk kedua variasi raut."""
    # Ukur hanya wilayah kepala pada resolusi tetap, juga untuk bidikan dekat.
    r = d["r"]
    cx, cy = d["kepala"]
    radius, pusat = 80, 144
    skala = radius / r
    sisi = 2 * pusat + 1
    sf = skia.Surface(sisi, sisi)
    c = sf.getCanvas()
    c.clear(0)
    c.save()
    c.translate(pusat, pusat)
    c.scale(skala, skala)
    c.drawImage(im, -cx, -cy)
    c.restore()
    b = sf.makeImageSnapshot().toarray(colorType=skia.kRGBA_8888_ColorType)
    terang_mask = (b[..., :3].min(2) >= 145) & (b[..., 3] >= 240)
    if cv2 is not None:
        _, bidang = cv2.connectedComponents(terang_mask.astype(np.uint8), connectivity=4)
        tengah = bidang[pusat, pusat]
        if not tengah:
            return x, y, k
        salib = cv2.getStructuringElement(cv2.MORPH_CROSS, (3, 3))
        muka = cv2.erode((bidang == tengah).astype(np.uint8), salib, iterations=2).astype(bool)
        muka_pad = np.pad(muka.astype(np.float32), 18)
    else:
        from scipy.ndimage import binary_erosion, label
        from scipy.signal import correlate
        bidang, _ = label(terang_mask)
        tengah = bidang[pusat, pusat]
        if not tengah:
            return x, y, k
        muka = binary_erosion(bidang == tengah, iterations=2)
    dy, dx = np.mgrid[-18:19, -18:19]
    biaya = (dx * dx + dy * dy) / radius ** 2
    terbaik = float("inf")
    for faktor in (1., .94, .88, .82, .76, .70, .64):
        susut = (1 - faktor) ** 2 * 3
        if susut >= terbaik:
            break
        c.clear(0)
        for v in (0, 1):
            m = Muka(c, pusat + (x - cx) * skala, pusat + (y - cy) * skala,
                     radius * k * faktor, d["miring"], tebal=tebal, warna_kumis=d["kumis"])
            lukis(nama, m, v)
        tinta = sf.makeImageSnapshot().toarray()[..., 3] >= 64
        if faktor == 1 and not (tinta & ~muka).any():
            return x, y, k
        # Korelasi menghitung luas tinta yang tetap di muka untuk setiap pergeseran.
        if cv2 is not None:
            masuk_grid = cv2.matchTemplate(muka_pad, tinta.astype(np.float32), cv2.TM_CCORR)
            luar = tinta.sum() - np.rint(masuk_grid)
        else:
            masuk = correlate(muka.astype(float), tinta.astype(float), mode="same", method="fft")
            luar = tinta.sum() - np.rint(masuk[pusat + dy, pusat + dx])
        skor = biaya + susut + 30 * luar / max(1, tinta.sum())
        i = np.unravel_index(skor.argmin(), skor.shape)
        if skor[i] < terbaik:
            terbaik = skor[i]
            hasil = x + dx[i] / skala, y + dy[i] / skala, k * faktor
    return hasil


def kerja(nama):
    if nama in AKTING:
        pose, waktu, (gx, gy), k = AKTING[nama]
    else:
        pose, ekspresi, v, waktu, *letak = TETAP[nama]
        raut = ekspresi.removesuffix(":tanpa_mata")
        (gx, gy), k = letak or LETAK.get(raut, ((0., .08), .90))

    berkas = Path(lokasi.POLOS) / pose.replace(":", "_")
    d = json.loads(berkas.with_suffix(".json").read_text())
    im = skia.Image.open(str(berkas.with_suffix(".png")))
    sf = skia.Surface.MakeRaster(skia.ImageInfo.MakeN32Premul(im.width(), im.height()))
    c = sf.getCanvas()
    c.drawImage(im, 0, 0)
    polos = nama in TETAP and ekspresi.endswith(":tanpa_mata"); mata = {}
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
        tebal = 1.30 if r < 150 else 1.12
        if not letak and raut in EKSPRESI:
            x, y, k = pas_raut(im, d, raut, x, y, k, tebal)
        muka = Muka(c, x, y, r * k, d["miring"], tebal=tebal, warna_kumis=d["kumis"], tanpa_mata=polos)
        lukis(raut, muka, v)
        if polos: mata = dict(zip(("mata_kiri", "mata_kanan"), sorted(muka.mata)))

    b = sf.makeImageSnapshot().toarray(colorType=skia.kRGBA_8888_ColorType)
    al = b[..., 3:].astype(np.float32) / 255
    b = np.dstack([(b[..., :3] * al).astype(np.uint8), b[..., 3]])
    b = warnai(b, waktu, max(3, r * .022))
    ys, xs = np.nonzero(b[..., 3] > 4)
    y0, y1 = max(ys.min() - 3, 0), ys.max() + 4
    x0, x1 = max(xs.min() - 3, 0), xs.max() + 4
    b = np.ascontiguousarray(b[y0:y1, x0:x1])
    skia.Image.fromarray(b, colorType=skia.kRGBA_8888_ColorType).save(f"{lokasi.FILM}/{nama}.png", skia.kPNG)
    titik = {a: (p[0] - x0, p[1] - y0) for a, p in d["titik"].items()}
    titik |= {a: (p[0] - x0, p[1] - y0, p[2]) for a, p in mata.items()}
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
            waktu_enum = waktu.removesuffix(":balik").title()
            baris.append(f"pub const {kode}: Tokoh = Tokoh {{ lembar: {lembar}, "
                         f"kepala: Kepala {{ pusat: [{x}, {y}], r: {r}, "
                         f"miring: {miring}, kumis: {warna}, waktu: Waktu::{waktu_enum} }} }};")
        else:
            baris.append(f"pub const {kode}: Lembar = {lembar};")
        for t, p in q[5].items():
            if len(p) == 3:
                baris.append(f"/// Pusat dan jari-jari {t} pada gambar {nama}.\npub const {kode}_{t.upper()}: [f32; 3] = [{p[0]:.1f}, {p[1]:.1f}, {p[2]:.1f}];")
                continue
            baris.append(f"/// Titik {t} pada gambar {nama}.\npub const {kode}_{t.upper()}: (f32, f32) = ({p[0]:.1f}, {p[1]:.1f});")
    (Path(lokasi.PROYEK) / "src/daftar.rs").write_text("\n".join(baris) + "\n")


if __name__ == "__main__":
    from multiprocessing import Pool
    if TETAP.keys() & AKTING.keys():
        sys.exit("Pilih hanya satu jenis untuk setiap nama gambar di WAJAH dan AKTING.")
    for nama, (_, waktu, _, k) in AKTING.items():
        if waktu not in WAKTU or not (math.isfinite(k) and k > 0):
            sys.exit(f"Periksa waktu dan skala kepala di AKTING untuk {nama}.")
    for nama, (_, _, _, waktu, *_) in TETAP.items():
        if waktu not in WAKTU: sys.exit(f"Cahaya {waktu} pada {nama} tidak dikenal. Pilihan: {', '.join(WAKTU)}")
    cache = Path(lokasi.POLOS) / "daftar.json"
    aktif = {**TETAP, **AKTING}
    pilihan = lokasi.pilih(aktif, sys.argv[1:] or None, "Wajah")
    ukuran = {}
    if sys.argv[1:] and cache.exists():
        ukuran = {nama: data for nama, data in json.loads(cache.read_text()).items() if nama in aktif}
    if len(pilihan) == 1:
        nama, *hasil = kerja(pilihan[0])
        ukuran[nama] = hasil
    else:
        with Pool(min(3, len(pilihan))) as p:
            for nama, *hasil in p.map(kerja, pilihan, 1):
                ukuran[nama] = hasil
    cache.write_text(json.dumps(ukuran))
    tulis_daftar(ukuran)
