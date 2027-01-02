"""Jalankan tahap gambar satu episode dari `gambar/daftar.py`. Dipanggil oleh gambar.sh."""
import argparse
from concurrent.futures import ThreadPoolExecutor
import hashlib
import importlib.util
import json
import os
from pathlib import Path
import re
import shutil
import subprocess
import sys
import tomllib

import cv2
import numpy as np

ALAT = Path(__file__).resolve().parents[1]
sys.path[:0] = [str(ALAT / "kuas"), str(ALAT / "blender")]
import derau
from episode import LANTAI, Cat, Kamera, Latar, lukis, periksa, sendi
from lukis_tokoh import ganti_wajah

UMPAN = ("id", "normal", "cahaya", "jarak")


def muat(proyek):
    """Muat daftar.py. Berkas pendamping di folder `gambar/` dapat diimpor langsung."""
    sumber = proyek / "gambar/daftar.py"
    if not sumber.is_file():
        sys.exit(f"Tidak ada {sumber}")
    sys.path.insert(0, str(sumber.parent))
    spec = importlib.util.spec_from_file_location("daftar", sumber)
    d = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(d)
    for n in ("TOKOH", "ADEGAN", "POSE"):
        if not hasattr(d, n):
            sys.exit(f"{sumber} harus berisi {n}")
    d.WARNA = getattr(d, "WARNA", {})
    if salah := periksa(d):
        sys.exit("\n".join(salah))
    return d


def mulai(proyek):
    """Hubungkan proyek baru dari `just new` ke pustaka dan isi dengan satu adegan kecil yang sudah berjalan."""
    cargo = proyek / "Cargo.toml"
    if not cargo.is_file() or cargo.is_symlink():
        sys.exit(f"Tidak ada {cargo}. Jalankan just new lebih dahulu.")
    isi = cargo.read_text()
    if re.search(r"^inverium\s*=", isi, re.M) or (proyek / "gambar/daftar.py").exists():
        sys.exit("Proyek ini sudah berisi Inverium. Tahap mulai hanya untuk proyek baru.")
    for nama in ("src", "gambar", "gambar/daftar.py", "src/daftar.rs", "src/lib.rs", "src/main.rs"):
        if (proyek / nama).is_symlink():
            sys.exit(f"Tahap mulai tidak boleh mengganti tautan {nama}.")
    templat = baca(proyek / ".templat.json")
    for nama in ("src/lib.rs", "src/main.rs", "src/daftar.rs"):
        sumber = proyek / nama
        if sumber.exists() and (nama == "src/daftar.rs" or sidik(sumber) != templat.get(nama)):
            sys.exit(f"{nama} bukan templat awal. Pertahankan proyek ini dan gunakan just new untuk proyek baru.")
    manifest = tomllib.loads(isi)
    paket = manifest.get("package", {}).get("name")
    if not paket or "[dependencies]\n" not in isi:
        sys.exit("Periksa nama paket dan bagian [dependencies] di Cargo.toml.")
    skia = manifest["dependencies"].get("fframes_skia_renderer")
    fitur = skia.get("features", []) if isinstance(skia, dict) else []
    if not {"metal", "vulkan"}.intersection(fitur):
        sys.exit("Templat Inverium memerlukan Skia. Gunakan --backend skia-metal atau --backend skia-vulkan.")
    if "cli" not in fitur:
        sys.exit('Tambahkan "cli" ke features fframes_skia_renderer di Cargo.toml sebelum menjalankan mulai.')
    krat = paket.replace("-", "_")
    pustaka = os.path.relpath(ALAT, proyek)
    for x in ("src", "gambar", "film", "media", "output"):
        (proyek / x).mkdir(exist_ok=True)
    cargo.write_text(isi.replace("[dependencies]\n", f'[dependencies]\ninverium = {{ path = "{pustaka}" }}\n', 1))
    contoh = ALAT / "contoh/mulai"
    shutil.copy(contoh / "daftar.py", proyek / "gambar/daftar.py")
    shutil.copy(contoh / "lib.rs", proyek / "src/lib.rs")
    (proyek / "src/main.rs").write_text((contoh / "main.rs").read_text().replace("NAMA_KRAT", krat))
    print(f"MULAI {proyek.name}. Sunting gambar/daftar.py, lalu jalankan tahap semua.")


