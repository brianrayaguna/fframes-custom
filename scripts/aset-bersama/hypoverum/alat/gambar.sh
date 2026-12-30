#!/bin/zsh
# gambar.sh <proyek> <tahap> [nama ...]
# Tahap: kain, tokoh, wajah, alam, ruang, benda, ekspresi, semua. Tanpa nama, semua isi gambar/daftar.py dikerjakan.
set -e
if (( $# < 2 )); then sed -n '2,3p' $0; exit 2; fi
export HYPOVERUM_PROYEK=${1:a} PYTHONDONTWRITEBYTECODE=1; alat=${0:a:h}; tahap=$2; shift 2
[[ -f $HYPOVERUM_PROYEK/gambar/daftar.py ]] || { echo "Tidak ada $HYPOVERUM_PROYEK/gambar/daftar.py" >&2; exit 2; }
py() { uv run -q --no-project --python 3.12 --with skia-python --with numpy --with scipy python $alat/$1.py ${@:2}; }
tokoh() {
  local b=${BLENDER:-/Applications/Blender.app/Contents/MacOS/Blender} catatan=$(mktemp)
  if ! $b -b --factory-startup --python-exit-code 1 -P $alat/tokoh.py -- $@ > $catatan 2>&1; then tail -30 $catatan >&2; rm $catatan; return 1; fi
  grep -E '^(TOKOH|PERINGATAN|LAPIS sambungan .*PERIKSA)' $catatan || true; rm $catatan
}
case $tahap in
  kain) py kain $@ ;;
  tokoh) tokoh $@ ;;
  wajah) py rias $@ ;;
  ekspresi) py wajah ;;
  alam) py alam $@ ;;
  ruang) py ruang $@ ;;
  benda) py benda $@ ;;
  semua) py kain; tokoh; py rias; py alam; py ruang; py benda ;;
  *) echo "Tahap tidak dikenal: $tahap" >&2; exit 2 ;;
esac
