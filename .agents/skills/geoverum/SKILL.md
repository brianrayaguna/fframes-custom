---
name: geoverum
description: >-
  Digunakan untuk membuat atau merevisi video edukasi pendek bernarasi bahasa
  Indonesia di fframes, serta untuk menganalisis video referensi Geoverum dan
  memperbarui panduannya. Tidak digunakan jika pengguna memilih profil
  Geografi atau Hypoverum.
---

# Geoverum

Profil ini mengatur video edukasi pendek yang menjelaskan proses, perbandingan, atau kejadian lewat ilustrasi dan narasi bahasa Indonesia. Dalam dokumen ini, **penyunting** adalah orang atau agen yang mengerjakan video.

## Berkas yang dibaca

| Kebutuhan | Berkas |
| --- | --- |
| Aturan umum, dibaca lebih dahulu | [Aturan produksi bersama](../../bersama/produksi.md) |
| Aturan khas Geoverum, dibaca sebelum adegan disusun | [Panduan produksi](references/panduan.md) |
| Aset, model 3D, tokoh, musik, dan efek suara | [Aset bersama](../../bersama/produksi.md#aset) |
| API, render, dan pemeriksaan hasil | [fframes-video](../../../skills/fframes-video/SKILL.md) |
| Susunan cerita dan penilaian potongan | [editing-decisions](../../../skills/editing-decisions/SKILL.md) |
| Angka referensi dan metode ukur | [Catatan pengukuran](../../../research/geoverum/pengukuran.md) |
| Laporan video referensi | [Riset Geoverum](../../../research/geoverum/README.md) |

## Urutan kerja

1. Penyunting mendengarkan seluruh rekaman, lalu menandai pembuka, jawaban, penutup, jeda, dan perubahan nada.
2. Penyunting membagi narasi menjadi adegan dan memilih [bentuk gambar](references/panduan.md#pilihan-bentuk-gambar) untuk tiap adegan.
3. Penyunting memilih satu [gaya caption](references/panduan.md#gaya-caption) untuk seluruh video.
4. Penyunting mengambil gambar, model, dan bunyi dari [aset bersama](../../bersama/produksi.md#aset).
5. Penyunting menyusun versi kasar sampai kalimat terakhir. Waktu aksi dan waktu caption dicatat terpisah.
6. Penyunting [menghitung mundur dari kontak](references/panduan.md#waktu-aksi) agar aksi jatuh pada kata yang ditekankan.
7. Penyunting menambahkan musik dan efek suara tanpa menutupi ucapan.
8. Penyunting merender, menjalankan [pemeriksaan hasil](references/panduan.md#pemeriksaan-hasil), dan melaporkan temuannya.

Video referensi dipakai untuk mempelajari teknik. Izin diperiksa sebelum rekaman atau asetnya dipakai.

## Cakupan permintaan

Pekerjaan mengikuti [cakupan permintaan bersama](../../bersama/produksi.md#cakupan-permintaan).

## Analisis referensi

1. Penyunting mencocokkan SHA-256 berkas dengan [daftar sumber](../../../research/geoverum/README.md) agar video yang sama tidak dihitung dua kali.
2. Penyunting mencatat resolusi, durasi, dan laju frame, lalu membandingkan video dalam detik.
3. Penyunting memeriksa frame berurutan di sekitar potongan, transisi, pergantian caption, dan gerak cepat.
4. Penyunting mendengarkan audio sampai akhir dan mencatat awal bunyi. Awal yang tertutup bunyi lain ditandai "perkiraan". Jika audio hanya diukur, laporan menyebutkannya.
5. Laporan memuat sumber dan waktu setiap contoh, serta membedakan pola berulang dari kejadian tunggal.

## Pemeliharaan profil

Perubahan mengikuti [aturan pemeliharaan bersama](../../bersama/produksi.md#pemeliharaan-profil), dengan dua ketentuan khusus:

- Berkas ini dan panduan Geoverum memakai sudut pandang orang ketiga. Pelakunya adalah penyunting, narator, penonton, atau pengguna. Kalimatnya berupa pernyataan, bukan perintah.
- Dua penyuntingan dibandingkan dengan rekaman narasi yang sama.
