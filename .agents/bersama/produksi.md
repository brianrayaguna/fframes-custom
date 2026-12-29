# Aturan produksi bersama

Aturan ini berlaku untuk profil [Flofarana](../skills/flofarana/SKILL.md), [Geografi](../skills/geografi/SKILL.md), dan [Hypoverum](../skills/hypoverum/SKILL.md). Panduan tiap profil menambahkan aturan khasnya tanpa mengubah aturan di berkas ini.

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
- Laju video adalah 30 fps untuk Flofarana dan Geografi, serta 60 fps untuk Hypoverum. Angka dalam frame memakai laju profilnya dan dimulai dari F0. Jika proyek memakai laju lain, ubah angka itu ke detik lebih dahulu. Angka dalam detik berlaku pada semua laju.

## Cakupan permintaan

| Permintaan | Tindakan |
|---|---|
| Analisis | Laporkan temuan dan usulkan perubahan. Jangan ubah panduan. |
| Revisi satu episode | Ubah proyek episode itu saja. |
| Revisi satu unsur, misalnya efek suara | Ubah unsur itu saja. |
| Perubahan untuk semua video berikutnya | Ubah panduan. Jika angka referensi berubah, ubah juga laporan risetnya. |

## Aset

Koleksi musik, bunyi, fon, dan peta berlaku untuk semua profil. Pilih model, gambar, dan tekstur yang cocok dengan gaya visual profil.

| Kebutuhan | Tempat |
|---|---|
| Musik, efek suara, gambar, ikon, fon, peta, dan model | `projects/aset-bersama/katalog.html`. Jika koleksi belum ada, ikuti [petunjuk pemulihan](../../scripts/aset-bersama/README.md). |
| Model 3D, tokoh dan gerakannya, bahan, cahaya, cuaca, dan alat bunyi | [Pustaka bersama](../../scripts/aset-bersama/pustaka/README.md) |
| Model Blender dan tinta Skia untuk Flofarana dan Hypoverum | [Alat gambar untuk episode baru](../../scripts/aset-bersama/hypoverum/README.md#tambah-gambar-untuk-episode) dan [pengaturan kamera](../../scripts/aset-bersama/hypoverum/README.md#daftar-gambar) |
| Lisensi dan kredit | [Daftar sumber](../../scripts/aset-bersama/credits.md) dan `projects/aset-bersama/licenses/` |

1. Cari di koleksi dan pustaka sebelum membuat atau mengunduh aset baru.
2. Periksa lisensi setiap aset sebelum memakainya.
3. Salin hanya berkas yang dipakai ke folder proyek. Model, tekstur, dan panorama yang dimuat lewat [pustaka bersama](../../scripts/aset-bersama/pustaka/README.md#model-dari-berkas) dibaca langsung dari koleksi. Salin kredit lagu dari `projects/aset-bersama/licenses/audio.md`.
4. Sesuaikan warna, ukuran, dan bagian model dengan cerita episode.
5. Jika kamera mengitari objek, periksa sisi samping dan belakangnya sebelum memilih model.
6. Jika aset baru dapat dipakai di episode lain, usulkan penambahannya ke koleksi atau pustaka.

## Gambar dan jawaban

Jika gambar, label, atau angka mengungkap jawaban, tampilkan saat narator menyebut jawabannya. Pastikan jawaban juga tidak terlihat lebih awal pada latar atau selama peralihan.

## Label rekaan

- Jika adegan dapat dikira rekaman kejadian, atau tokoh mewakili orang atau kelompok nyata, beri label "rekonstruksi".
- Jika dialog merupakan rekaan, beri label "dramatisasi".

## Caption

- Ambil waktu kata dari rekaman narasi.
- Satukan angka dengan satuannya dalam satu caption. Hitung keduanya sebagai satu kata saat menerapkan batas jumlah kata profil. Contoh: "15 juta kilometer" dihitung satu kata.
- Pertahankan kata pembatas seperti "hampir", "hanya", dan "belum".
- Jika teks lebih lebar dari 860 px pada video tegak atau 1200 px pada video mendatar, pecah menjadi beberapa caption pada batas makna. Jangan kecilkan hurufnya.
- Jangan biarkan caption, label, dan judul bertumpuk.

## Suara

1. Untuk aksi dengan kontak, letakkan aksen bunyi pada frame kontak, bukan awal berkasnya. Contoh: kontak terjadi pada detik 2,400 dan aksen berada 0,085 detik dari awal berkas. Mulai trek pada detik 2,315.
2. Jika berkas memakai `offset` atau `rate`, ikuti [rumus waktu aksen](../../skills/fframes-video/references/audio.md#timing-an-accent).
3. Jika satu gerak melintasi beberapa sudut, teruskan satu bunyi.
4. Pertahankan jeda dalam rekaman narasi.
5. Ikuti target kenyaringan proyek atau platform. Jika tidak ada, pakai target di panduan profil.
6. Ukur ulang puncak sejati setelah enkode AAC. Jaga nilainya di bawah −1 dBTP.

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
5. Jalankan `inspect` dan `audio analyze`. Pakai `audio at` untuk memeriksa trek yang aktif pada satu waktu.
6. Cocokkan durasi gambar, durasi audio, dan jumlah frame. Periksa ukuran, warna, dan audio dengan `ffprobe`.
7. Laporkan masalah beserta waktunya, perbaikannya, dan hal yang belum diperiksa.

## Pemeliharaan profil

- Tulis aturan di panduan. Tulis angka referensi, metode ukur, dan asal aturan di `research/<profil>/`.
- Tulis aturan yang berlaku untuk semua profil hanya di berkas ini. Jangan mengulangnya di panduan profil.
- Setiap kali aturan bersama atau panduan profil berubah, cocokkan aturan itu dengan ketiga profil. Selesaikan pertentangan sebelum pekerjaan dianggap selesai. Jika hanya sebagian profil memerlukan aturan itu, pindahkan ke panduan profil tersebut. Jangan menulis kalimat yang menyuruh pembaca memilih salah satu aturan.
- Ubah berkas di tempat. Jangan membuat salinan bernomor atau arsip. Git menyimpan riwayatnya.
- Uji perubahan profil di direktori sementara dengan bahan uji, bukan proyek produksi.
- Simpan video sumber di luar Git.
- Tulis dengan bahasa Indonesia baku. Sebut kondisi sebelum tindakannya.
- Di berkas ini, Geografi, dan Hypoverum, pakai kalimat perintah dengan satu tindakan. Di Flofarana, pakai kalimat pernyataan dengan sudut pandang orang ketiga.
- Tulis panduan agar dapat dipahami tanpa mengetahui percakapan atau proyek asalnya. Jangan menyebut siapa yang meminta aturan, hasil uji lama, atau kesalahan video lain.
