#!/usr/bin/env python3
"""Bandingkan satu proyek video dengan semua proyek lain.

Gagal jika proyek memuat media atau gambar yang sama persis dengan proyek lain tetapi
tidak berasal dari koleksi bersama, kode yang mirip dengan proyek lain, atau pilihan
bunyi koleksi yang sebagian besar sama dengan satu proyek lain.

Alasan yang sah ditulis di `mandiri.json` pada folder proyek:
{"media/narasi.wav": "Seri lanjutan memakai narator yang sama."}
Kunci boleh berupa path berkas atau "bunyi:NAMA-PROYEK".
"""
import argparse
from concurrent.futures import ThreadPoolExecutor
import hashlib
import json
import os
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[2]
SUARA = {".wav", ".mp3", ".flac", ".aac", ".ogg", ".m4a"}
FON = {".ttf", ".otf", ".woff", ".woff2"}
MEDIA = SUARA | {".png", ".jpg", ".jpeg", ".webp", ".svg", ".mp4", ".mov", ".webm", ".glb",
                 ".gltf", ".stl", ".blend", ".hdr", ".exr"}
KODE = {".rs", ".sksl", ".glsl", ".py"}
LEWAT = {"target", "output", "tinjauan", "node_modules", "__pycache__", "venv"}
RUNTUN = 6  # baris berurutan yang dibandingkan
BARIS_MIRIP = 40  # jumlah minimum baris yang sama pada satu berkas
BAGIAN_MIRIP = 0.3
BUNYI_MIRIP = 0.5
BUNYI_MINIMUM = 8
# Kode yang memang dibuat untuk disalin ke setiap proyek.
SAH = (ROOT / "cargo-fframes/templates", *sorted((ROOT / ".agents/skills").glob("*/assets")),
       ROOT / "scripts/aset-bersama/hypoverum/contoh",
       ROOT / "scripts/aset-bersama/inverium/contoh/mulai")


def berkas(folder: Path, akhiran: set[str], lewati: tuple[Path, ...] = ()) -> list[Path]:
    hasil = []
    for induk, subfolder, nama in os.walk(folder):
        p = Path(induk)
        subfolder[:] = [d for d in subfolder
                        if d not in LEWAT and not d.startswith(".") and p / d not in lewati]
        hasil += [p / n for n in nama if Path(n).suffix.lower() in akhiran]
    return sorted(hasil)


