"""Folder proyek yang sedang digambar. `gambar.sh` mengisi HYPOVERUM_PROYEK."""
import importlib, os, sys

PROYEK = os.path.abspath(os.environ["HYPOVERUM_PROYEK"])
GAMBAR = f"{PROYEK}/gambar"  # daftar.py dan modul tambahan milik episode
KAIN, POLOS, FILM = f"{GAMBAR}/kain", f"{GAMBAR}/polos", f"{PROYEK}/film"
HURUF = f"{PROYEK}/media/Montserrat-Black.ttf"
sys.path.append(GAMBAR)
for d in (KAIN, POLOS, FILM): os.makedirs(d, exist_ok=True)


def episode(nama):
    """Modul milik episode, atau None jika proyek tidak memilikinya."""
    return importlib.import_module(nama) if os.path.exists(f"{GAMBAR}/{nama}.py") else None


def pilih(semua, diminta, jenis):
    """Tanpa daftar, gambar semua aset. Daftar kosong melewati tahap ini."""
    if diminta is None:
        return list(semua)
    salah = [n for n in diminta if n not in semua]
    if salah:
        sys.exit(f"{jenis} tidak dikenal: {', '.join(salah)}. Pilihan: {', '.join(semua)}")
    return list(diminta)


def _kerja(tugas):
    fungsi, *argumen = tugas
    fungsi(*argumen)


def gambar(kerja, jenis):
    """Nama di baris perintah menggantikan pilihan episode untuk satu tahap."""
    from multiprocessing import Pool
    import daftar

    nama = sys.argv[1:] or getattr(daftar, jenis.upper(), None)
    pilihan = pilih(kerja, nama, jenis)
    if pilihan:
        with Pool(min(3, len(pilihan))) as pekerja:
            pekerja.map(_kerja, [kerja[n] for n in pilihan], 1)
