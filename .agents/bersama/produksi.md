# Aturan produksi bersama

Aturan ini berlaku untuk [Flofarana](../skills/flofarana/SKILL.md), [Geoverum](../skills/geoverum/SKILL.md), [Hypoverum](../skills/hypoverum/SKILL.md), dan [Inverium](../skills/inverium/SKILL.md).

## Urutan prioritas

Jika dua arahan bertentangan, gunakan urutan berikut.

1. Arahan terbaru pengguna, lalu catatan proyek yang masih berlaku.
2. Isi rekaman narasi, termasuk urutan, durasi, jeda, napas, dan tawa.
3. Kebenaran data, yaitu nama, angka, tahun, batas, dan status wilayah.
4. Kejelasan bukti di layar.
5. Keterbacaan caption.
6. Nilai awal dalam panduan.

## Istilah dan satuan

- **Nilai awal** adalah angka untuk percobaan pertama. Ubah jika hasil render menunjukkan masalah.
- **Bukti** adalah gambar atau bunyi yang mendukung ucapan narator.
- **Kontak** adalah frame saat dua benda bersentuhan.
- **Caption** adalah teks ucapan narator. **Label** adalah nama atau angka pada objek atau peta.
- Rancang video tegak pada kanvas 1080 × 1920 dan video mendatar pada kanvas 1920 × 1080. Nyatakan posisi, ukuran huruf, dan batas teks dalam satuan kanvas. Ikuti [ukuran ekspor](#ekspor) saat membuat berkas video.
- Hitung frame dari F0 pada laju profil. Untuk memindahkan waktu antarprofil, ubah nomor frame ke detik dahulu. Pada 30 fps, F15 terjadi pada 0,5 detik. Pada 60 fps, waktu yang sama jatuh pada F30.
- Di CLI, tulis `10..14` untuk empat frame dari F10 sampai F13. Kode waktu pemutar memakai `jam:menit:detik:frame`. Pada 30 fps, `00:00:02:12` berarti F72. Di dalam `Scene`, hitung frame dari awal adegan. Jika adegan yang sama muncul beberapa kali, gunakan `frame.scene_info(ctx)` untuk menemukan kemunculan yang sedang digambar. Saat memasang bunyi pada film, tambahkan posisi awal adegan satu kali.
- Untuk tiap bidikan, catat ucapan pemicu, bukti yang terlihat, waktu aksi, serta kapan hasilnya terbaca. Jika aksi harus terlihat utuh agar dapat dipercaya, pertahankan bidikan sampai akibatnya terlihat. Jika suara menjadi bukti, tenangkan gerak gambar selama bunyi itu terdengar.

## Kontrak lintas profil

Buat proyek dari akar repositori dengan `just new NAMA --profil PROFIL`. Gunakan nama profil dalam huruf kecil. Untuk Hypoverum panjang, tambahkan `--format landscape`. Untuk revisi, gunakan proyek yang sudah ada. Jika pengguna menentukan format atau laju khusus di luar tabel, buat proyek dengan `--format` dan `--fps` secara langsung lalu catat penyimpangannya.

| Profil | Format | Laju | Kata per caption tegak | Fon caption tegak | Narasi (LUFS) | Ekspor (LUFS) |
| --- | --- | --- | --- | --- | ---: | ---: |
| Flofarana | 9:16 | 30 fps | 3 | `Inter-Bold.ttf` (700) atau `Inter-ExtraBold.ttf` (800) | −14,8 | −14,0 |
| Geoverum | 9:16 | 30 fps | 2 | `Inter-SemiBold.ttf` (600) | −15,5 | −14,5 |
| Hypoverum | 9:16 atau 16:9 | 60 fps | 2 | `Montserrat-Black.ttf` (900) | −15,5 | −15,0 |
| Inverium | 16:9 | 24 fps | — | — | −16,5 | −16,0 |

Gunakan kolom narasi untuk mengatur rekaman sebelum dicampur. Ukur kolom ekspor pada seluruh campuran setelah enkode AAC. Jika proyek memakai target lain, catat target itu saat memeriksa hasil. Salin fon yang digunakan dari `projects/aset-bersama/fonts/` ke `media/` proyek. Untuk video mendatar, ikuti [aturan SRT](#caption).

Perintah `just new` membaca [setelan profil](../../scripts/aset-bersama/profil.json) dan membuat templat dengan ukuran kanvas, ukuran ekspor, laju, dan setelan enkode yang sesuai. Ganti teks, fon contoh, dan gambar templat dengan aset episode. Siapkan pustaka gambar dan campuran suara sesuai profil.

## Topik sensitif dan korban

- Saat narator membahas korban atau kekerasan, hentikan humor, efek kartun, dan ketukan pada jumlah korban.
- Tampilkan akibat tanpa darah atau tubuh terluka. Gunakan ruang kosong, benda yang tertinggal, siluet, atau angka beserta sumbernya.
- Beri jarak minimal satu adegan antara lelucon dan pembahasan korban.

## Cakupan permintaan

| Permintaan | Tindakan |
|---|---|
| Analisis | Laporkan temuan dan usulkan perubahan. Jangan ubah panduan. |
| Revisi satu episode | Ubah proyek episode itu saja. |
| Revisi satu unsur, misalnya efek suara | Ubah unsur itu saja. |
| Perubahan untuk semua video berikutnya | Ubah panduan. Jika angka referensi berubah, ubah juga laporan risetnya. |

## Aset

Ikuti [panduan aset bersama](aset.md) untuk mencari, menyalin, mencatat sumber, dan memulihkan aset. Pilih aset sesuai gaya episode. Simpan berkas produksi di proyek lokal.

Rancang setiap episode sebagai [proyek mandiri](aset.md#proyek-mandiri).

## Contoh awal

Buat contoh sebelum mengerjakan seluruh video.

1. Pilih 5 sampai 8 detik yang memuat pembuka dan sedikitnya satu pergantian adegan.
2. Lengkapi bagian itu dengan gambar, gerak kamera, peralihan, teks sesuai profil, musik, dan efek suara.
3. Render pada ukuran ekspor. Tunjukkan hasilnya kepada pengguna bersama suasana musik dan rencana peralihan.
4. Lanjutkan setelah pengguna menyetujui arahnya. Jika pengguna meminta video langsung diselesaikan, periksa contoh itu sendiri lalu lanjutkan.

Lewati contoh untuk revisi pada video yang gayanya sudah disetujui.

## Gambar dan jawaban

Jika gambar, label, atau angka mengungkap jawaban, tampilkan saat narator menyebut jawabannya. Pastikan jawaban juga tidak terlihat lebih awal pada latar atau selama peralihan.

## Label rekaan

- Jika adegan dapat dikira rekaman kejadian, atau tokoh mewakili orang atau kelompok nyata, beri label "rekonstruksi".
- Jika dialog merupakan rekaan, beri label "dramatisasi".

## Caption

Setelah tempo narasi tetap, ambil waktu setiap kata dari rekaman sumber. Jalankan TinyASR lokal melalui `just transkrip` dari akar repositori. Sesuaikan lokasi rekaman dengan proyek.

```sh
just transkrip projects/NAMA/film/narasi.wav --lang id --pause-split 0.4 -o projects/NAMA/media/caption.json
```

- Untuk video tegak, tambahkan `--max-words 3` pada Flofarana atau `--max-words 2` pada Geoverum dan Hypoverum. Satukan angka dan satuannya saat menghitung kata, misalnya “15 juta kilometer”.
- Pertahankan awal dan akhir kata dalam detik sumber di `media/caption.json`. Gunakan berkas ini untuk animasi, jeda, dan deteksi ucapan. Hindari `--hold-word` pada data sumber karena opsi itu memanjangkan kata sampai awal kata berikutnya dalam satu kelompok. Jika caption perlu bertahan, atur durasi tampil secara terpisah.
- Untuk Hypoverum mendatar dan Inverium, buat SRT terpisah dengan perintah yang sama. Ganti tujuan menjadi `-o projects/NAMA/output/NAMA.srt` dan tambahkan `--max-chars 42`. Pecah baris pada batas frasa. Untuk Hypoverum mendatar, tampilkan ucapan di dalam gambar hanya jika diminta.
- Jika narasi mulai setelah F0, geser SRT sekali sesuai posisi rekaman. Pertahankan waktu sumber di JSON. Jika tempo atau potongan narasi berubah, buat ulang waktu kata dan periksa kembali kontak, potongan, dan aksen suara.
- Jika rekaman memuat istilah khusus, tambahkan `--context` atau `--context-file`. Cocokkan nama, angka, satuan, singkatan, dan kata pembatas seperti “hampir”, “hanya”, dan “belum” dengan rekaman.
- Jika teks di dalam gambar melebihi 860 px pada kanvas tegak atau 1200 px pada kanvas mendatar, pecah frasa pada batas makna. Pertahankan ukuran huruf. Pisahkan caption dari label dan judul.

## Suara

Ikuti [panduan audio bersama](audio.md) sejak penyuntingan narasi. Gunakan [modul produksi](../../scripts/aset-bersama/audio/README.md#campuran-episode) sesuai profil.

## Ekspor

Setelan ini berlaku untuk YouTube dan semua profil. Gunakan ukuran tegak untuk Shorts dan ukuran mendatar untuk video panjang 16:9.

| Bagian | Setelan |
|---|---|
| Ukuran file tegak | 1440 × 2560 piksel |
| Ukuran file mendatar | 2560 × 1440 piksel |
| Laju | Ikuti [tabel profil](#kontrak-lintas-profil) |
| Video | MP4, H.264 High, `yuv420p`, CRF 18, preset `medium` |
| Warna | BT.709 |
| Keyframe | Paling jauh 0,5 detik, dengan 2 B-frame |
| Audio | AAC-LC stereo, 48 kHz, 384 kbps |

Untuk proyek yang sudah ada, periksa bagian berikut pada `RenderOptions`. Gunakan laju video sebagai nilai `fps`.

```rust
video_encoder_options: EncoderOptions {
    preferred_encoder: Some("libx264"),
    color_matrix: YuvMatrix::Bt709,
    gop_size: (fps / 2) as i32, // 12 pada 24 fps, 15 pada 30 fps, 30 pada 60 fps
    codec_params: Some(&[("crf", "18"), ("preset", "medium"), ("bf", "2")]),
    ..Default::default()
},
audio_encoder_options: EncoderOptions {
    sample_rate: 48000,
    bitrate: Some(384_000),
    ..Default::default()
},
```

1. Untuk video tegak, isi `WIDTH` dengan 1440 dan `HEIGHT` dengan 2560, lalu pertahankan `viewBox="0 0 1080 1920"`. Untuk video mendatar, isi `WIDTH` dengan 2560 dan `HEIGHT` dengan 1440, lalu pertahankan `viewBox="0 0 1920 1080"`.
2. Buat `three_d::Renderer` dengan `WIDTH` dan `HEIGHT`. Jangan memperbesar gambar 1080p. Untuk `camera.project` dan `camera.pixel_size`, tetap pakai ukuran kanvas.
3. Jika shader proyek membaca gambar 3D dengan `eval` pada koordinat kanvas, kalikan koordinatnya dengan `WIDTH` dibagi lebar kanvas. Tanpa pengali ini, gambar terpotong dan membesar. Lewati langkah ini untuk shader yang sudah memakai ukuran gambar, misalnya `uImgSize`.
4. Jangan memakai `--scale` untuk mencapai ukuran file. Opsi itu tidak menambah piksel render 3D.
5. Jangan menurunkan CRF untuk menaikkan bitrate. YouTube mengompres ulang setiap unggahan.
6. Jika pengguna atau platform meminta ukuran lain, ikuti permintaan itu.

Dasar angka ini ada di [riset ekspor](../../research/ekspor/README.md).

## Pemeriksaan akhir

Sebelum merender seluruh film, jalankan `timeline`, `inspect`, dan `audio analyze` lewat CLI proyek. Dari akar repositori, jalankan `just audio NAMA PROFIL` dan `just mandiri NAMA`. Tuntaskan temuan sebelum ekspor. Untuk memeriksa draf, berikan berkas uji secara langsung, misalnya `just visual NAMA PROFIL --video projects/NAMA/uji.mp4`.

Bila ada tulisan di layar, jalankan `cargo run --release -- fonts --json` dari folder proyek. Cocokkan keluarga, bobot, dan sumber fon dengan berkas yang disertakan. Untuk bagian padat teks, gunakan `cargo run --release -- inspect 2s..4s --text-overlap` dengan rentang yang sesuai. Pemeriksa mencari dua teks berbeda yang bertumpuk hampir tanpa bergerak selama setidaknya 0,2 detik. Periksa juga label bergerak, teks dalam gambar, dan efek GPU pada hasil render.

Pilih nomor ekspor yang belum dipakai. Untuk film panjang Inverium, gunakan [alat perakitan](../../scripts/aset-bersama/inverium/README.md#rakit-film-panjang) sebagai pengganti baris render. Periksa MP4 yang sama dengan kedua alat berikut.

```sh
just render NAMA -o output/NAMA-v01.mp4
just visual NAMA PROFIL --video projects/NAMA/output/NAMA-v01.mp4 --final --ketat
just audio NAMA PROFIL --final projects/NAMA/output/NAMA-v01.mp4
```

Tanpa `--video`, pemeriksa draf memilih nomor ekspor terbesar milik proyek lalu mencoba `out.mp4`. Untuk pemeriksaan visual akhir, tentukan berkas dengan `--video`. Periksa `frame_dibaca`, `format_sesuai`, dan `masalah_ekspor`. Opsi `--ketat` mengembalikan kode 1 jika ada temuan. Tinjau waktu yang ditandai di `tinjauan/visual/laporan.json`. Bedakan jeda yang disengaja dari gambar yang gagal bergerak. Periksa juga peringatan di `tinjauan/audio/laporan.json` meskipun perintah selesai tanpa galat.

1. Putar tanpa suara. Pastikan urutan aksi dapat dipahami.
2. Periksa frame sebelum, saat, dan sesudah setiap potongan, kontak, dan gerak cepat. Cari adegan yang tercampur, lompatan posisi, teks bertumpuk, dan jawaban yang terlihat lebih awal.
3. Dengarkan tanpa gambar pada volume rendah, lalu dalam mono. Periksa nama, angka, dan akhir kata.
4. Putar hasil ekspor pada kecepatan normal di layar ponsel. Pastikan tombol aplikasi tidak menutupi caption dan label.
5. Periksa [campuran dan ekspor AAC](audio.md#periksa-campuran). Gunakan `audio at` untuk mencari trek yang menutupi ucapan pada waktu tertentu.
6. Cocokkan durasi gambar, durasi audio, dan jumlah frame. Periksa ukuran, warna, dan audio dengan `ffprobe`. Untuk skrip analisis video ber-B-frame, baca frame lewat pipa `ffmpeg` rawvideo, bukan `CAP_PROP_POS_FRAMES`.
7. Untuk tokoh Blender dan Skia, uji topologi, manset, dan genggaman di Blender. Gunakan syarat `Euler = 2` hanya pada bagian tertutup yang disyaratkan oleh uji model. Periksa komponen alfa dan tinta pada PNG tokoh dengan `just visual`. Periksa tumpuan dan urutan lapisan dari kamera adegan.
8. Laporkan masalah beserta waktunya, perbaikannya, dan hal yang belum diperiksa.

## Pemeliharaan profil

- Tulis aturan di panduan. Tulis angka referensi, metode ukur, dan asal aturan di `research/<profil>/`.
- Simpan aturan untuk semua profil di `.agents/bersama/`. Tautkan panduan aset dan audio dari berkas ini. Hindari mengulang aturan di panduan profil.
- Setiap kali aturan bersama atau panduan profil berubah, cocokkan aturan itu dengan semua profil. Selesaikan pertentangan sebelum pekerjaan dianggap selesai. Jika hanya sebagian profil memerlukan aturan itu, pindahkan ke panduan profil tersebut. Jangan menulis kalimat yang menyuruh pembaca memilih salah satu aturan.
- Ubah berkas di tempat. Jangan membuat salinan bernomor atau arsip. Git menyimpan riwayatnya.
- Uji perubahan profil di direktori sementara dengan bahan uji, bukan proyek produksi.
- Simpan video sumber di luar Git.
- Tulis dengan bahasa Indonesia baku. Sebut kondisi sebelum tindakannya.
- Pakai kalimat perintah dengan satu tindakan pada semua panduan profil dan aturan bersama.
- Tulis panduan agar dapat dipahami tanpa mengetahui percakapan atau proyek asalnya. Jangan menyebut siapa yang meminta aturan, hasil uji lama, atau kesalahan video lain.
- Jika setelan profil berubah, perbarui [profil.json](../../scripts/aset-bersama/profil.json) dan tabel terkait. Jalankan `python3 scripts/aset-bersama/kontrak.py` untuk menghasilkan modul Rust.
- Setelah menyunting panduan atau aset profil, jalankan `python3 scripts/cek_profil.py` dan `just test-produksi`.
