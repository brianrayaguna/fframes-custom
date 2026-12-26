---
name: hypoverum
description: >-
  Gunakan jika pengguna memilih profil Hypoverum, meminta video edukasi pendek
  bernarasi dengan tokoh putih berkepala bulat dalam adegan 2,5D atau 3D, atau meminta
  perubahan aturan profil ini.
---

# Hypoverum

Hypoverum adalah profil video edukasi pendek berbahasa Indonesia. Gaya 2,5D memadukan ilustrasi raster berlapis dan kamera perspektif. Gunakan model 3D jika perubahan sudut atau kontak antarobjek perlu terlihat. Tokoh utama bertubuh putih dan berkepala bulat. Gunakan SVG secara selektif untuk ekspresi, caption, diagram, penunjuk, dan komposisi akhir.

Baca [aturan produksi bersama](../../bersama/produksi.md) terlebih dahulu. Ikuti [cakupan permintaan](../../bersama/produksi.md#cakupan-permintaan) untuk menentukan berkas yang perlu diubah. Untuk analisis atau revisi panduan, langsung gunakan rujukan yang sesuai.

## Rujukan

| Kebutuhan | Berkas |
|---|---|
| Menyusun cerita dan mengatur adegan, genggaman, kamera, judul, caption, serta suara | [Panduan produksi](references/panduan.md) |
| Memakai tokoh, latar, papan, benda, dan kamera | [Pustaka Hypoverum](../../../scripts/aset-bersama/hypoverum/README.md) |
| Mencari model, musik, dan efek suara | [Aset bersama](../../bersama/produksi.md#aset) |
| Menyiapkan rig 2,5D dan menguji adegan | [Pustaka lapisan](../../../scripts/aset-bersama/hypoverum/README.md#ilustrasi-berlapis) dan [riset visual](../../../research/hypoverum/README.md#pilihan-teknis-untuk-fframes) |
| Menelusuri asal nilai acuan | [Catatan pengukuran](../../../research/hypoverum/pengukuran.md) |
| Memakai API, merender, dan memeriksa hasil | [fframes-video](../../../skills/fframes-video/SKILL.md) |
| Menilai susunan cerita dan potongan | [editing-decisions](../../../skills/editing-decisions/SKILL.md) |

## Urutan produksi video baru

1. Jika rekaman narasi belum tersedia, minta rekamannya. Dengarkan atau transkripsikan seluruh rekaman.
2. Catat waktu mulai dan waktu selesai setiap kata. Jika perlu memakai layanan berbayar, pastikan pengguna sudah mengizinkannya.
3. Petakan isi rekaman ke [bagian cerita](references/panduan.md#susun-cerita). Tandai kata yang mengungkap jawaban.
4. Cocokkan nama, angka, dan satuan dengan sumber tepercaya.
5. Pilih [kostum dan tempat](references/panduan.md#pilih-kostum-dan-tempat) sesuai dengan topik.
6. Buat [daftar adegan](references/panduan.md#buat-daftar-adegan). Pilih kamera diam atau satu gerak utama sesuai dengan informasi yang perlu terlihat.
7. Buat proyek dengan `just new <nama>`. Periksa [jalur render](references/panduan.md#pilih-jalur-render) sebelum mengikuti petunjuk [pemasangan pustaka Hypoverum](../../../scripts/aset-bersama/hypoverum/README.md#pasang-di-proyek).
8. Kerjakan adegan yang paling menentukan pemahaman penonton terlebih dahulu. Jika perlu membuat kostum, latar, gerakan, atau benda baru, buat di proyek episode tersebut.
9. Lengkapi adegan lain sesuai urutan rekaman. Tambahkan caption, musik, dan efek suara.
10. Tulis [dokumen deskripsi YouTube](references/panduan.md#buat-dokumen-deskripsi) yang memuat sumber dan kredit.
11. Render video dan jalankan [pemeriksaan hasil](references/panduan.md#periksa-hasil). Laporkan temuan dan usulkan aset yang dapat dipakai kembali untuk koleksi bersama.
