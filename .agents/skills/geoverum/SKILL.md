---
name: geoverum
description: >-
  Gunakan geoverum di fframes untuk membuat video edukasi pendek berbahasa Indonesia
  dengan gaya video Tempe, Tahu atau Torani. Gunakan juga untuk membandingkan video
  referensi baru dengan panduan produksi atau memperbarui panduan sesuai permintaan pengguna.
---

# geoverum

Baca [panduan produksi](references/panduan.md) sebelum menyusun adegan. Utamakan arahan pengguna untuk proyek ini.

## Membuat video dari narasi

1. Dengarkan seluruh narasi. Tandai perubahan tempo, emosi dan jeda. Pertahankan durasi rekaman kecuali pengguna meminta potongan. Cari pertanyaan pembuka dan jawaban atau kejutan penutup di dalam naskah.
2. Catat waktu setiap frasa. Pilih kata yang menentukan kapan objek muncul, kamera bergerak atau efek suara terdengar. Sesuaikan pergantian caption dengan ucapan. Satu aksi boleh berlanjut selama beberapa caption.
3. Pilih latar, objek, lelucon dan bunyi yang sesuai dengan topik. Tentukan kapan musik perlu berhenti agar penonton mendengar reaksi narator. Ikuti panduan teknis `fframes-video` dan lihat contoh lokal jika tersedia.
4. Periksa hasil sesuai panduan produksi. Laporkan bagian yang sudah diperiksa dan masalah yang tersisa.

## Menentukan cakupan revisi

| Permintaan pengguna | Tindakan |
| --- | --- |
| "Analisis dulu." | Laporkan perbedaan dengan panduan produksi. Biarkan panduan tetap seperti semula. |
| "Pakai untuk episode ini." | Terapkan perubahan pada video ini saja. |
| "Simpan untuk proyek berikutnya." | Perbarui panduan produksi dan catatan pengukuran yang relevan. |
| "Ambil efek suaranya saja." | Ubah hanya efek suara. Perbarui panduan jika pengguna meminta perubahan itu berlaku untuk proyek berikutnya. |

Jika pengguna hanya mengirim narasi, gunakan rekaman itu untuk menentukan isi dan waktu adegan. Saat pengguna mengirim video referensi, pelajari teknik penyuntingannya. Gunakan musik, wajah, logo atau narasi dari video itu hanya jika pengguna meminta dan mengizinkan penggunaannya.

## Membandingkan video referensi

1. Catat resolusi, durasi, jumlah frame per detik dan waktu tayang setiap frame yang diperiksa. Jika jumlah frame per detik berbeda, gunakan waktu tayang asli untuk menempatkan adegan di video baru.
2. Periksa urutan frame di sekitar setiap potongan, transisi, pergantian caption dan gerakan cepat. Jika pengguna meminta analisis seluruh frame, periksa setiap frame dalam rentang yang diminta.
3. Dengarkan seluruh audio. Tandai perkiraan waktu masuk musik atau efek suara jika suara narator menutupinya.
4. Sebutkan sumber dan waktu contoh untuk setiap teknik yang dibandingkan. Jelaskan apa yang berubah, apa yang tetap dan kapan teknik itu cocok dipakai. Bedakan pola yang berulang dari efek yang muncul sekali.

## Memperbarui pengetahuan produksi

Jika pengguna meminta perubahan berlaku untuk proyek berikutnya, perbarui [panduan produksi](references/panduan.md) langsung. Ganti aturan yang sudah usang dan pertahankan aturan yang masih berlaku. Git menyimpan riwayat perubahan. Jangan membuat salinan panduan bernomor atau arsip ZIP.

Catat sumber, waktu contoh, hasil pengamatan, dan alasan perubahan di [catatan pengukuran](references/pengukuran.md). Simpan laporan Markdown dan tabel CSV di `research/<nama>/`. Simpan video sumber, audio, subtitel SRT, dan pemutar HTML hanya di komputer lokal.

Periksa kesesuaian aturan dengan data sumber. Jika pengguna meminta uji perbandingan, gunakan potongan narasi yang sama sebelum dan sesudah perubahan. Bandingkan keterbacaan caption, waktu aksi, dan kejelasan ucapan.
