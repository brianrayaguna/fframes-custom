# fframes-custom

Repositori ini memakai mesin [fframes](https://github.com/dmtrKovalenko/fframes)
untuk memproduksi video lokal. Perubahan mesin, panduan produksi, dan alat bersama
masuk ke Git. Proyek video, aset produksi, dan hasil render tetap di Mac.

## Mulai di macOS

Siapkan Xcode Command Line Tools, Rust stabil melalui rustup, dan Homebrew.
Dari akar repositori, pasang paket yang diperlukan.

```sh
brew install just pkg-config ffmpeg x264 x265 opus nasm ninja
cargo build
```

Build pertama bisa mengunduh pustaka biner FFmpeg dan Skia atau mengompilasinya
dari sumber, tergantung target dan fitur. Untuk mengembangkan editor web, siapkan
Node.js dan pnpm sesuai [package.json](package.json), jalankan
`pnpm install --frozen-lockfile`, lalu `cd fframes-editor && pnpm build`.

## Produksi video

Pilih [satu profil](#panduan-tim) dan nama proyek baru. Contoh berikut membuat
video Flofarana tegak pada 30 fps dengan pratinjau Metal di Mac.

```sh
just new video-saya --profil flofarana --backend skia-metal
just preview video-saya
just render video-saya
just render video-saya 2s..3s -o uji.mp4
```

Opsi `--profil` menerima `flofarana`, `geoverum`, `hypoverum`, atau `inverium`.
Untuk Hypoverum panjang, tambahkan `--format landscape`. Lihat [tabel format, laju,
fon, dan kenyaringan](.agents/bersama/produksi.md#kontrak-lintas-profil).
Templat profil mempertahankan kanvas 1080p dan merender pada 1440p.
Untuk proyek dengan setelan khusus, gunakan `--format` dan `--fps` tanpa profil.

`just new` menjalankan [generator lokal](cargo-fframes/src/main.rs). Proyek di
`projects/video-saya/` memiliki workspace Cargo sendiri dan memakai mesin dari
checkout ini. Edit adegan di `src/lib.rs`, titik masuk CLI di `src/main.rs`,
dan simpan fon serta media di `media/`. Proyek dengan `--backend cpu` bisa
memeriksa frame lewat CLI tanpa jendela preview.

Perintah `just new` juga menyiapkan folder sumber, gambar, suara, tinjauan,
ekspor dan daftar aset. Lihat [panduan koleksi](scripts/aset-bersama/README.md)
untuk pencarian, impor, kredit dan pencadangan. Contoh berikut mencari bunyi
kemudian menyalin musik dan satu efek ke proyek yang baru dibuat.

```sh
just aset cari petikan
just aset pakai video-saya musik-jejak-utuh sfx-baru-cangkir
just aset kredit video-saya
```

Periksa apakah proyek memakai media, tekstur, atau kode dari proyek lain. Lihat
[aturan proyek mandiri](.agents/bersama/aset.md#proyek-mandiri).

```sh
just mandiri video-saya
```

Untuk video bernarasi, gunakan [campuran sesuai profil](scripts/aset-bersama/audio/README.md#campuran-episode)
di `Video::audio`. Periksa narasi, musik, suasana dan efek tanpa merender gambar.
Untuk profil lain, ganti `flofarana` dengan `geoverum`, `hypoverum`, atau `inverium`.

```sh
just audio video-saya flofarana --dengar 0..4
just render video-saya -o output/video-saya-v01.mp4
just visual video-saya flofarana --video projects/video-saya/output/video-saya-v01.mp4 --final --ketat
just audio video-saya flofarana --final projects/video-saya/output/video-saya-v01.mp4
```

Lihat laporan dan cuplikan mono di `projects/video-saya/tinjauan/audio/`.
Pilih nomor versi baru untuk tiap ekspor. Untuk [pemeriksaan akhir](.agents/bersama/produksi.md#pemeriksaan-akhir),
gunakan MP4 yang sama pada kedua perintah terakhir. Periksa juga peringatan audio.
Perintah render menjalankan Cargo di dalam folder proyek. Perintah pemeriksaan
membaca jalur berkas dari akar repositori.

Di preview, tekan spasi untuk menjeda dan gunakan koma atau titik untuk
berpindah satu frame. Klik kanan untuk memberi catatan. Dengan
`just preview video-saya --json`, catatan keluar sebagai baris JSON selama
jendela terbuka. Simpan catatan sebelum menutup jendela.

Untuk memeriksa adegan dan menyimpan ekspor berversi, jalankan dari akar repo.

```sh
cd projects/video-saya
cargo run --release -- timeline
cargo run --release -- fonts --json
cargo run --release -- inspect
cargo run --release -- inspect 2s..4s --text-overlap
cargo run --release -- strip -n 12
cargo run --release -- audio analyze
mkdir -p output
cargo run --release -- render -o output/video-saya-v01.mp4
```

Naikkan nomor versi untuk setiap ekspor. Tautkan hasilnya dari katalog lokal
`PROJECTS.md` di akar repo. Simpan laporan Markdown dan data CSV yang dapat
dipakai ulang di `research/`.

Sesuaikan rentang pemeriksaan dengan adegan. `--text-overlap` mencari teks
yang bertumpuk cukup lama saat posisinya hampir tetap. Untuk label bergerak,
lihat frame sebelum dan sesudahnya. Salin kode waktu dari pemutar ke
`cargo run --release -- frame 00:00:02:12`. Pada 30 fps, perintah ini mengambil F72.

Pada proyek Skia baru, pilih `--renderer skia-cpu` untuk memeriksa gambar
tanpa membuka GPU Skia. Gunakan `--renderer gpu` untuk memeriksa hasil di
Metal atau Vulkan. Pada proyek lama, periksa [cara mendaftarkan perender](skills/fframes-video/references/api.md#the-projects-command-line)
sebelum memakai kedua opsi itu.

## Panduan tim

Pilih satu profil dan baca [aturan produksi bersama](.agents/bersama/produksi.md).
Jika pengguna menyebut nama profil, ikuti pilihannya.

| Profil | Kapan dipakai |
| --- | --- |
| [Flofarana](.agents/skills/flofarana/SKILL.md) | Video edukasi pendek bernarasi dalam format 9:16 dengan pose patah-patah dan mata goyang. Ini pilihan awal jika pengguna tidak menentukan gaya lain. |
| [Geoverum](.agents/skills/geoverum/SKILL.md) | Video dengan peta bergerak. |
| [Hypoverum](.agents/skills/hypoverum/SKILL.md) | Video 9:16 atau 16:9 yang menonjolkan akting tokoh bertinta dengan kepala putih hampir bulat, pipi sedikit asimetris, dan dagu pendek. |
| [Inverium](.agents/skills/inverium/SKILL.md) | Cerita panjang 16:9 dengan gouache, tinta dan cat air pada 24 fps. Pilih berdasarkan gaya lukisan atau nama profil. |

Untuk Inverium, lihat [pustaka dan alatnya](scripts/aset-bersama/inverium/README.md) serta [analisis tiga film](research/inverium/README.md). Jalankan
`just test-inverium` untuk menguji alat lukis, pengukuran, Skia, audio dan visual.

Untuk memakai Flofarana, sebut nama profil saat memberikan rekaman narasi.
Ilustrator membuat [pemeran baru di Blender](.agents/skills/flofarana/references/panduan.md#dari-blender-ke-fframes)
dengan gaya tinta Hypoverum. Penyunting menyusun ekspresi, pose, dan
[foto asli](.agents/skills/flofarana/references/panduan.md#foto-asli) di fframes pada 30 fps.
Contoh [Durian di Hotel](.agents/skills/flofarana/references/contoh.md) memperlihatkan
cara menempatkan jari di depan foto buah dan mengatur kedipan.

[Pustaka 3D](scripts/aset-bersama/pustaka/README.md) memuat aset bersama.
Lihat [arsitektur](AGENTS.md#arsitektur), [panduan teknis video](skills/fframes-video/SKILL.md),
dan [pilihan perender 3D](skills/fframes-video/references/3d.md#choose-a-renderer).
Untuk mengulang [uji CPU dan Metal](research/perender/README.md), jalankan
`just ukur-perender cpu 640 9` atau `just ukur-perender gpu 640 9`.

## Menguji sistem produksi

Gunakan lingkungan Python 3.12 di `projects/aset-bersama/.venv/` atau Python
dengan [dependensi produksi](scripts/aset-bersama/requirements.txt). Untuk menyiapkan
lingkungan baru tanpa mengunduh koleksi media, jalankan perintah berikut.

```sh
uv venv --python 3.12 projects/aset-bersama/.venv
uv pip install --python projects/aset-bersama/.venv/bin/python -r scripts/aset-bersama/requirements.txt
just test-produksi
```

`just test-produksi` memeriksa panduan, proyek sementara, aset, suara, dan perender.
`just verify` juga menjalankan uji sinkronisasi lokal, pemformatan, Clippy, dan tes workspace.
Untuk menguji templat Skia dan contoh CPU dalam direktori sementara, jalankan
`just e2e-scaffold` dan `node scripts/test-skill.mjs`. Lihat [uji editor](fframes-editor/README.md#verification)
untuk memeriksa penghubung WASM, pemutar, serta ekspor di peramban.
Untuk mengubah angka baku, sunting [profil.json](scripts/aset-bersama/profil.json),
jalankan `python3 scripts/aset-bersama/kontrak.py`, lalu cocokkan tabel panduan.
Periksa [aturan pemeliharaan](.agents/bersama/produksi.md#pemeliharaan-profil).

## Memperbarui mesin

`origin/main` mengikuti fframes asli. `main` lokal mengikuti `custom/main` di
[fframes-custom](https://github.com/brianrayaguna/fframes-custom).
Periksa `git remote -v` sebelum sinkronisasi, terutama setelah clone baru.
Pengaturan remote hanya berlaku di checkout tempat pengaturan itu dibuat.

Untuk checkout baru, gunakan perintah berikut dari direktori induk. Lewati
langkah ini jika kedua remote sudah dikonfigurasi.

```sh
git clone --origin custom https://github.com/brianrayaguna/fframes-custom.git
cd fframes-custom
git remote add -t main origin https://github.com/dmtrKovalenko/fframes.git
git remote set-url --push origin file:///dev/null
git config remote.pushDefault custom
```

Cocokkan versi di [manifest mesin](fframes/Cargo.toml) dengan `git describe --tags --always`
dan commit yang dipakai proyek. Sebelum mengubah panduan API, periksa fitur di kode
lokal serta dependensi proyek. Nomor versi dapat tetap sama setelah penambahan fitur.
Untuk mengetahui apakah suatu perubahan sudah masuk, gunakan
`git merge-base --is-ancestor origin/main HEAD` setelah mengambil data terbaru.
Kode keluar 0 berarti semua commit pada `origin/main` sudah menjadi bagian riwayat lokal.

Ikuti urutan berikut jika pengguna meminta sinkronisasi.

1. Cek perubahan masuk dengan `just upstream-status` dan `just upstream-diff`.
2. Simpan pekerjaan lokal dan pastikan `git status --short` bersih di `main`.
3. Jalankan `just upstream-sync`. Jika ada konflik atau direktori yang
   dikecualikan, perintah berhenti sebelum merge. Tinjau berkas baru. Pertahankan
   profil, alat produksi, dan struktur proyek lokal. Keluarkan galeri, video
   demo, dan situs promosi dari hasil penggabungan.
4. Jalankan `just verify` dan periksa potongan video dari proyek lokal yang
   mewakili fitur yang berubah. Periksa `git diff custom/main..HEAD --stat`
   sebelum mengirim perubahan yang disetujui dengan `git push custom main`.

## Lisensi

Mesin fframes menggunakan [lisensi MIT](LICENSE.txt). Periksa juga lisensi
codec yang dipilih saat mendistribusikan biner.
