#!/bin/zsh
# gambar.sh <proyek> <tahap> [nama ...]
# Tahap: mulai (proyek baru), cek, pose, tokoh, latar, semua. Tanpa nama, semua isi gambar/daftar.py dikerjakan.
set -e
if (( $# < 2 )); then sed -n '2,3p' $0; exit 2; fi
export PYTHONDONTWRITEBYTECODE=1; alat=${0:a:h}
py=${alat:h:h:h:h}/projects/aset-bersama/.venv/bin/python
[[ -x $py ]] || { echo "Siapkan lingkungan Python dengan scripts/aset-bersama/restore.sh" >&2; exit 2; }
exec $py $alat/gambar.py "$@"
