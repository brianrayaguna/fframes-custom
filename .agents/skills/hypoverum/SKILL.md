---
name: hypoverum
description: >-
  Gunakan untuk profil Hypoverum, video edukasi Indonesia 9:16 atau 16:9
  dengan tokoh putih berkepala hampir bulat dalam ilustrasi 2D bertinta,
  serta pekerjaan pada gaya gambar, pustaka, atau aset profil ini.
---

# Hypoverum

Gambar tokoh dengan kepala putih hampir bulat, pipi yang sedikit berbeda dan dagu pendek yang bergeser dari tengah. Pertahankan kontur gelap, bayangan bertepi tegas dan latar bertekstur cat. Saat tokoh bereaksi, pilih bagian yang bergerak sesuai makna ucapan. Tatapan dapat berpindah lebih dahulu sementara tubuh tetap diam.

Baca [aturan produksi bersama](../../bersama/produksi.md). Tentukan berkas yang perlu dikerjakan menurut [cakupan permintaan](../../bersama/produksi.md#cakupan-permintaan).

## Video acuan

Untuk produksi rutin, gunakan panduan dan pustaka. Saat menilai garis, ekspresi, perspektif atau gerak kamera, buka bagian yang relevan dari video acuan utama, `references/video/acuan-utama.mp4` di folder profil ini. Cocokkan nomor frame dengan [pengukuran 60 fps](../../../research/hypoverum/ukur-akting/README.md).

Video disimpan secara lokal di luar Git. Jika berkas belum tersedia, gunakan tabel pengukuran. Untuk mengukur ulang, periksa sidik berkas sebelum memilih salinan.

## Pilih jalur gambar

| Jalur | Pakai saat | Alat utama |
|---|---|---|
| Blender + Skia (2D lembaran) | Bidikan dengan pose tetap, detail lipatan pakaian tinggi, genggaman benda khusus, atau mata goyang Flofarana | `gambar.sh` (`tokoh`, `wajah`), `hypoverum::panggung` |
| Rust 3D (`tokoh3d` + `tinta`) | Kamera mengitari tokoh di ruang 3D, transisi pose kontinu, atau sudut pandang orang pertama (`lengan_pov`) | `hypoverum::tokoh3d`, `hypoverum::tinta` (fitur `judul`) |

## Pilih pekerjaan

Pilih [koleksi Hypoverum dan aset bersama](../../bersama/aset.md#pilih-koleksi). Untuk mencari ID khusus, jalankan `just aset cari --profil hypoverum`.

| Pekerjaan | Mulai di sini |
|---|---|
| Menyusun video | [Format dan cerita](references/panduan.md#pilih-format). Untuk 16:9, lanjutkan ke [babak dan komposisi mendatar](references/panjang.md). |
| Mengarahkan gambar | [Garis dan warna](references/panduan.md#pilih-gaya-gambar), [wajah](references/panduan.md#gambar-wajah), [ruang dan kamera](references/panduan.md#pilih-sudut-kamera) |
| Menggerakkan kamera | [Pilih patokan dan laju](references/panduan.md#gerakkan-kamera), [atur posisi dan skala di layar](../../../scripts/aset-bersama/hypoverum/README.md#bidik-satu-patokan), [ukur gerak pada lima video](../../../research/hypoverum/kamera.md) |
| Menyambung bidikan | [Cara masuk](references/panduan.md#peralihan) dan [`Sambungan` untuk ruang 3D](../../../scripts/aset-bersama/hypoverum/README.md#sambungkan-bidikan-3d) |
| Memakai aset yang tersedia | [Koleksi siap pakai](../../../scripts/aset-bersama/hypoverum/README.md#pakai-gambar-dari-koleksi), [isi pustaka](../../../scripts/aset-bersama/hypoverum/README.md#isi-yang-tersedia) dan [aset bersama](../../bersama/produksi.md#aset) |
| Menggambar tubuh atau kostum | [Kaki penopang](references/panduan.md#tentukan-kaki-penopang), [tumpuan dan potongan pakaian](../../../scripts/aset-bersama/hypoverum/README.md#atur-tumpuan) dan [tambahan untuk episode](../../../scripts/aset-bersama/hypoverum/README.md#tambah-gambar-untuk-episode) |
| Mengubah mimik pada satu pose | [Akting wajah](../../../scripts/aset-bersama/hypoverum/README.md#akting-wajah) |
| Memeriksa sebuah potongan | [Pemeriksaan gambar](references/panduan.md#periksa-hasil) dan [editing-decisions](../../../skills/editing-decisions/SKILL.md) |
| Memakai API, merender atau memeriksa media | [fframes-video](../../../skills/fframes-video/SKILL.md) |
| Menelusuri ukuran atau memperbaiki profil | [Riset dan metode ukur](../../../research/hypoverum/README.md) dan [pemeliharaan profil](../../bersama/produksi.md#pemeliharaan-profil) |

## Produksi video bernarasi

1. Jika rekaman belum tersedia, minta rekaman narasi.
2. Dengarkan seluruh rekaman. Catat awal dan akhir tiap kata. Sebelum memakai layanan berbayar, periksa izin pengguna.
3. Pilih format. Tandai kata yang mengungkap jawaban. Periksa nama, angka dan satuan pada sumber tepercaya.
4. Buat [daftar adegan](references/panduan.md#buat-daftar-adegan). Bedakan saat penonton melihat penyebab, saat tokoh menyadarinya dan saat reaksinya terbaca. Catat gerak kamera, [cara masuk](references/panduan.md#peralihan), dan [suasana musik](../../bersama/audio.md#pilih-suasana-musik).
5. [Siapkan proyek](../../../scripts/aset-bersama/hypoverum/README.md#pasang-di-proyek) sebagai [proyek mandiri](../../bersama/aset.md#proyek-mandiri). Jika perlu menggambar aset baru, tulis pilihannya di `gambar/daftar.py`.
6. Buat [contoh awal](../../bersama/produksi.md#contoh-awal). Uji juga bidikan yang paling menentukan pemahaman penonton. Periksa siluet, tatapan, kontak tangan dan gerak kamera pada ukuran ekspor.
7. Lengkapi adegan mengikuti rekaman. Atur [teks ucapan](references/panduan.md#tulis-caption) dan [suara](references/panduan.md#susun-suara) dengan Profil::Hypoverum. Jalankan `just audio NAMA hypoverum`.
8. Tulis [deskripsi YouTube](references/panduan.md#buat-dokumen-deskripsi). Jalankan `just mandiri NAMA`. Render video. Jalankan `just visual NAMA hypoverum` dan [pemeriksaan akhir](references/panduan.md#periksa-hasil).