def sidik(*isi):
    h = hashlib.sha256()
    for x in isi:
        h.update(x.read_bytes() if isinstance(x, Path) else json.dumps(x, sort_keys=True, default=str).encode())
    return h.hexdigest()


def baca(p):
    return json.loads(p.read_text()) if p.is_file() else {}


def tulis(p, d):
    """Ganti berkas sekaligus supaya proses yang terputus tidak meninggalkan JSON separuh."""
    q = p.with_suffix(".baru")
    q.write_text(json.dumps(d, indent=1, sort_keys=True))
    os.replace(q, p)


def masukan(d, n):
    """Masukan `manusia.py` untuk satu pose."""
    p = d.POSE[n]
    a = d.ADEGAN[p.adegan]
    return a.kamera.bidikan(n, d.TOKOH[p.tokoh], p.letak, hadap=p.hadap, pose=p.pose, ekspresi=p.ekspresi,
                            lirik=p.lirik, matahari=a.matahari, **(dict(kedip=p.kedip) if p.kedip else {}), **p.lain)


def sidik_umpan(d, n):
    return sidik(masukan(d, n), ALAT / "blender/manusia.py", ALAT / "blender/rangka.py")


def utuh(umpan, n):
    return all((umpan / f"{n}_{j}.png").is_file() for j in UMPAN) and (umpan / f"{n}.json").is_file()


def tahap_pose(d, proyek, nama, jumlah):
    """Blender untuk pose yang berubah saja, paling banyak dua proses."""
    umpan = proyek / "gambar/umpan"
    umpan.mkdir(exist_ok=True)
    catatan = umpan / "sidik.json"
    lama = baca(catatan)
    kerja = [n for n in nama if lama.get(n) != sidik_umpan(d, n) or not utuh(umpan, n)]
    print(f"POSE {len(kerja)} dirender, {len(nama) - len(kerja)} tidak berubah", flush=True)
    if not kerja:
        return
    blender = os.environ.get("BLENDER") or shutil.which("blender") or "/Applications/Blender.app/Contents/MacOS/Blender"
    for n in kerja:
        lama.pop(n, None)
        (umpan / f"{n}.json").unlink(missing_ok=True)
    tulis(catatan, lama)

    def jalan(i):
        bagian = kerja[i::jumlah]
        if not bagian:
            return None
        daftar, log = umpan / f"kerja_{i}.json", umpan / f"blender_{i}.log"
        daftar.write_text(json.dumps([masukan(d, n) for n in bagian]))
        with log.open("w") as f:
            kode = subprocess.run([blender, "-b", "-t", "4", "--factory-startup", "--python-exit-code", "1", "-P",
                                   str(ALAT / "blender/manusia.py"), "--", str(daftar), str(umpan)], stdout=f, stderr=subprocess.STDOUT).returncode
        daftar.unlink()
        return None if kode == 0 else f"kode {kode}, {log}\n" + "\n".join(log.read_text().splitlines()[-25:])

    with ThreadPoolExecutor(jumlah) as ex:
        gagal = [x for x in ex.map(jalan, range(jumlah)) if x]
    # JSON ditulis sebelum PNG, jadi pose yang terputus di tengah tidak dicatat selesai.
    for n in kerja:
        if not gagal and utuh(umpan, n):
            lama[n] = sidik_umpan(d, n)
    tulis(catatan, lama)
    if gagal:
        sys.exit("Blender gagal:\n" + "\n".join(gagal))
    if subprocess.run([sys.executable, str(ALAT / "kuas/periksa_tokoh.py"), str(umpan), *kerja]).returncode:
        print("PERIKSA baris GAGAL di atas pada ukuran penuh sebelum memakai gambarnya.", flush=True)


def simpan(a, tujuan):
    q = np.clip(a, 0, 1)
    al = q[..., 3:]
    warna = np.where(al > 0, q[..., :3] / np.maximum(al, 1e-4), 0).clip(0, 1)
    if not cv2.imwrite(str(tujuan), (np.dstack([warna[..., ::-1], al]) * 255 + .5).astype(np.uint8)):
        sys.exit(f"Tidak dapat menulis {tujuan}")


