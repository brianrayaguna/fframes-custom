clippy *ARGS:
  cargo clippy {{ARGS}} -- -D warnings

clippy-fix *ARGS:
  @just clippy --fix {{ARGS}}

syncpack:
  pnpm syncpack lint

build:
  cargo build
  just build-editor

build-editor:
  cd fframes-editor && pnpm build

init-repo:
  ffmpeg -version
  rustc --version
  pnpm --version

  cargo build
  pnpm install --frozen-lockfile
  cd fframes-editor && pnpm build

watch-editor:
  cd fframes-editor && pnpm dev

# Open the native preview window (extra arguments go to the preview CLI)
[positional-arguments]
preview project *ARGS:
  cd "projects/$1" && shift && cargo run --release -- preview "$@"

# Play the default export only when no range or output options were supplied.
[positional-arguments]
render project *ARGS:
  #!/usr/bin/env bash
  set -eu
  project=$1
  shift
  python3 scripts/aset-bersama/mandiri.py "$project" || echo "Render tetap berjalan. Tangani temuan di atas sebelum publikasi." >&2
  (cd "projects/$project" && cargo run --release -- render "$@")
  if [[ $# == 0 ]]; then just play "$project"; fi

play project:
  #!/bin/bash
  cd projects/{{quote(project)}} || exit 1
  if command -v vlc >/dev/null 2>&1; then
    vlc out.mp4
  elif command -v iina >/dev/null 2>&1; then
    iina out.mp4
  elif command -v mpv >/dev/null 2>&1; then
    mpv out.mp4
  elif command -v ffplay >/dev/null 2>&1; then
    ffplay out.mp4
  else
    echo "No supported media player found. Please install iina, mpv, or vlc."
    exit 1
  fi

# Ukur raster dan penelusuran jalur cahaya dalam adegan yang sama. Lebar harus kelipatan 16.
ukur-perender perangkat="cpu" lebar="640" jumlah="9":
  @cargo run -q --release --manifest-path scripts/aset-bersama/pustaka/Cargo.toml --example ukur_perender -- {{quote(perangkat)}} {{quote(lebar)}} {{quote(jumlah)}}

# Buat proyek lokal. Gunakan --profil flofarana|geoverum|hypoverum|inverium untuk produksi.
[positional-arguments]
new name *ARGS:
  @python3 scripts/aset-bersama/episode.py "$@"

# Cari, periksa, salin dan cadangkan aset produksi.
[positional-arguments]
aset *ARGS:
  @python3 scripts/aset-bersama/aset.py "$@"

# Transkrip audio/video lokal dengan TinyASR (id/en) beserta timestamp per kata.
[positional-arguments]
transkrip *ARGS:
  @tinyasr "$@"

# Audit narasi, musik, efek, suasana dan master. Simpan laporan di tinjauan/audio.
[positional-arguments]
audio project profile *ARGS:
  #!/usr/bin/env bash
  set -eu
  dir="projects/$1"
  profile="$2"
  shift 2
  python=projects/aset-bersama/.venv/bin/python
  if [[ ! -x "$python" ]]; then python=python3; fi
  "$python" scripts/aset-bersama/audio/periksa.py "$dir" "$profile" "$@"

# Audit sambungan 2D, tebal tinta, zona aman, flicker, dan perbandingan render.
[positional-arguments]
visual project profile *ARGS:
  #!/usr/bin/env bash
  set -eu
  dir="projects/$1"
  profile="$2"
  shift 2
  python=projects/aset-bersama/.venv/bin/python
  if [[ ! -x "$python" ]]; then python=python3; fi
  "$python" scripts/aset-bersama/visual/periksa.py "$dir" "$profile" "$@"

# Cari media, tekstur, dan kode yang sama dengan proyek lain. Alasan ditulis di mandiri.json.
[positional-arguments]
mandiri project *ARGS:
  @python3 scripts/aset-bersama/mandiri.py "$@"

# Uji kuas, pengukuran, komposisi Skia, serta kontrak audio dan visual Inverium.
test-inverium: test-visual test-audio
  #!/usr/bin/env bash
  set -eu
  python=projects/aset-bersama/.venv/bin/python
  if [[ ! -x "$python" ]]; then python=python3; fi
  dir=scripts/aset-bersama/inverium
  "$python" -m unittest discover -s "$dir/tests" -p "test_*.py"
  cargo test --manifest-path "$dir/Cargo.toml"

test-visual:
  #!/usr/bin/env bash
  set -eu
  python3 scripts/cek_profil.py
  python=projects/aset-bersama/.venv/bin/python
  if [[ ! -x "$python" ]]; then python=python3; fi
  "$python" -m unittest discover -s scripts/aset-bersama/tests -p test_periksa_visual.py

test-audio:
  #!/usr/bin/env bash
  set -eu
  cargo test -p fframes --features cli studio_
  python=projects/aset-bersama/.venv/bin/python
  if [[ ! -x "$python" ]]; then python=python3; fi
  "$python" -m unittest discover -s scripts/aset-bersama/tests -p test_mix.py

# Uji panduan dan alat produksi dengan proyek sementara, tanpa mengubah episode.
test-produksi:
  #!/usr/bin/env bash
  set -eu
  python=projects/aset-bersama/.venv/bin/python
  if [[ ! -x "$python" ]]; then python=python3; fi
  python3 scripts/cek_profil.py
  for folder in tests hypoverum/tests inverium/tests; do
    "$python" -m unittest discover -s "scripts/aset-bersama/$folder" -p 'test_*.py'
  done
  cargo test -p cargo-fframes
  cargo test -p fframes --features cli studio_
  cargo test -p fframes_three_d --test path_tracer

test *ARGS:
  cargo test {{ARGS}}
  cargo test -p fframes_test_utils --no-default-features {{ARGS}}

# Jalankan proyek Skia tanpa membuka GPU atau membuat episode di projects/.
e2e-scaffold:
  #!/usr/bin/env bash
  set -eu
  work=$(mktemp -d "${TMPDIR:-/tmp}/fframes-scaffold.XXXXXXXX")
  trap 'rm -rf "$work"' EXIT
  cargo run --locked -p cargo-fframes -- new demo --yes --dir "$work/demo" --fframes-path "$PWD"
  cp Cargo.lock "$work/demo/"
  export CARGO_TARGET_DIR="${CARGO_TARGET_DIR:-$PWD/target}"
  cd "$work/demo"
  cargo run --release -- --renderer skia-cpu frame 1s
  test -s frames/*.png
  cargo run --release -- --renderer skia-cpu inspect 0..12 --text-overlap --fail-on warning

# Render a markdown file in the terminal (defaults to the agent guidelines)
md file="AGENTS.md":
  bat {{file}}

# Fetch origin/main and list incoming commits.
upstream-status:
  bash scripts/upstream.sh status

# Review upstream changes since the common ancestor.
upstream-diff:
  bash scripts/upstream.sh diff

# Merge into a clean local main after checking conflicts and excluded directories.
upstream-sync:
  bash scripts/upstream.sh sync

# Check the engine and the production sync workflow without pushing.
verify:
  just test-produksi
  bash scripts/upstream-test.sh
  cargo fmt --all -- --check
  just clippy
  just test
