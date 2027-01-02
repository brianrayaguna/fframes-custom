# Aturan produksi bersama

Aturan ini berlaku untuk [Flofarana](../skills/flofarana/SKILL.md), [Geoverum](../skills/geoverum/SKILL.md), [Hypoverum](../skills/hypoverum/SKILL.md), dan [Inverium](../skills/inverium/SKILL.md).

## Urutan prioritas

Jika dua arahan bertentangan, ikuti urutan ini:

1. Arahan pengguna dan catatan proyek.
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
- Ukuran memakai kanvas 1080 × 1920 piksel untuk video tegak dan 1920 × 1080 piksel untuk video mendatar. Kedua kanvas memakai satuan yang sama, sehingga ukuran huruf tidak perlu dikalikan. Ukuran file mengikuti bagian [Ekspor](#ekspor).
- Laju video mengikuti tabel kontrak lintas profil di bawah. Angka dalam frame memakai laju profilnya dan dimulai dari F0. Jika proyek memakai laju lain, ubah angka itu ke detik lebih dahulu. Angka dalam detik berlaku pada semua laju.

## Kontrak lintas profil

| Profil | Laju | Batas `--max-words` | Fon caption baku | Target LUFS | Berkas caption |
|---|---|---|---|---|---|
| Flofarana | 30 fps | 3 | `Inter-Bold.ttf` (700) atau `Inter-ExtraBold.ttf` (800) | −14,0 LUFS | `media/caption.json` |
| Geoverum | 30 fps | 2 | `Inter-SemiBold.ttf` (600) | −14,5 LUFS | `media/caption.json` |
| Hypoverum | 60 fps | 2 | `Montserrat-Black.ttf` (900) | −15,0 LUFS | `media/caption.json` |
| Inverium | 24 fps | Ikuti frasa | SRT terpisah | −16,0 LUFS | `media/caption.json` untuk waktu kata |

Semua berkas fon baku berasal dari `projects/aset-bersama/fonts/` dan disalin ke `media/` proyek agar hasil render selalu sama di semua mesin.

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

- Ambil waktu kata dari rekaman narasi dengan `just transkrip <berkas> --lang id --pause-split 0.4 --hold-word -o <tujuan.json>`. Jika profil membatasi jumlah kata, tambahkan `--max-words` sesuai tabel. Jika rekaman memuat nama atau istilah khusus, gunakan `--context` atau `--context-file`. Periksa ulang angka, nama, dan singkatan sebelum render akhir.
- Satukan angka dengan satuannya dalam satu caption. Hitung keduanya sebagai satu kata saat menerapkan batas jumlah kata profil. Contoh: "15 juta kilometer" dihitung satu kata.
- Pertahankan kata pembatas seperti "hampir", "hanya", dan "belum".
- Jika teks lebih lebar dari 860 px pada video tegak atau 1200 px pada video mendatar, pecah menjadi beberapa caption pada batas makna. Jangan kecilkan hurufnya.
- Jangan biarkan caption, label, dan judul bertumpuk.

## Suara

Ikuti [panduan audio bersama](audio.md) sejak penyuntingan narasi. Gunakan [modul produksi](../../scripts/aset-bersama/audio/README.md#campuran-episode) sesuai profil.

## Ekspor

Setelan ini berlaku untuk YouTube dan semua profil. Gunakan ukuran tegak untuk Shorts dan ukuran mendatar untuk video panjang 16:9.

| Bagian | Setelan |
|---|---|
| Ukuran file tegak | 1440 × 2560 piksel |
| Ukuran file mendatar | 2560 × 1440 piksel |
| Laju | Sesuai dengan [profil](#istilah-dan-satuan) |
| Video | MP4, H.264 High, `yuv420p`, CRF 18, preset `medium` |
| Warna | BT.709 |
| Keyframe | Paling jauh 0,5 detik, dengan 2 B-frame |
| Audio | AAC-LC stereo, 48 kHz, 384 kbps |

```rust
video_encoder_options: EncoderOptions {
    preferred_encoder: Some("libx264"),
    color_matrix: YuvMatrix::Bt709,
    gop_size: 15, // setengah laju: 15 pada 30 fps, 30 pada 60 fps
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

1. Putar tanpa suara. Pastikan urutan aksi dapat dipahami.
2. Periksa frame sebelum, saat, dan sesudah setiap potongan, kontak, dan gerak cepat. Cari adegan yang tercampur, lompatan posisi, teks bertumpuk, dan jawaban yang terlihat lebih awal.
3. Dengarkan tanpa gambar pada volume rendah, lalu dalam mono. Periksa nama, angka, dan akhir kata.
4. Putar hasil ekspor pada kecepatan normal di layar ponsel. Pastikan tombol aplikasi tidak menutupi caption dan label.
5. Jalankan `inspect`, `audio analyze`, `just audio NAMA PROFIL`, `just visual NAMA PROFIL`, dan `just mandiri NAMA`. Periksa [campuran dan ekspor AAC](audio.md#periksa-campuran). Pakai `audio at` untuk memeriksa trek yang aktif pada satu waktu.
6. Cocokkan durasi gambar, durasi audio, dan jumlah frame. Periksa ukuran, warna, dan audio dengan `ffprobe`. Untuk skrip analisis video ber-B-frame, baca frame lewat pipa `ffmpeg` rawvideo, bukan `CAP_PROP_POS_FRAMES`.
7. Untuk tokoh Blender dan Skia, pastikan sambungan lulus topologi 3D di Blender (`Euler = 2`, perpotongan manset dan genggaman) serta proyeksi 2D dari kamera adegan lewat `just visual` (komponen alpha utuh dan ketebalan tinta konsisten).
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
- Jalankan `python3 scripts/cek_profil.py` setelah menyunting panduan atau aset profil.
