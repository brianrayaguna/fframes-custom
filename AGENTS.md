# Panduan kerja fframes-custom

Repositori ini memuat mesin fframes, alat produksi, dan empat profil video bernarasi bahasa Indonesia. Tentukan lingkup pekerjaan sebelum membuka panduan.

| Pekerjaan | Mulai dari |
| --- | --- |
| Episode baru atau revisi | [Pemilihan profil](#memilih-profil), [aturan bersama](.agents/bersama/produksi.md), lalu satu panduan profil |
| Analisis acuan | Panduan analisis profil terkait dan pengukuran di `research/`. Pisahkan hasil pengamatan dari saran perubahan. |
| Perubahan untuk video berikutnya | [Pemeliharaan](#memelihara-sistem-produksi) dan panduan yang terdampak |
| Video lain dengan fframes | [Panduan teknis](skills/fframes-video/SKILL.md) dan arahan pengguna |
| Perubahan kode mesin atau editor | [Arsitektur](#arsitektur), [konvensi kode](#konvensi-kode), dan [pengujian](#pengujian) |

## Memilih profil

Utamakan nama profil yang dipilih pengguna. Jika tidak ada nama, pilih menurut cara video bercerita. Gunakan satu profil per episode sebelum merancang adegan.

| Ciri permintaan | Profil |
| --- | --- |
| Peta bergerak memperlihatkan lokasi, lintasan, atau perubahan wilayah | [Geoverum](.agents/skills/geoverum/SKILL.md) |
| Penjelasan 9:16 dengan pose patah-patah, mata goyang, atau perpaduan tokoh bergaya Hypoverum dan foto asli | [Flofarana](.agents/skills/flofarana/SKILL.md) |
| Akting tokoh bertinta dengan kepala putih hampir bulat, pipi sedikit asimetris, dan dagu pendek dalam video 9:16 atau cerita panjang 16:9 | [Hypoverum](.agents/skills/hypoverum/SKILL.md) |
| Cerita panjang 16:9 yang bergantian memakai gouache, tinta, dan cat air | [Inverium](.agents/skills/inverium/SKILL.md) |
| Video edukasi pendek berbahasa Indonesia dengan narasi tanpa pilihan gaya lain | [Flofarana](.agents/skills/flofarana/SKILL.md) |

Topik geografi saja tidak menentukan Geoverum. Topik sejarah saja tidak menentukan Inverium. Jika dua gaya masih masuk akal, gunakan rujukan visual dan maksud pengguna. Saat membuat episode, baca panduan profil terpilih saja.

Flofarana meminjam [alat gambar Hypoverum](scripts/aset-bersama/hypoverum/README.md#tambah-gambar-untuk-episode) untuk pemeran baru. Buat model dan pose pemeran di Blender. Di Flofarana dan Hypoverum, hanya tokoh yang bertinta. Render latar, benda, hewan di lingkungan, dan efek secara nyata dengan [modul `latar`](scripts/aset-bersama/hypoverum/README.md#latar-dan-benda-nyata) di fframes. Periksa [sendi dan genggaman](research/flofarana/sambungan.md) dari kamera adegan. Gunakan Skia untuk tinta dan fframes untuk komposisi, tatapan, serta waktu pose. Jangan merakit pemeran dari bentuk SVG atau mengambil pemeran koleksi Hypoverum. Jika narasi memerlukan foto asli, telusuri sumber dan izin pakainya. Pertahankan caption serta tempo Flofarana pada 30 fps.

## Membuat dan merevisi episode

1. Untuk revisi, buka proyek yang ada. Batasi perubahan sesuai permintaan. Untuk episode baru, buat proyek dari akar repositori, misalnya `just new kota --profil geoverum --backend skia-metal`. Lihat [setelan produksi](.agents/bersama/produksi.md#kontrak-lintas-profil). Untuk Hypoverum panjang, tambahkan `--format landscape`.
2. Simpan semua bahan, kode, dan catatan dalam `projects/NAMA/`. Jalankan Cargo dari folder proyek. Biarkan proyek berdiri sendiri di luar workspace akar. Jangan membuat repositori Git di dalamnya atau memasukkan berkas yang diabaikan Git secara paksa.
3. Susun episode dari narasinya sendiri. Setelah tempo tetap, ambil waktu kata dengan [just transkrip](.agents/bersama/produksi.md#caption) melalui TinyASR lokal. Simpan jeda sumber untuk aksi, suara, dan pergantian adegan.
4. Pilih [aset bersama](.agents/bersama/aset.md) dan [pustaka 3D](scripts/aset-bersama/pustaka/README.md) sesuai kebutuhan. Catat sumber, hak pakai, dan kredit. Jangan menyalin adegan, pemeran, tekstur, atau pilihan suara dari episode lama.
5. Tentukan apa yang perlu terlihat saat narator mengucapkan kata kunci. Ikuti [aturan contoh awal](.agents/bersama/produksi.md#contoh-awal). Gunakan [editing-decisions](skills/editing-decisions/SKILL.md) untuk potongan dan [fframes-video](skills/fframes-video/SKILL.md) untuk implementasi. Ikuti gaya yang dipilih pengguna.
6. Gunakan `just preview NAMA` untuk pratinjau dengan Skia. Pada proyek Skia baru, jalankan `cargo run --release -- --renderer skia-cpu frame 1s` dari folder proyek untuk memeriksa satu frame tanpa membuka GPU Skia. Gunakan `just render NAMA 2s..3s -o uji.mp4` untuk menguji sebagian video. Rentang CLI menyertakan awal dan mengecualikan akhir. Frame di dalam `Scene` dihitung dari awal adegan.
7. Sebelum ekspor akhir, jalankan `just mandiri NAMA`. Tuntaskan temuan menurut [aturan proyek mandiri](.agents/bersama/aset.md#proyek-mandiri). Perintah `just render` tetap berjalan jika pemeriksaan itu memberi peringatan.
8. Simpan ekspor baru di `projects/NAMA/output/NAMA-vNN.mp4`. Jalankan [pemeriksaan akhir](.agents/bersama/produksi.md#pemeriksaan-akhir) pada berkas yang akan diserahkan. Tautkan hasilnya dari katalog lokal `PROJECTS.md`. Simpan berkas media, takarir, pemutar, dan gambar tinjauan di luar Git.

## Arsitektur

| Bagian | Tanggung jawab |
| --- | --- |
| `fframes`, `svgr-macro` | Trait `Video` dan `Scene`, waktu, animasi, teks, struktur SVG, raster CPU tiny-skia, audio, dan enkode FFmpeg |
| `fframes-media`, `media-dir-macro`, `webvtt-parser` | Dekode video dan suara, fon, gambar, penyertaan media, dan takarir |
| `fframes-three-d` | Adegan, kamera, material, glTF, STL, raster, serta penelusuran jalur cahaya pada CPU atau GPU |
| `fframes-skia-renderer`, `fframes-native-player` | Komposisi Skia di CPU, Metal, atau Vulkan dan pratinjau lokal |
| `fframes-editor`, `fframes-editor-controller` | Editor ReScript, React 19, Tailwind CSS v4, dan penghubung WASM |
| `cargo-fframes`, `fframes-test-utils` | Templat proyek dan alat uji struktur SVG |
| `scripts/aset-bersama`, `.agents/` | Alat produksi, pemeriksaan, aturan bersama, dan panduan profil |

### Memilih perender

- Untuk komposisi, peta, dan gerak, mulai dengan raster. Bayangan dari peta bayangan memerlukan cahaya terarah, melalui `Light::sun` atau `Light::directional(...).with_shadow(...)`. Lampu titik dan sorot menerangi tanpa memeriksa penghalang di jalur ini.
- Jika warna yang memantul antarbenda, kaca, atau bayangan lampu setempat menjadi bukti penting, uji `Renderer::ray_traced()`. Periksa derau pada beberapa frame berturut-turut. Pertahankan gaya tinta atau lukisan yang diminta.
- Fitur `3d` menyediakan dua metode di CPU. Tambahkan `wgpu` pada `fframes` untuk 3D di GPU. Agar Skia dapat langsung membaca tekstur raster, aktifkan `metal-wgpu` pada `fframes_skia_renderer` untuk Metal atau `wgpu` untuk Vulkan. Periksa perangkat 3D dan hasil komposisi secara terpisah. Lihat [pilihan perender](skills/fframes-video/references/3d.md#choose-a-renderer) dan [metode ukur](research/perender/README.md).

### Implementasi video

- Gunakan [API Rust](skills/fframes-video/references/api.md) untuk `svgr!`, `timeline!`, media, teks, adegan, Lottie, shader, dan CLI. Lihat [audio](skills/fframes-video/references/audio.md), [caption](skills/fframes-video/references/captions.md), atau [lapisan wgpu](skills/fframes-video/references/api.md#custom-wgpu-passes) saat diperlukan.
- Siapkan aset, geometri, dan animasi yang berulang di konstruktor. Beberapa utas dapat memanggil `render_frame` di luar urutan. Hindari operasi berkas, alokasi besar, dan kepanikan di sana. Tangani media yang hilang. Simpan pengukuran yang berhasil dalam `OnceLock` milik video.
- Pertahankan geometri statis sebagai literal agar perender dapat memakainya kembali. Ukur teks dengan fon dan bobot yang sama seperti yang digambar. Sertakan berkas fon dalam proyek. Gunakan `stereo` saat menanam audio dua kanal melalui `include_media_dir!`.
- Periksa gerak dan waktu dengan `timeline`, `inspect`, `strip`, dan `frame`. Untuk adegan padat teks, cocokkan `fonts --json` dengan fon proyek dan tinjau temuan `inspect RENTANG --text-overlap` pada hasil render. Periksa isi gambar 3D dari hasil render. Gunakan `audio analyze` dan `audio at` untuk memeriksa campuran.

## Konvensi kode

- Gunakan Rust edisi 2024. Urutkan impor dari pustaka standar, dependensi, lalu modul lokal. Gunakan `crate::` untuk modul internal dan ekspor API publik dari `lib.rs`.
- Gunakan `PascalCase` untuk tipe dan trait, `snake_case` untuk fungsi, serta `SCREAMING_SNAKE_CASE` untuk konstanta. Nyatakan metadata video sebagai konstanta terkait. Gunakan `&self` jika objek masih dipakai. Nyatakan masa hidup pinjaman yang memerlukannya.
- Ikuti pola galat modul di `error.rs`, termasuk `Error`, `Display`, `From`, dan alias `Result`. Tulis dokumentasi `///` untuk API publik. Sertakan contoh Rust serta batas keamanan, kinerja, atau kondisi panik yang relevan.
- Pisahkan dependensi khusus platform dengan `#[cfg(...)]`. Periksa [penghubung editor](skills/fframes-video/references/api.md#editor-bridge) jika kode dipakai lewat WASM.
- Untuk ReScript, tempatkan satu komponen per berkas `PascalCase.res` dan binding di `src/bindings/`. Gunakan nama modul lengkap, `lowerCamelCase` untuk nilai dan tipe, serta `PascalCase` untuk varian. Susun hook, efek, lalu JSX. Gunakan `@react.component`, `@genType.as` bila diperlukan, `className`, dan `Cx.cx`.

## Memelihara sistem produksi

- Simpan aturan bersama di `.agents/bersama/`, gaya masing-masing profil di `.agents/skills/`, dan cara memakai mesin di `skills/fframes-video/`. Simpan bukti pengukuran dalam Markdown atau CSV di `research/NAMA/`. Gunakan pengukuran sebagai bukti saat menilai aturan.
- Untuk perubahan permanen, perbarui panduan dan pengukuran di tempat. Hindari salinan arsip atau profil bernomor. Periksa dampak perubahan bersama pada keempat profil.
- Jika setelan produksi berubah, sunting [profil.json](scripts/aset-bersama/profil.json), jalankan `python3 scripts/aset-bersama/kontrak.py`, dan selaraskan tabel panduan. Jalankan `python3 scripts/cek_profil.py`.
- Periksa versi di [manifest](fframes/Cargo.toml), commit lokal, dan fitur yang dipakai proyek. Cabang lokal dapat memuat fitur yang lebih baru daripada tag. Lihat [alur pembaruan](README.md#memperbarui-mesin).
- Untuk meninjau pembaruan, gunakan `just upstream-status` dan `just upstream-diff`. Jalankan `just upstream-sync` hanya dengan izin pengguna di `main` yang bersih. Pertahankan alat produksi dan profil. Keluarkan demo serta situs promosi upstream. Kirim perubahan yang disetujui hanya ke `custom/main`.

## Pengujian

- Tempatkan uji unit Rust di `#[cfg(test)] mod tests`. Untuk perubahan terbatas, jalankan `cargo test -p PAKET NAMA_UJI`. Gunakan `cargo build` atau `cargo build --release` sesuai sasaran.
- Untuk perubahan produksi, uji dengan bahan sementara. Periksa potongan proyek lokal yang mewakili fitur terdampak bila sesuai. Simpan hasil uji di luar Git.
- Jalankan `cargo fmt --all -- --check`, `just clippy`, dan `just test` untuk workspace. Jalankan `just verify` sebelum menyerahkan perubahan sistem. Bila generator atau contoh panduan berubah, uji juga `just e2e-scaffold` dan `node scripts/test-skill.mjs`. Periksa peringatan dan laporkan bagian yang belum teruji.
- Di `fframes-editor/`, gunakan `pnpm dev`, `pnpm build`, atau `pnpm rescript:clean`. Gunakan `pnpm syncpack lint` untuk konsistensi paket dan Prettier untuk berkas yang disunting. Jika penghubung editor berubah, jalankan `cargo check --lib --target wasm32-unknown-unknown` di crate penghubung.
