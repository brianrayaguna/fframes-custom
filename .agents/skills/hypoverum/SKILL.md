---
name: hypoverum
description: >-
  Gunakan jika pengguna memilih profil Hypoverum, meminta video edukasi pendek
  bernarasi dengan tokoh putih berkepala bulat dan latar 3D, atau meminta
  perubahan aturan profil ini.
---

# Hypoverum

Profil ini mengatur video edukasi umum berbahasa Indonesia dengan gaya 2,5D. Tokoh utamanya putih, berkepala bulat, dan berwajah kartun. Tokoh itu berada di ruang 3D yang realistis. Cerita dibuka dengan dugaan umum, dilanjutkan dengan bantahannya, lalu ditutup dengan jawaban terbesar.

## Berkas yang dibaca

| Kebutuhan | Berkas |
|---|---|
| Aturan umum. Baca lebih dahulu. | [Aturan produksi bersama](../../bersama/produksi.md) |
| Menyusun cerita, kamera, adegan, caption, dan suara | [Panduan produksi](references/panduan.md) |
| Memakai tokoh, latar, papan, benda, dan kamera | [Pustaka Hypoverum](../../../scripts/aset-bersama/hypoverum/README.md) |
| Mencari model, musik, dan efek suara | [Aset bersama](../../bersama/produksi.md#aset) |
| Memeriksa asal angka | [Catatan pengukuran](../../../research/hypoverum/pengukuran.md) |
| Memakai API, merender, dan memeriksa hasil | [fframes-video](../../../skills/fframes-video/SKILL.md) |
| Menilai susunan cerita dan potongan | [editing-decisions](../../../skills/editing-decisions/SKILL.md) |

## Urutan produksi

1. Minta rekaman narasi jika belum ada. Dengarkan atau transkripsikan sampai akhir.
2. Ambil waktu setiap kata. Jika memakai layanan berbayar, minta izin pengguna lebih dahulu.
3. Tandai [lima bagian cerita](references/panduan.md#susun-cerita) dan kata penentunya.
4. Cocokkan nama, angka, dan satuan dengan sumber tepercaya.
5. Pilih [kostum dan tempat](references/panduan.md#pilih-kostum-dan-tempat) yang cocok dengan topik.
6. Tulis [daftar adegan](references/panduan.md#buat-daftar-adegan). Tentukan satu gerak kamera untuk setiap adegan.
7. Buat proyek dengan `just new <nama>`, lalu sambungkan [pustaka Hypoverum](../../../scripts/aset-bersama/hypoverum/README.md#pasang-di-proyek).
8. Buat adegan yang memuat jawaban terbesar lebih dahulu. Susun adegan lain sesudahnya.
9. Tambahkan caption, musik, dan efek suara.
10. Jalankan [pemeriksaan hasil](references/panduan.md#periksa-hasil), lalu laporkan temuannya.

## Cakupan permintaan

Ikuti [cakupan permintaan bersama](../../bersama/produksi.md#cakupan-permintaan). Jika topik memerlukan kostum, latar, gerakan, atau benda baru, buat di proyek lebih dahulu. Usulkan pemindahannya ke pustaka jika dapat dipakai lagi.
