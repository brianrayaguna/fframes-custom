---
name: geoverum
description: >-
  Gunakan untuk membuat atau merevisi video edukasi pendek bernarasi bahasa
  Indonesia di fframes, termasuk video bergaya Tempe, Tahu, atau Torani.
  Gunakan juga untuk menganalisis video referensi Geoverum dan memperbarui
  panduannya. Jangan gunakan jika pengguna memilih profil Geografi.
---

# Geoverum

Profil ini mengatur video edukasi pendek yang menjelaskan proses, perbandingan, atau kejadian lewat ilustrasi dan narasi bahasa Indonesia.

## Berkas yang dibaca

| Kebutuhan | Berkas |
| --- | --- |
| Aturan produksi. Baca sebelum menyusun adegan. | [Panduan produksi](references/panduan.md) |
| API, render, dan pemeriksaan hasil | [fframes-video](../../../skills/fframes-video/SKILL.md) |
| Susunan cerita dan penilaian potongan | [editing-decisions](../../../skills/editing-decisions/SKILL.md) |
| Angka referensi dan metode ukur | [Catatan pengukuran](references/pengukuran.md) |
| Laporan tiap video referensi | [Riset Geoverum](../../../research/geoverum/README.md) |

## Urutan kerja

1. Dengarkan seluruh rekaman. Tandai pembuka, jawabannya, kalimat penutup, jeda, dan perubahan nada.
2. Pilih satu [gaya caption](references/panduan.md#pilih-gaya-caption) untuk seluruh video.
3. Susun versi kasar sampai kalimat terakhir. Catat waktu aksi dan waktu caption secara terpisah.
4. [Hitung mundur dari aksi](references/panduan.md#hitung-mundur-dari-aksi) agar kontak jatuh pada kata yang ditekankan.
5. Tambahkan musik dan efek suara. Pastikan ucapan dan reaksi tetap terdengar.
6. Render, lalu jalankan [pemeriksaan akhir](references/panduan.md#periksa-hasil).
7. Laporkan masalah beserta waktunya, perbaikannya, dan hal yang belum diperiksa.

Pakai video referensi untuk mempelajari teknik. Periksa izin sebelum memakai rekaman atau asetnya.

## Cakupan revisi

| Permintaan | Tindakan |
| --- | --- |
| Analisis | Laporkan perbedaan dengan panduan. Jangan ubah panduan. |
| Revisi satu episode | Ubah proyek episode itu saja. |
| Revisi satu unsur, misalnya efek suara | Ubah unsur itu saja. |
| Perubahan untuk semua video berikutnya | Ubah panduan. Jika angka referensi berubah, ubah juga catatan pengukuran. |

## Analisis referensi

1. Catat resolusi, durasi, dan laju frame. Bandingkan video dengan satuan detik.
2. Periksa frame berurutan di sekitar potongan, transisi, pergantian caption, dan gerak cepat.
3. Dengarkan audio sampai akhir. Catat awal musik dan efek. Tulis "perkiraan" jika bunyi lain menutupi awalnya.
4. Tulis sumber dan waktu setiap contoh. Bedakan pola berulang dari kejadian tunggal.

## Pemeliharaan profil

- Tulis aturan di panduan. Tulis angka dan metode di catatan pengukuran. Tulis temuan per video di `research/geoverum/`.
- Ubah berkas di tempat. Git menyimpan riwayatnya. Jangan membuat salinan bernomor atau arsip ZIP.
- Uji perubahan profil di direktori sementara dengan gambar dan suara sintetis. Jangan pakai proyek produksi terdahulu.
- Untuk membandingkan dua penyuntingan, pakai rekaman narasi yang sama.
- Simpan media sumber di luar Git.
