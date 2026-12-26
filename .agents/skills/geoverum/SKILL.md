---
name: geoverum
description: >-
  Digunakan untuk membuat atau merevisi video edukasi pendek dengan narasi berbahasa
  Indonesia di fframes, serta untuk menganalisis video referensi Geoverum dan
  memperbarui panduannya. Tidak digunakan jika pengguna memilih profil
  Geografi atau Hypoverum.
---

# Geoverum

Geoverum menjelaskan proses, perbandingan, atau kejadian melalui ilustrasi dan narasi berbahasa Indonesia. Profil ini menjadi pilihan awal untuk video edukasi pendek jika tidak ada permintaan khusus untuk gaya peta bergerak Geografi atau tokoh berkepala bulat Hypoverum.

[Aturan produksi bersama](../../bersama/produksi.md) menentukan prioritas dan [cakupan pekerjaan](../../bersama/produksi.md#cakupan-permintaan). Analisis referensi dan pemeliharaan profil memiliki prosedur tersendiri di bawah ini.

## Berkas yang dibaca

| Kebutuhan | Berkas |
| --- | --- |
| Aturan khas Geoverum, dibaca sebelum adegan disusun | [Panduan produksi](references/panduan.md) |
| Aset, model 3D, tokoh, musik, dan efek suara | [Aset bersama](../../bersama/produksi.md#aset) |
| API, render, dan pemeriksaan hasil | [fframes-video](../../../skills/fframes-video/SKILL.md) |
| Susunan cerita dan penilaian potongan | [editing-decisions](../../../skills/editing-decisions/SKILL.md) |
| Angka referensi dan metode ukur | [Catatan pengukuran](../../../research/geoverum/pengukuran.md) |
| Laporan video referensi | [Riset Geoverum](../../../research/geoverum/README.md) |

## Urutan produksi video baru

1. Jika rekaman belum tersedia, penyunting meminta rekaman narasi. Setelah mendengarkan seluruh rekaman, penyunting menandai pembuka, jawaban, penutup, jeda, dan perubahan nada.
2. Pergantian gagasan menentukan batas adegan. Setiap adegan memiliki [bentuk gambar](references/panduan.md#pilihan-bentuk-gambar) yang sesuai dengan tujuan penjelasan.
3. Satu [gaya caption](references/panduan.md#gaya-caption) berlaku sepanjang video. Waktu setiap kata mengacu pada rekaman.
4. Penyunting memilih gambar, model, dan suara dari [aset bersama](../../bersama/produksi.md#aset) serta memeriksa lisensinya.
5. Versi kasar mencakup seluruh narasi hingga kalimat terakhir. Catatan waktu aksi terpisah dari catatan waktu caption.
6. Untuk aksi yang melibatkan kontak, penyunting [menghitung waktu mulai gerakan](references/panduan.md#waktu-aksi) dari kata yang ditekankan.
7. Musik dan efek suara mengikuti gerakan di layar. Ucapan narator tetap terdengar jelas.
8. Setelah merender video, penyunting menjalankan [pemeriksaan hasil](references/panduan.md#pemeriksaan-hasil) dan melaporkan temuannya.

## Analisis referensi

1. Penyunting mencocokkan SHA-256 setiap berkas dengan [daftar sumber](../../../research/geoverum/README.md) agar satu video tidak dihitung dua kali.
2. Catatan sumber memuat resolusi, durasi, dan laju frame. Perbandingan antarvideo menggunakan waktu dalam detik.
3. Pemeriksaan gambar mencakup rangkaian frame di sekitar potongan, transisi, pergantian caption, dan gerak cepat.
4. Penyunting mendengarkan seluruh audio dan mencatat waktu mulai setiap bunyi. Jika bunyi lain menutupi awalnya, catatan waktu diberi tanda "perkiraan".
5. Laporan mencantumkan sumber dan waktu setiap contoh. Laporan membedakan pola berulang dari kejadian tunggal dan menyebutkan bagian audio yang hanya diukur tanpa didengarkan.

Video referensi digunakan untuk mempelajari teknik penyuntingan. Penggunaan rekaman atau asetnya dalam produksi memerlukan izin yang sesuai.

## Pemeliharaan profil

[Aturan pemeliharaan bersama](../../bersama/produksi.md#pemeliharaan-profil) berlaku dengan ketentuan khusus berikut.

- Panduan Geoverum menggunakan kalimat pernyataan dengan sudut pandang orang ketiga. Pelaku disebutkan jika tindakannya perlu diperjelas.
- Perbandingan dua hasil penyuntingan menggunakan rekaman narasi yang sama.
- [Pemeriksa referensi](scripts/cek_referensi.py) memeriksa tabel utama dan ringkas. Setiap video memiliki kode dan SHA-256 yang unik di kedua daftar. Jumlah video mengikuti isi daftar sumber.

Dari direktori utama repositori, perintah berikut memeriksa konsistensi tabel tanpa membaca video.

```bash
python3 .agents/skills/geoverum/scripts/cek_referensi.py
```

Opsi `--media DIREKTORI` menambahkan pemeriksaan berkas MP4. Untuk sumber utama, skrip juga memeriksa waktu frame, kenyaringan, caption, dan bunyi. Untuk sumber ringkas, pemeriksaan berkas terbatas pada SHA-256.
