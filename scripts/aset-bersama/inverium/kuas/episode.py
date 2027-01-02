"""Bentuk isi `gambar/daftar.py`: adegan, lapisan latar dan pose satu episode."""
from dataclasses import dataclass, field
import re

from latar import LANTAI, Kamera, Latar
from lukis_tokoh import Cat, lukis

__all__ = ["LANTAI", "Adegan", "Cat", "Kamera", "Lapis", "Latar", "Pose", "lukis"]


@dataclass
class Lapis:
    """Satu kedalaman latar. `gambar(L)` melukis pada `Latar` yang sudah memakai kamera adegan.

    Kedalaman dihitung dari `z` dunia. Tanpa `z`, isi `dalam` sendiri: 0 berarti diam, misalnya langit.
    `tanah=True` untuk lantai atau laut yang membentang dari cakrawala ke kamera."""
    gambar: callable
    z: float | None = None
    dalam: float = 0.
    tanah: bool = False
    opsi: dict = field(default_factory=dict)  # masukan Latar khusus lapisan ini, misalnya kabut


@dataclass
class Adegan:
    """Kamera, cahaya dan latar yang dipakai bersama oleh semua pose di satu tempat."""
    kamera: Kamera
    matahari: tuple
    cat: dict = field(default_factory=dict)    # pilihan Cat untuk semua tokoh
    latar: dict = field(default_factory=dict)  # teduh, hangat, udara, kabut
    lebar: int = 1920                          # lebar lukisan latar; lebihkan sejauh kamera bergeser
    lapis: dict = field(default_factory=dict)  # nama: Lapis, dari belakang ke depan

    def dalam(self, z):
        """Geseran benda di kedalaman dunia `z` dibanding titik berdiri tokoh di z 0."""
        k = self.kamera
        return k.dalam((0, LANTAI, 0)) / k.dalam((0, LANTAI, z))


@dataclass
class Pose:
    """Satu gambar tokoh. Masukan selain `adegan` dan `tokoh` diteruskan ke `manusia.py`.

    `wajah_dari` menahan badan dari pose lain dan mengganti `bagian` wajahnya saja. Pakai untuk kedipan,
    lirikan dan raut. `titik` menamai sendi yang dicatat di `daftar.rs`; `ujung2.L` adalah ujung telunjuk kiri."""
    adegan: str
    tokoh: str
    letak: tuple = (0, 0, 0)
    hadap: float = 0.
    pose: dict = field(default_factory=dict)
    ekspresi: object = "tenang"
    lirik: tuple = (0, 0)
    kedip: float = 0.
    cat: dict = field(default_factory=dict)
    wajah_dari: str | None = None
    bagian: tuple = ("mata", "alis", "bibir")
    titik: dict = field(default_factory=dict)
    lain: dict = field(default_factory=dict)   # benda, telapak


def periksa(d):
    """Cari salah ketik sebelum Blender berjalan. Memberi daftar kalimat kesalahan."""
    salah = []
    for a, adegan in d.ADEGAN.items():
        salah += [f"Nama adegan {a!r} harus huruf kecil, angka atau garis bawah"] * (not re.fullmatch(r"[a-z][a-z0-9_]*", a))
        salah += [f"Nama lapisan {a}_{n} harus huruf kecil, angka atau garis bawah" for n in adegan.lapis if not re.fullmatch(r"[a-z0-9_]+", n)]
    keluaran = {f"{a}_{n}" for a, x in d.ADEGAN.items() for n in x.lapis}
    for n, p in d.POSE.items():
        salah += [f"Nama pose {n!r} harus huruf kecil, angka atau garis bawah"] * (not re.fullmatch(r"[a-z][a-z0-9_]*", n))
        salah += [f"Pose {n}: adegan {p.adegan!r} tidak ada"] * (p.adegan not in d.ADEGAN)
        salah += [f"Pose {n}: tokoh {p.tokoh!r} tidak ada di TOKOH"] * (p.tokoh not in d.TOKOH)
        salah += [f"Pose {n}: nama sama dengan lapisan latar"] * (n in keluaran)
        if p.wajah_dari:
            b = d.POSE.get(p.wajah_dari)
            if b is None or b.wajah_dari:
                salah.append(f"Pose {n}: wajah_dari {p.wajah_dari!r} harus pose utuh")
            elif (b.adegan, b.tokoh, b.letak, b.hadap, b.pose, b.lain) != (p.adegan, p.tokoh, p.letak, p.hadap, p.pose, p.lain):
                salah.append(f"Pose {n}: badan dan letaknya harus sama dengan {p.wajah_dari}")
    return salah


def sendi(data, nama):
    """Titik sendi dalam satuan kanvas. `ujung2.L` diperpanjang satu ruas dari sendi jari terakhir."""
    s = data["sendi2d"]
    if nama.startswith("ujung"):
        jari = nama[5:]
        a, b = (s[f"finger{jari[0]}-{i}{jari[1:]}"] for i in (2, 3))
        x = [2 * q - p for p, q in zip(a, b)]
    else:
        x = s[nama]
    return [round(v * 3 / 4, 1) for v in x[:2]]
