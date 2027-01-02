"""Jalankan generator lokal dan catat berkas yang aman diganti oleh tahap mulai."""
import argparse
import hashlib
import json
from pathlib import Path
import subprocess
import sys

from kontrak import PROFIL


def main():
    perintah = ["cargo", "run", "-q", "-p", "cargo-fframes", "--", "fframes", "new"]
    if "-h" in sys.argv or "--help" in sys.argv:
        subprocess.run([*perintah, "--help"], check=True)
        print("Tambahan just new: --profil {" + ",".join(PROFIL) + "} memilih format, fps, dan ekspor 1440p.")
        return
    parser = argparse.ArgumentParser(add_help=False, allow_abbrev=False)
    parser.add_argument("nama")
    parser.add_argument("--dir", type=Path)
    parser.add_argument("--profil", choices=PROFIL)
    parser.add_argument("--format")
    parser.add_argument("--fps", type=int)
    opsi, lainnya = parser.parse_known_args()
    if opsi.profil:
        aturan = PROFIL[opsi.profil]
        if opsi.format is not None and opsi.format not in aturan["format"]:
            parser.error(f"{opsi.profil} memakai format {' atau '.join(aturan['format'])}")
        if opsi.fps is not None and opsi.fps != aturan["fps"]:
            parser.error(f"{opsi.profil} memakai {aturan['fps']} fps")
        opsi.format = opsi.format or aturan["format"][0]
        opsi.fps = aturan["fps"]
        if "--youtube-1440p" not in lainnya:
            lainnya.append("--youtube-1440p")
    for nama in ("dir", "format", "fps"):
        nilai = getattr(opsi, nama)
        if nilai is not None:
            lainnya.extend(["--" + nama, str(nilai)])
    if not {"-y", "--yes"}.intersection(lainnya):
        lainnya.append("--yes")
    hasil = subprocess.run([*perintah, opsi.nama, *lainnya])
    if hasil.returncode:
        sys.exit(hasil.returncode)
    proyek = (opsi.dir or Path("projects") / opsi.nama).resolve()
    subprocess.run([sys.executable, Path(__file__).with_name("aset.py"), "siapkan", proyek], check=True)
    sidik = {
        nama: hashlib.sha256((proyek / nama).read_bytes()).hexdigest()
        for nama in ("src/main.rs", "src/lib.rs")
    }
    (proyek / ".templat.json").write_text(json.dumps(sidik, indent=2) + "\n")


if __name__ == "__main__":
    main()
