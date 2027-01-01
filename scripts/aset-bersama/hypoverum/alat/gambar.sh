#!/bin/zsh
# gambar.sh <proyek> <tahap> [nama ...]
# Tahap: kain, tokoh, wajah, alam, ruang, benda, ekspresi, semua. Tanpa nama, semua isi gambar/daftar.py dikerjakan.
set -e
if (( $# < 2 )); then sed -n '2,3p' $0; exit 2; fi
export HYPOVERUM_PROYEK=${1:a} PYTHONDONTWRITEBYTECODE=1; alat=${0:a:h}; tahap=$2; shift 2
[[ -f $HYPOVERUM_PROYEK/gambar/daftar.py ]] || { echo "Tidak ada $HYPOVERUM_PROYEK/gambar/daftar.py" >&2; exit 2; }
akar=${alat:h:h:h:h}; venv=$akar/projects/aset-bersama/.venv/bin/python
if [[ -x $venv ]] && $venv -c "import skia, numpy" 2>/dev/null; then
  py_exec() { $venv "$@"; }
else
  py_exec() { uv run -q --no-project --python 3.12 --with skia-python --with numpy --with scipy --with opencv-python-headless python "$@"; }
fi
py() { py_exec $alat/$1.py ${@:2}; }
py_paket() {
  py_exec -c 'import runpy, sys
alat = sys.argv[1]
sys.path.insert(0, alat)
for nama in sys.argv[2:]:
    sys.argv = [f"{alat}/{nama}.py"]
    runpy.run_path(sys.argv[0], run_name="__main__")
' "$alat" "$@"
}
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
  semua) py kain; tokoh; py_paket rias alam ruang benda ;;
  *) echo "Tahap tidak dikenal: $tahap" >&2; exit 2 ;;
esac