def cat_pose(d, n):
    p = d.POSE[n]
    return {**d.WARNA.get(p.tokoh, {}), **d.ADEGAN[p.adegan].cat, **p.cat}


def tahap_tokoh(d, proyek, nama):
    """Lukis di kanvas penuh agar butir menempel ke kertas, lalu potong pada kelipatan 4 piksel."""
    umpan, film = proyek / "gambar/umpan", proyek / "film"
    catatan = umpan / "lukisan.json"
    lama = baca(catatan)
    alat = [ALAT / "kuas" / f"{x}.py" for x in ("lukis_tokoh", "serat", "tinta", "kuas")]
    sah = baca(umpan / "sidik.json")
    for n in nama:
        p = d.POSE[n]
        asal = [n] + ([p.wajah_dari] if p.wajah_dari else [])
        for x in asal:
            if sah.get(x) != sidik_umpan(d, x) or not utuh(umpan, x):
                sys.exit(f"Umpan {x} belum sesuai daftar. Jalankan tahap pose lebih dahulu.")
        tanda = sidik([sah[x] for x in asal], [cat_pose(d, x) for x in asal], p.bagian, p.titik, *alat, Path(__file__), ALAT / "kuas/episode.py")
        if lama.get(n, {}).get("sidik") == tanda and (film / f"tokoh_{n}.png").is_file():
            continue
        k, data = lukis(umpan, n, Cat(**cat_pose(d, n)))
        if p.wajah_dari:
            b, data_b = lukis(umpan, p.wajah_dari, Cat(**cat_pose(d, p.wajah_dari)))
            k.a = ganti_wajah(b.a, k.a, [data_b, data], p.bagian)
        ys, xs = np.where(k.a[..., 3] > .004)
        if not len(ys):
            sys.exit(f"Pose {n} kosong. Periksa kamera dan letak.")
        x0, y0 = int(xs.min()) // 4 * 4, int(ys.min()) // 4 * 4
        simpan(k.a[y0:ys.max() + 1, x0:xs.max() + 1], film / f"tokoh_{n}.png")
        lama[n] = dict(sidik=tanda, letak=[x0 * 3 // 4, y0 * 3 // 4], titik={t: sendi(data, s) for t, s in p.titik.items()})
        tulis(catatan, lama)
        print("TOKOH", n, flush=True)


def tahap_latar(d, proyek, nama):
    for i, (a, n) in enumerate((a, n) for a, x in d.ADEGAN.items() for n in x.lapis):
        if f"{a}_{n}" not in nama and a not in nama:
            continue
        adegan = d.ADEGAN[a]
        lapis, k = adegan.lapis[n], adegan.kamera
        lebar = Kamera(k.tuju, k.skala, k.jarak, k.dongak, (adegan.lebar, k.ukuran[1]))
        # Benih dari nama, jadi menambah lapisan tidak mengubah lukisan lain.
        benih = int(sidik(f"{a}_{n}")[:6], 16) % 9973
        L = Latar(lebar, **{"matahari": adegan.matahari, "benih": benih, **adegan.latar, **lapis.opsi})
        lapis.gambar(L)
        simpan(L.k.a, proyek / "film" / f"{a}_{n}.png")
        print("LATAR", f"{a}_{n}", flush=True)


def tulis_daftar(tujuan, isi):
    """Pertahankan sumber buatan tangan dan perubahan manual pada daftar otomatis."""
    penanda = "// Sidik daftar: "
    baru = isi + penanda + hashlib.sha256(isi.encode()).hexdigest() + "\n"
    if tujuan.is_symlink() or tujuan.parent.is_symlink():
        sys.exit(f"Tautan tidak boleh diganti: {tujuan}")
    if tujuan.is_file():
        lama = tujuan.read_text()
        if lama == baru:
            return
        sumber, tanda, nilai = lama.rpartition(penanda)
        # Daftar versi lama memiliki kepala yang sama tanpa sidik di akhir.
        otomatis = lama.startswith(isi.partition("\n")[0] + "\n")
        if not otomatis or (tanda and nilai.strip() != hashlib.sha256(sumber.encode()).hexdigest()):
            sys.exit(f"Pertahankan suntingan di {tujuan}. Pindahkan kode manual sebelum membuat ulang daftar.")
    tujuan.write_text(baru)


def rust(d, proyek):
    """Tulis letak, kedalaman dan titik kontak ke src/daftar.rs, satu-satunya sumber angka untuk adegan."""
    lukisan = baca(proyek / "gambar/umpan/lukisan.json")
    o = ["// Dibuat oleh scripts/aset-bersama/inverium/alat/gambar.sh. Ubah gambar/daftar.py.", "#![allow(dead_code)]", "use inverium::{Dalam, Lukisan};", ""]
    semua = []

    def tambah(nama, berkas, x, y, dalam):
        semua.append(nama)
        o.append(f'pub const {nama}: Lukisan = Lukisan {{ berkas: "{berkas}", x: {x:.1f}, y: {y:.1f}, dalam: {dalam} }};')

    for a, x in d.ADEGAN.items():
        for n, l in x.lapis.items():
            if l.tanah:
                tapak = x.kamera.titik((0, LANTAI, 0))[0, 1]
                dalam = f"Dalam::Tanah {{ cakrawala: {x.kamera.cakrawala:.2f}, tapak: {tapak:.2f} }}"
            else:
                dalam = f"Dalam::Rata({x.dalam(l.z) if l.z is not None else l.dalam:.4f})"
            tambah(f"{a}_{n}".upper(), f"{a}_{n}.png", -(x.lebar - 1920) / 2, 0, dalam)
    for n, p in d.POSE.items():
        if n not in lukisan:
            continue
        x, y = lukisan[n]["letak"]
        tambah(n.upper(), f"tokoh_{n}.png", x, y, f"Dalam::Rata({d.ADEGAN[p.adegan].dalam(p.letak[2]):.4f})")
        for t, (tx, ty) in lukisan[n]["titik"].items():
            o.append(f"pub const {n.upper()}_{t.upper()}: (f32, f32) = ({tx:.1f}, {ty:.1f});")
    o.append(f"/// Untuk `Film::periksa`.\npub const SEMUA: &[Lukisan] = &[{', '.join(semua)}];")
    tujuan = proyek / "src/daftar.rs"
    tulis_daftar(tujuan, "\n".join(o) + "\n")
    belum = [n for n in d.POSE if n not in lukisan]
    print(f"DAFTAR {len(semua)} gambar di {tujuan}" + (f", belum dilukis: {', '.join(belum)}" if belum else ""))


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("proyek", type=Path)
    p.add_argument("tahap", choices=("mulai", "cek", "pose", "tokoh", "latar", "semua"))
    p.add_argument("nama", nargs="*", help="Nama pose, adegan atau lapisan. Kosong berarti semua.")
    a = p.parse_args()
    proyek = a.proyek.resolve()
    if a.tahap == "mulai":
        mulai(proyek)
        return
    d = muat(proyek)
    lapisan = [f"{x}_{n}" for x, y in d.ADEGAN.items() for n in y.lapis]
    if asing := [n for n in a.nama if n not in (*d.POSE, *d.ADEGAN, *lapisan)]:
        sys.exit(f"Tidak ada di daftar.py: {', '.join(asing)}")
    pose = [n for n, x in d.POSE.items() if not a.nama or n in a.nama or x.adegan in a.nama]
    # Pose dasar ikut dikerjakan karena badannya dipakai.
    pose += [b for b in dict.fromkeys(d.POSE[n].wajah_dari for n in pose) if b and b not in pose]
    if a.tahap == "cek":
        print(f"{len(d.POSE)} pose, {len(lapisan)} lapisan, {len(d.ADEGAN)} adegan")
        return
    for x in ("film", "src"):
        (proyek / x).mkdir(exist_ok=True)
    if a.tahap in ("pose", "semua"):
        tahap_pose(d, proyek, pose, max(1, min(2, int(os.environ.get("INVERIUM_BLENDER", 2)))))
    if a.tahap in ("tokoh", "semua"):
        tahap_tokoh(d, proyek, pose)
    if a.tahap in ("latar", "semua"):
        tahap_latar(d, proyek, a.nama or lapisan)
        if not (proyek / "media/derau.png").is_file():
            (proyek / "media").mkdir(exist_ok=True)
            derau.tulis(proyek / "media/derau.png", int(sidik(proyek.name)[:6], 16) % 9973)
    rust(d, proyek)


if __name__ == "__main__":
    main()
