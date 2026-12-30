---
name: flofarana
description: >-
  Profil fframes untuk video edukasi pendek berbahasa Indonesia dengan narasi,
  animasi patah-patah, dan mata goyang atau googly eyes. Flofarana memadukan
  tokoh baru bergaya tinta Hypoverum yang dibuat di Blender dengan foto asli
  sesuai kebutuhan cerita. Profil ini juga mencakup analisis video acuan
  dan penyuntingan panduan Flofarana.
---

# Flofarana

Flofarana memakai format tegak 9:16 pada 30 fps. Narator menjelaskan kejadian dari luar layar. Gerak tiap bagian gambar mengikuti narasi. Saat tamu hotel mencium durian, misalnya, tubuhnya bisa diam sementara matanya melirik dan jejak aroma naik dari buah.

Jika pengguna tidak menentukan gaya lain, Flofarana menjadi pilihan awal untuk video edukasi pendek bernarasi dalam bahasa Indonesia. Hypoverum menjadi acuan gaya gambar untuk tokoh, hewan, benda, dan latar. Tempo dan caption mengikuti Flofarana.

## Produksi

[Aturan bersama](../../bersama/produksi.md) menentukan prioritas, [cakupan revisi](../../bersama/produksi.md#cakupan-permintaan), dan setelan ekspor. [Panduan produksi Flofarana](references/panduan.md) menjelaskan cara menyusun adegan.

| Tahap | Pekerjaan |
| --- | --- |
| Narasi | Jika rekaman belum tersedia, penyunting memintanya sebelum menyusun video. Setelah mendengarkan seluruh rekaman, ia menandai pembuka, kata yang mendapat tekanan, jeda, perubahan nada, dan penutup dalam [daftar adegan](references/panduan.md#daftar-adegan). |
| Gambar | Ilustrator membuat [pemeran baru di Blender](references/panduan.md#ilustrasi-bertinta) dengan alat Hypoverum. Ia memeriksa [sambungan tubuh](references/panduan.md#sambungan-tubuh) dan menyiapkan tinta wajah di Skia. Jika penonton perlu melihat detail asli, penyunting [menelusuri sumber foto](references/panduan.md#foto-asli). |
| Animasi | Di fframes, penyunting mengatur [pergantian pose](references/panduan.md#gerak-patah-patah) dan [arah tatapan](references/panduan.md#mata-goyang). Ia menentukan waktu [caption](references/panduan.md#caption-dan-label) dan [aksen suara](references/panduan.md#suara) secara terpisah. |
| Suara | Penyunting memakai [Profil::Flofarana](references/panduan.md#suara) dan menjalankan `just audio NAMA flofarana`. |
| Pemeriksaan | Penyunting memutar video tanpa suara untuk menilai kejelasan aksi. Setelah menata suara, ia memeriksa [hasil render](references/panduan.md#pemeriksaan-hasil), terutama saat tangan menyentuh benda, ekspresi berganti, atau ilustrasi beralih ke foto. |

[Durian di Hotel](references/contoh.md) memperlihatkan susunan lapisan dan waktu gerak dalam 15 detik. Panduan [editing-decisions](../../../skills/editing-decisions/SKILL.md) membahas potongan dan jeda. [fframes-video](../../../skills/fframes-video/SKILL.md) memuat petunjuk teknis untuk merender dan memeriksa video.

## Analisis dan pemeliharaan

Saat menganalisis animasi, penyunting melewati bagian yang menampilkan narator di kamera. Ia memeriksa frame sebelum dan sesudah setiap perubahan pose, kedipan, kontak, atau potongan. Untuk membedakan gerak kamera dan gerak tokoh, ia membandingkan posisi tokoh dengan titik tetap di dekatnya.

Laporan mencatat sumber, laju video, nomor frame, dan batas pengamatan. Penyunting mencocokkan SHA-256 untuk menghindari penghitungan ganda. Jika suara ikut dianalisis, laporan menyebut bagian yang didengarkan. Perbandingan dua suntingan memakai rekaman narasi yang sama.

[Analisis animasi](../../../research/flofarana/animasi.md) membahas gerak tiap lapisan. [Indeks riset](../../../research/flofarana/README.md) memuat sumber dan cara ukur. [Petunjuk pemeriksaan ulang](../../../research/flofarana/README.md#pemeriksaan-ulang) menjelaskan cara menjalankan [skrip pemeriksa](scripts/cek_referensi.py) dengan atau tanpa video sumber. Perubahan untuk episode berikutnya mengikuti [aturan pemeliharaan profil](../../bersama/produksi.md#pemeliharaan-profil).
