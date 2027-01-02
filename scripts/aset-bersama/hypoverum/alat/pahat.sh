#!/bin/zsh
# pahat.sh <proyek> [nama ...]. Tulis jaring 3D dari daftar PAHAT dan satwa_baru.py ke film/.
set -e
(( $# )) || { sed -n 2p $0; exit 2; }
export HYPOVERUM_PROYEK=${1:a} PYTHONDONTWRITEBYTECODE=1; shift
catatan=$(mktemp)
if ! ${BLENDER:-/Applications/Blender.app/Contents/MacOS/Blender} -b --factory-startup --python-exit-code 1 -P ${0:a:h}/pahat.py -- $@ > $catatan 2>&1; then
  tail -30 $catatan >&2; rm $catatan; exit 1
fi
grep -E '^(PAHAT|PERINGATAN|LAPIS sambungan .*PERIKSA)' $catatan || true; rm $catatan
