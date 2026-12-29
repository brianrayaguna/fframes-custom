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

Pilih nama baru untuk proyek. Perintah berikut membuat proyek potret dengan
preview native dan GPU Metal di Mac.

```sh
just new video-saya --format portrait --fps 30 --backend skia-metal
just preview video-saya
just render video-saya
just render video-saya 2s..3s -o uji.mp4
```

`just new` memakai [generator lokal](cargo-fframes/src/main.rs). Proyek di
`projects/video-saya/` memiliki workspace Cargo sendiri dan memakai mesin dari
checkout ini. Edit adegan di `src/lib.rs`, titik masuk CLI di `src/main.rs`,
dan simpan font serta media di `media/`. Proyek dengan `--backend cpu` bisa
memeriksa frame lewat CLI tanpa jendela preview.

Di preview, tekan spasi untuk menjeda dan gunakan koma atau titik untuk
berpindah satu frame. Klik kanan untuk memberi catatan. Dengan
`just preview video-saya --json`, catatan keluar sebagai baris JSON selama
jendela terbuka. Simpan catatan sebelum menutup jendela.

Untuk memeriksa adegan dan menyimpan ekspor berversi, jalankan dari akar repo.

```sh
cd projects/video-saya
cargo run --release -- timeline
cargo run --release -- inspect
cargo run --release -- strip -n 12
cargo run --release -- audio analyze
mkdir -p output
cargo run --release -- render -o output/video-saya-v01.mp4
```

Naikkan nomor versi untuk setiap ekspor. Tautkan hasilnya dari katalog lokal
`PROJECTS.md` di akar repo. Simpan laporan Markdown dan data CSV yang dapat
dipakai ulang di `research/`.

## Panduan tim

- Baca [aturan produksi](.agents/bersama/produksi.md), lalu pilih satu profil.
  Gunakan [Geografi](.agents/skills/geografi/SKILL.md) untuk gaya peta bergerak,
  [Hypoverum](.agents/skills/hypoverum/SKILL.md) untuk ilustrasi 2D
  bertinta dengan kepala putih hampir bulat, pipi sedikit asimetris dan dagu pendek
  dalam video 9:16 atau 16:9. Lihat [pustaka tokoh dan raut](scripts/aset-bersama/hypoverum/README.md).
  Pilih [Geoverum](.agents/skills/geoverum/SKILL.md) untuk video
  edukasi pendek bernarasi lainnya. Ikuti pilihan eksplisit pengguna.
- Lihat [pustaka 3D](scripts/aset-bersama/pustaka/README.md) untuk aset bersama.
- Lihat [panduan teknis video](skills/fframes-video/SKILL.md) dan
  [referensi mesin](AGENTS.md) untuk animasi, audio, renderer, dan CLI.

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

Alur pembaruan rutin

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
