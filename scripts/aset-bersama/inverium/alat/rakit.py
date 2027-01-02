"""Render film panjang per potongan, lalu sambung tanpa mengode ulang gambar.

Setiap potongan berjalan di proses baru, jadi memori hanya memuat gambar yang dipakai di potongan itu.
Suara dicampur sekali untuk seluruh film supaya sambungan tidak terdengar.

python3 rakit.py <proyek> [-o output/nama.mp4] [--detik 60] [--lanjut]"""
import argparse
import hashlib
import json
from pathlib import Path
import subprocess
import sys

BERSAMA = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(BERSAMA))
from kontrak import PROFIL, ekspor_terakhir

FPS = PROFIL["inverium"]["fps"]
GOP = FPS // 2


def sidik_masukan(akar):
    """Gunakan isi berkas, termasuk dependensi lokal yang versinya bisa tetap sama."""
    sidik = hashlib.sha256()
    repo = BERSAMA.parents[1]
    sumber = [akar, BERSAMA / "inverium", BERSAMA / "pustaka", *sorted(repo.glob("fframes*"))]
    sumber.extend(repo / nama for nama in ("media-dir-macro", "svgr-macro", "webvtt-parser"))
    for folder in sumber:
        pola = ["Cargo.toml", "Cargo.lock", "build.rs", "src/**/*"]
        if folder == akar:
            pola.extend(["film/**/*", "media/**/*"])
        for glob in pola:
            for path in sorted(folder.glob(glob)):
                if path.is_file():
                    sidik.update(str(path).encode() + b"\0")
                    with path.open("rb") as f:
                        sidik.update(hashlib.file_digest(f, "sha256").digest())
    for path in (Path(__file__), BERSAMA / "profil.rs", BERSAMA / "audio/produksi.rs", repo / "Cargo.toml"):
        sidik.update(path.read_bytes())
    return sidik.hexdigest()


def ekspor_baru(akar):
    nomor, _ = ekspor_terakhir(akar)
    return akar / "output" / f"{akar.name}-v{nomor + 1:02}.mp4"


def jalan(*a, cwd=None):
    """Kembalikan stdout. Log hanya ditampilkan bila perintah gagal."""
    r = subprocess.run([str(x) for x in a], cwd=cwd, capture_output=True, text=True)
    if r.returncode:
        sys.exit(f"Gagal: {' '.join(map(str, a))}\n{r.stderr[-4000:]}")
    return r.stdout


def hitung(p):
    """Jumlah paket gambar. Nol bila berkas rusak atau belum selesai."""
    r = subprocess.run(["ffprobe", "-v", "error", "-select_streams", "v:0", "-count_packets", "-show_entries", "stream=nb_read_packets",
                        "-of", "csv=p=0", str(p)], capture_output=True, text=True)
    jumlah = r.stdout.strip().strip(",")
    return int(jumlah) if r.returncode == 0 and jumlah.isdigit() else 0


def potong(panjang, detik):
    """Rentang frame [awal, akhir). Awal selalu kelipatan GOP."""
    n = max(GOP, round(detik * FPS / GOP) * GOP)
    return [(a, min(a + n, panjang)) for a in range(0, panjang, n)]


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("proyek", type=Path)
    p.add_argument("-o", "--output", type=Path, help="relatif terhadap proyek, baku output/<proyek>-vNN.mp4")
    p.add_argument("--detik", type=float, default=60)
    p.add_argument("--lanjut", action="store_true", help="pakai potongan lengkap dengan sumber yang sama")
    a = p.parse_args()
    akar = a.proyek.resolve()
    film = akar / a.output if a.output else ekspor_baru(akar)
    alat = ["cargo", "run", "--release", "--quiet", "--"]
    info = json.loads(jalan(*alat, "timeline", "--json", cwd=akar))
    if info["fps"] != FPS:
        sys.exit(f"Laju {info['fps']} fps. Inverium memakai {FPS} fps.")
    kerja = film.parent / ".potongan" / sidik_masukan(akar)
    kerja.mkdir(parents=True, exist_ok=True)
    bagian = []
    for i, (x, y) in enumerate(potong(info["duration_frames"], a.detik)):
        b = kerja / f"{i:03d}_{x}_{y}.mp4"
        bagian.append(b)
        if a.lanjut and b.is_file() and hitung(b) == y - x:
            print(f"LEWATI {b.name}", flush=True)
            continue
        jalan(*alat, "render", f"{x}..{y}", "-o", b, cwd=akar)
        if hitung(b) != y - x:
            sys.exit(f"{b.name}: {hitung(b)} frame, seharusnya {y - x}")
        print(f"POTONGAN {b.name}", flush=True)
    daftar = kerja / "daftar.txt"
    daftar.write_text("".join(f"file '{b.name}'\n" for b in bagian))
    suara, geser = [], []
    if info["audio"]:
        wav = kerja / "suara.wav"
        jalan(*alat, "audio", "render", "-o", wav, "--float", cwd=akar)
        suara = ["-i", wav, "-map", "1:a", "-c:a", "aac", "-b:a", "384k", "-ar", "48000"]
        # Muxer ffmpeg memundurkan gambar sebesar 1024 sampel pembuka AAC. Majukan supaya keduanya mulai di nol.
        geser = ["-itsoffset", -1024 / 48000]
    # Pindahkan hasil ke output hanya setelah pemeriksaan agar ekspor terputus tidak terpilih.
    hasil = kerja / "hasil.mp4"
    jalan("ffmpeg", "-v", "error", "-y", *geser, "-f", "concat", "-safe", "0", "-i", daftar, *suara,
          "-map", "0:v", "-c:v", "copy", "-movflags", "+faststart", hasil)
    jumlah = hitung(hasil)
    if jumlah != info["duration_frames"]:
        sys.exit(f"{film}: {jumlah} frame, seharusnya {info['duration_frames']}")
    mulai = jalan("ffprobe", "-v", "error", "-show_entries", "stream=start_time", "-of", "csv=p=0", hasil).split()
    if any(abs(float(x.strip(","))) > .001 for x in mulai):
        sys.exit(f"{film}: gambar dan suara tidak mulai di nol ({', '.join(mulai)})")
    hasil.replace(film)
    print(f"FILM {film}, {info['duration_frames']} frame, {len(bagian)} potongan")


if __name__ == "__main__":
    main()
