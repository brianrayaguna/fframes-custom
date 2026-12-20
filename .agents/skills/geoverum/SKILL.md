---
name: geoverum
description: >-
  Gunakan Geoverum di fframes untuk membuat video edukasi pendek dengan narasi
  bahasa Indonesia, termasuk video bergaya Tempe, Tahu, atau Torani. Gunakan
  profil ini juga untuk menganalisis video referensi dan memperbarui panduan produksi.
---

# Geoverum

Baca [panduan produksi](references/panduan.md) sebelum menyusun adegan. Utamakan arahan khusus untuk setiap proyek. Ikuti panduan teknis `fframes-video` saat membuat dan mengekspor video.

Uji profil di direktori sementara dengan gambar dan suara sintetis. Jangan membuka atau menjalankan proyek produksi terdahulu untuk pengujian.

## Produksi dari narasi

1. Dengarkan seluruh rekaman. Tandai pembuka, bagian yang menjawabnya, dan kalimat penutup. Catat perubahan tempo, emosi, dan jeda. Pertahankan durasi rekaman kecuali ada arahan untuk memotongnya.
2. Susun adegan berdasarkan isi narasi. Tentukan perubahan yang harus terlihat saat kata penting terdengar. [Hitung mundur dari aksi](references/panduan.md#hitung-mundur-dari-aksi) untuk menempatkan persiapan gerak. Sisakan ruang bagi reaksi narator dengan meredakan atau menghentikan musik.
3. Catat waktu aksi dan waktu caption secara terpisah. Ganti caption mengikuti frasa narator. Pilih [bentuk dan posisi caption](references/panduan.md#atur-caption-dan-label) sesuai acuan visual proyek.
4. Putar hasil ekspor pada kecepatan normal. Uji satu potongan tanpa efek tambahan. Pertahankan efek jika membantu mengenali aksi atau mendengar reaksinya. Periksa keterbacaan teks dan kesinambungan gerak. Jika kalimat terakhir berlanjut ke pembuka, putar bagian akhir dan awal secara berurutan. Catat hasil pemeriksaan dan kendala yang tersisa.

Video referensi menjadi acuan teknik penyuntingan. Gunakan kembali musik, wajah, logo, atau rekaman narasi sesuai kebutuhan proyek dan izin penggunaan tiap aset.

## Cakupan revisi

| Cakupan | Tindakan |
| --- | --- |
| Analisis | Laporkan perbedaan dengan panduan produksi. Pertahankan isi panduan. |
| Satu episode | Terapkan perubahan hanya pada episode tersebut. |
| Satu unsur | Batasi revisi pada unsur yang ditentukan, misalnya efek suara. |
| Seluruh produksi berikutnya | Perbarui panduan dan catatan pengukuran sesuai cakupan perubahan. |

## Analisis referensi

1. Catat resolusi, durasi, laju frame, dan waktu tayang setiap frame yang diperiksa. Gunakan detik untuk membandingkan video dengan laju frame berbeda.
2. Periksa urutan frame di sekitar potongan, transisi, perubahan caption, dan gerakan cepat. Untuk analisis per frame, periksa seluruh rentang yang ditentukan.
3. Dengarkan audio sampai akhir. Tandai waktu masuk musik dan efek suara. Nyatakan sebagai perkiraan jika bunyi lain menutupi awalnya.
4. Cantumkan sumber dan waktu setiap contoh. Jelaskan kapan teknik itu cocok digunakan. Bedakan pola berulang dari kejadian tunggal.

## Pemeliharaan profil

Perbarui [panduan produksi](references/panduan.md) di tempat. Git menyimpan riwayatnya. Hindari salinan bernomor dan arsip ZIP.

Catat sumber, waktu contoh, hasil pengukuran, dan alasan perubahan dalam [catatan pengukuran](references/pengukuran.md). Simpan laporan Markdown dan tabel CSV di `research/<nama>/`. Simpan video sumber, audio, subtitel SRT, dan pemutar HTML hanya di komputer lokal.

Cocokkan aturan dengan [data referensi dan metode pengukuran](../../../research/geoverum/README.md). Untuk menguji dua penyuntingan, gunakan rekaman narasi yang sama. Bandingkan keterbacaan caption, waktu aksi, dan kejelasan ucapan.
