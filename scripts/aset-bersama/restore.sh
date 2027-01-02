#!/usr/bin/env bash
set -euo pipefail

tools=$(cd "$(dirname "$0")" && pwd)
if [[ ${1:-} == --cadangan ]]; then
    exec python3 "$tools/aset.py" pulihkan "${2:?Pilih folder cadangan}" "${3:-$tools/../../projects/aset-bersama}"
fi
dest=${1:-"$tools/../../projects/aset-bersama"}
case $# in
    0|1) set -- ;;
    2) cache=$(cd "$2" && pwd); set -- --cache "$cache" ;;
    *) echo "Usage: $0 [destination [cache]]" >&2; exit 2 ;;
esac
if [[ -d /opt/homebrew/opt/ffmpeg@7 ]]; then
    export PATH="/opt/homebrew/opt/ffmpeg@7/bin:$PATH"
fi
if [[ -d /opt/homebrew/lib ]]; then
    export DYLD_FALLBACK_LIBRARY_PATH="/opt/homebrew/lib:${DYLD_FALLBACK_LIBRARY_PATH:-/usr/local/lib:/usr/lib}"
fi
for tool in uv rustc magick ffmpeg curl; do
    command -v "$tool" >/dev/null || { echo "Missing $tool" >&2; exit 1; }
done
mkdir -p "$dest"
cd "$dest"
if [[ ! -f .aset-incomplete && -n "$(ls -A)" ]]; then
    echo "Choose an empty destination. Existing collection preserved at $PWD" >&2
    exit 1
fi
touch .aset-incomplete
mkdir -p .cache media licenses audio/{sfx,ambience} output
if [[ ! -x .venv/bin/python ]]; then
    uv venv --python 3.12 .venv
fi
python=.venv/bin/python
uv pip install --python "$python" -r "$tools/requirements.txt"
"$python" -c 'import cairosvg, rasterio'
"$python" "$tools/fetch.py" "$@"
cp "$tools/sources.json" licenses/
cp "$tools/credits.md" licenses/README.md
cp "$tools/metadata/IDN-ADM1.json" maps/boundaries/
cp "$tools/metadata/nusa-penida.json" maps/open-aerial-map/
cp "$tools/metadata"/S2A_*.json maps/sentinel-2/
"$python" "$tools/prepare.py"
"$python" "$tools/buka_peta.py"
"$python" "$tools/maps.py"
"$python" "$tools/maps.py" detail
"$python" "$tools/art.py"
rustc -O "$tools/sound.rs" -o .cache/sound
.cache/sound
"$python" "$tools/audio/musik.py" .
"$python" "$tools/audio/efek.py" .
if [[ -n ${cache:-} && -d $cache/licenses/properti ]]; then
    "$python" "$tools/visual/properti.py" . --cache "$cache"
elif [[ -z ${cache:-} ]]; then
    "$python" "$tools/visual/properti.py" .
fi
cp audio/music/Discovery.mp3 audio/sfx/{pop,flyby,chime,whoosh-long,tick}.wav media/
"$python" "$tools/export.py" characters/flags/*.svg characters/presenter.svg characters/expressions/*.svg illustrations/*.svg
"$python" "$tools/export.py" textures/*.svg --width 2160
"$python" "$tools/export.py" flags/4x3/{id,gb,nr,ar,nl,us,ca,fr,at,de}.svg \
    icons/outline/{e-passport,building-bank,crown,building-castle,sword,shield,ship,plane,coins,treasure-chest,cash,wallet,users,home,school,building-hospital,bolt,map-pin,compass,mountain,arrow-right,question-mark,check,x,car,currency-euro-off,mail,mailbox,receipt-tax,road-off,shopping-bag,users-group}.svg --width 1024
magick montage ready/flags-*.png ready/characters-presenter.png ready/illustrations-*.png \
    -tile 6x -geometry '176x176+6+6' -background '#bdd9e3' output/karakter.png
"$python" "$tools/audit.py"
"$python" "$tools/catalog.py"
mv .aset-incomplete .aset-complete
echo "$PWD/katalog.html"