def sidik(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as f:
        while blok := f.read(1 << 20):
            h.update(blok)
    return h.hexdigest()


def proyek_lain(folder: Path, proyek: Path) -> list[Path]:
    """Folder kerja aktif dan arsip di `dari-project`, kecuali proyek yang diperiksa."""
    arsip = folder / "aset-bersama/dari-project"
    calon = [*folder.iterdir(), *(arsip.iterdir() if arsip.is_dir() else [])]
    return sorted(p for p in calon
                  if p.is_dir() and p.name not in {"aset-bersama", "aset-profil"} and p.name[0] not in "._"
                  and p.resolve() != proyek)


def baris(path: Path) -> list[str]:
    teks = path.read_text(encoding="utf-8", errors="replace").splitlines()
    rapi = ("".join(b.split()) for b in teks)
    return [b for b in rapi if len(b) > 3 and not b.startswith(("//", "#", "use"))]


def runtun(isi: list[str]) -> set[tuple[str, ...]]:
    return {tuple(isi[i:i + RUNTUN]) for i in range(len(isi) - RUNTUN + 1)}


def baris_sama(isi: list[str], acuan: set[tuple[str, ...]]) -> int:
    kena = set()
    for i in range(len(isi) - RUNTUN + 1):
        if tuple(isi[i:i + RUNTUN]) in acuan:
            kena.update(range(i, i + RUNTUN))
    return len(kena)


def runtun_folder(folder: Path, lewati: tuple[Path, ...] = ()) -> set[tuple[str, ...]]:
    return set().union(*(runtun(baris(b)) for b in berkas(folder, KODE, lewati)))


def periksa(proyek: Path, folder: Path, pustaka: list[Path], sah: tuple[Path, ...] = SAH) -> dict:
    proyek = proyek.resolve()
    koleksi = folder / "aset-bersama"
    lain = proyek_lain(folder, proyek)
    nama = {p: str(p.relative_to(folder)) for p in lain}

    milik = [p for p in berkas(proyek, MEDIA) if p.suffix.lower() not in FON]
    ukuran = {p: p.stat().st_size for p in milik}
    perlu = set(ukuran.values())
    bahan = {p: [b for b in berkas(p, MEDIA) if b.stat().st_size in perlu] for p in lain}
    bersama = [b for b in berkas(koleksi, MEDIA, (koleksi / "dari-project",))
               if b.stat().st_size in perlu]
    semua = [*milik, *bersama, *(b for isi in bahan.values() for b in isi)]
    with ThreadPoolExecutor(4) as kolam:
        hash_ = dict(zip(semua, kolam.map(sidik, semua)))
    hash_bersama = {hash_[b] for b in bersama}

    salinan, dari_koleksi = [], {}
    for p in milik:
        sama = [nama[q] for q in lain if any(hash_[b] == hash_[p] for b in bahan[q])]
        rel = str(p.relative_to(proyek))
        if hash_[p] in hash_bersama:
            for q in sama:
                if p.suffix.lower() in SUARA:
                    dari_koleksi.setdefault(q, []).append(rel)
        elif sama:
            salinan.append({"berkas": rel, "proyek": sama})

    bunyi = len({hash_[p] for p in milik if p.suffix.lower() in SUARA})
    pilihan = [{"proyek": q, "jumlah": len(isi), "dari": bunyi, "berkas": isi}
               for q, isi in sorted(dari_koleksi.items())
               if len(isi) >= BUNYI_MINIMUM and len(isi) >= BUNYI_MIRIP * bunyi]

    kode = []
    contoh = set().union(*(runtun_folder(d) for d in sah))
    acuan = {nama[q]: runtun_folder(q) - contoh for q in lain}
    isi_pustaka = set().union(*(runtun_folder(d, sah) for d in pustaka)) - contoh
    for p in berkas(proyek, KODE):
        isi = baris(p)
        for asal, kumpulan in [("pustaka", isi_pustaka), *acuan.items()]:
            n = baris_sama(isi, kumpulan)
            if n >= BARIS_MIRIP and n >= BAGIAN_MIRIP * len(isi):
                kode.append({"berkas": str(p.relative_to(proyek)), "asal": asal,
                             "baris_sama": n, "baris": len(isi)})
    return {"proyek": proyek.name, "dibandingkan": list(nama.values()), "media": len(milik),
            "salinan": salinan, "pilihan_bunyi": pilihan, "kode": kode}


def baca_alasan(proyek: Path) -> dict[str, str]:
    path = proyek / "mandiri.json"
    if not path.exists():
        return {}
    isi = json.loads(path.read_text(encoding="utf-8"))
    if not isinstance(isi, dict):
        raise ValueError(f"{path}: isi harus berupa objek JSON")
    return {k: v for k, v in isi.items() if isinstance(v, str) and v.strip()}


def temuan(laporan: dict) -> list[tuple[str, str]]:
    """Pasangan kunci alasan dan kalimat temuan."""
    hasil = [(s["berkas"], f"{s['berkas']} sama persis dengan berkas di {', '.join(s['proyek'])}")
             for s in laporan["salinan"]]
    hasil += [(f"bunyi:{p['proyek']}",
               f"{p['jumlah']} dari {p['dari']} bunyi juga dipakai di {p['proyek']}: "
               + ", ".join(Path(b).name for b in p["berkas"]))
              for p in laporan["pilihan_bunyi"]]
    for k in laporan["kode"]:
        saran = "Pakai modul pustaka." if k["asal"] == "pustaka" else "Tulis ulang atau pindahkan ke pustaka."
        hasil.append((k["berkas"], f"{k['baris_sama']} dari {k['baris']} baris {k['berkas']} "
                                   f"sama dengan {k['asal']}. {saran}"))
    return hasil


def main() -> int:
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("proyek", help="nama folder di projects/ atau path proyek")
    p.add_argument("--json", action="store_true", help="tulis laporan lengkap sebagai JSON")
    a = p.parse_args()
    folder = ROOT / "projects"
    proyek = folder / a.proyek if (folder / a.proyek).is_dir() else Path(a.proyek)
    if not proyek.is_dir():
        p.error(f"proyek tidak ditemukan: {a.proyek}")
    try:
        alasan = baca_alasan(proyek)
    except ValueError as e:
        p.error(str(e))
    laporan = periksa(proyek, folder, [ROOT / "scripts/aset-bersama"])
    daftar = temuan(laporan)
    gagal = [t for k, t in daftar if k not in alasan]
    if a.json:
        print(json.dumps({**laporan, "alasan": alasan, "gagal": gagal}, ensure_ascii=False, indent=2))
        return 1 if gagal else 0
    for k, t in daftar:
        print(f"ALASAN: {t}\n        {alasan[k]}" if k in alasan else f"GAGAL: {t}")
    print(f"{laporan['proyek']}: {laporan['media']} media dibandingkan dengan "
          f"{len(laporan['dibandingkan'])} proyek, {len(gagal)} temuan tanpa alasan.")
    return 1 if gagal else 0


if __name__ == "__main__":
    sys.exit(main())
