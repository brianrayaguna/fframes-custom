---
name: hypoverum
description: >-
  Gunakan jika pengguna memilih profil Hypoverum, meminta video edukasi pendek 9:16
  atau panjang 16:9 bernarasi dengan tokoh putih berkepala bulat dalam adegan 2,5D atau 3D, atau meminta
  perubahan aturan profil ini.
---

# Hypoverum

Hypoverum adalah profil video edukasi berbahasa Indonesia dalam format pendek 9:16 dan panjang 16:9. Tokoh utama bertubuh putih dan berkepala bulat. Adegannya memakai tokoh dan model 3D atau ilustrasi raster berlapis dengan kamera perspektif. Pilih [jalur render](references/panduan.md#pilih-jalur-render) menurut gerak tokoh dan sudut kamera. Gunakan SVG secara selektif untuk ekspresi, caption, diagram, penunjuk, dan komposisi akhir.

Baca [aturan produksi bersama](../../bersama/produksi.md) terlebih dahulu. Ikuti [cakupan permintaan](../../bersama/produksi.md#cakupan-permintaan) untuk menentukan berkas yang perlu diubah. Untuk analisis atau revisi panduan, langsung gunakan rujukan yang sesuai.

## Rujukan

| Kebutuhan | Berkas |
|---|---|
| Menyusun cerita dan mengatur adegan, genggaman, kamera, judul, caption, serta suara | [Panduan produksi](references/panduan.md) |
| Menyusun babak, komposisi mendatar, peta, dan penutup untuk video 16:9 | [Panduan video panjang](references/panjang.md) |
| Memakai tokoh, latar, papan, benda, dan kamera | [Pustaka Hypoverum](../../../scripts/aset-bersama/hypoverum/README.md) |
| Mencari model, musik, dan efek suara | [Aset bersama](../../bersama/produksi.md#aset) |
| Menyiapkan rig 2,5D dan menguji adegan | [Pustaka lapisan](../../../scripts/aset-bersama/hypoverum/README.md#ilustrasi-berlapis) dan [riset visual](../../../research/hypoverum/README.md#pilihan-teknis-untuk-fframes) |
| Menelusuri asal nilai acuan | [Catatan pengukuran](../../../research/hypoverum/pengukuran.md) dan [pengukuran video panjang](../../../research/hypoverum/video-panjang.md) |
| Memakai API, merender, dan memeriksa hasil | [fframes-video](../../../skills/fframes-video/SKILL.md) |
| Menilai susunan cerita dan potongan | [editing-decisions](../../../skills/editing-decisions/SKILL.md) |

## Urutan produksi video baru

1. Jika rekaman narasi belum tersedia, minta rekamannya. Dengarkan atau transkripsikan seluruh rekaman.
2. Catat waktu mulai dan waktu selesai setiap kata. Jika perlu memakai layanan berbayar, pastikan pengguna sudah mengizinkannya.
3. Pilih [format](references/panduan.md#pilih-format). Petakan isi rekaman ke [bagian cerita](references/panduan.md#susun-cerita), atau ke [babak](references/panjang.md#susun-babak) untuk video 16:9. Tandai kata yang mengungkap jawaban.
4. Cocokkan nama, angka, dan satuan dengan sumber tepercaya.
5. Buat [daftar adegan](references/panduan.md#buat-daftar-adegan). Pilih kamera diam atau satu gerak utama sesuai dengan informasi yang perlu terlihat.
6. Tentukan [jalur render](references/panduan.md#pilih-jalur-render) tiap adegan, lalu pilih [kostum dan tempat](references/panduan.md#pilih-kostum-dan-tempat) sesuai dengan topik.
7. Buat proyek dengan `just new <nama>`. Ikuti petunjuk [pemasangan pustaka Hypoverum](../../../scripts/aset-bersama/hypoverum/README.md#pasang-di-proyek).
8. Kerjakan adegan yang paling menentukan pemahaman penonton terlebih dahulu. Jika perlu membuat kostum, latar, gerakan, atau benda baru, buat di proyek episode tersebut.
9. Lengkapi adegan lain sesuai urutan rekaman. Tambahkan musik, efek suara, dan teks ucapan sesuai dengan [format](references/panduan.md#pilih-format).
10. Tulis [dokumen deskripsi YouTube](references/panduan.md#buat-dokumen-deskripsi) yang memuat sumber dan kredit.
11. Render video dan jalankan [pemeriksaan hasil](references/panduan.md#periksa-hasil). Laporkan temuan dan usulkan aset yang dapat dipakai kembali untuk koleksi bersama.
