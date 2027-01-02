---
name: hypoverum
description: >-
  Gunakan untuk profil Hypoverum, video edukasi Indonesia 9:16 atau 16:9
  dengan tokoh bertinta berkepala putih hampir bulat di lingkungan berperspektif,
  serta pekerjaan pada gaya gambar, pustaka, atau aset profil ini.
---

# Hypoverum

Gambar tokoh dengan kepala putih hampir bulat, pipi yang sedikit berbeda dan dagu pendek yang bergeser dari tengah. Pertahankan kontur gelap dan bayangan tegas pada tokoh. Buat semua unsur selain tokoh tampak nyata, termasuk latar, perabot, benda yang dipegang, hewan di lingkungan, api, asap, dan air. Gunakan skala, bahan, arah cahaya dan kedalaman yang konsisten. Saat tokoh bereaksi, pilih bagian yang bergerak sesuai makna ucapan. Tatapan dapat berpindah lebih dahulu sementara tubuh tetap diam.

Baca [aturan produksi bersama](../../bersama/produksi.md). Tentukan berkas yang perlu dikerjakan menurut [cakupan permintaan](../../bersama/produksi.md#cakupan-permintaan).

## Pilih jalur gambar

Untuk video tegak, gunakan `just new NAMA --profil hypoverum`. Untuk [video panjang](references/panjang.md), tambahkan `--format landscape`. Pertahankan 60 fps pada kedua format. Gunakan caption di dalam gambar untuk video tegak dan SRT terpisah untuk video panjang.

Tentukan dahulu perubahan yang membuktikan ucapan dalam [daftar adegan](references/panduan.md#buat-daftar-adegan). Pilih jalur per bidikan.

| Yang perlu terlihat | Jalur |
|---|---|
| Ruangan, jalan, alam, perabot, dan efek di semua bidikan | Render dengan [modul `latar`](../../../scripts/aset-bersama/hypoverum/README.md#latar-dan-benda-nyata) di fframes, tanpa Blender. |
| Ekspresi, kostum atau genggaman dari satu sisi | Buat pose tokoh dengan Blender dan Skia melalui `gambar.sh`. Pasang lembarannya dengan [kamera yang sama](../../../scripts/aset-bersama/hypoverum/README.md#padukan-lembaran-dan-latar-3d). Samakan cahaya, tumpuan dan bagian yang saling menutupi. |
| Tokoh memegang atau memakai benda | Gambar kepalan bertinta, lalu render [benda nyata di tangan](../../../scripts/aset-bersama/hypoverum/README.md#benda-di-tangan). |
| Kamera mengitari tubuh, sudut pandang orang pertama atau kontak yang berubah sisi | Gunakan `tokoh3d` dan `tinta` dengan fitur `judul`. Untuk tangan di depan kamera, gunakan `lengan_pov`. |

## Video acuan

Untuk menilai akting, cocokkan `references/video/acuan-utama.mp4` dengan [pengukuran 60 fps](../../../research/hypoverum/ukur-akting/README.md). Untuk menilai hubungan narasi, ruang, warna dan bunyi, gunakan [analisis empat belas video pendek](../../../research/hypoverum/ruang-suara.md). Jika mengukur ulang, cocokkan sidik berkas. Jika video lokal tidak tersedia, gunakan tabel pengukuran.

## Pilih pekerjaan

Pilih [koleksi Hypoverum dan aset bersama](../../bersama/aset.md#pilih-koleksi). Untuk mencari ID khusus, jalankan `just aset cari --profil hypoverum`.

| Pekerjaan | Mulai di sini |
|---|---|
| Menyusun video | [Format dan cerita](references/panduan.md#pilih-format). Untuk 16:9, lanjutkan ke [babak dan komposisi mendatar](references/panjang.md). |
| Mengarahkan gambar | [Garis dan warna](references/panduan.md#pilih-gaya-gambar), [wajah](references/panduan.md#gambar-wajah), [ruang dan kamera](references/panduan.md#pilih-sudut-kamera) |
| Menggerakkan kamera | [Pilih patokan dan laju](references/panduan.md#gerakkan-kamera), [atur posisi dan skala di layar](../../../scripts/aset-bersama/hypoverum/README.md#bidik-satu-patokan), [ukur gerak pada lima video](../../../research/hypoverum/kamera.md) |
| Menyambung bidikan | [Cara masuk](references/panduan.md#peralihan) dan [`Sambungan` untuk ruang 3D](../../../scripts/aset-bersama/hypoverum/README.md#sambungkan-bidikan-3d) |
| Menata musik, suasana dan bunyi tindakan | [Pilih bunyi dan waktu aksen](references/panduan.md#susun-suara) |
| Memakai aset yang tersedia | [Koleksi siap pakai](../../../scripts/aset-bersama/hypoverum/README.md#pakai-gambar-dari-koleksi), [isi pustaka](../../../scripts/aset-bersama/hypoverum/README.md#isi-yang-tersedia) dan [aset bersama](../../bersama/produksi.md#aset) |
| Menggambar tubuh atau kostum | [Kaki penopang](references/panduan.md#tentukan-kaki-penopang), [tumpuan dan potongan pakaian](../../../scripts/aset-bersama/hypoverum/README.md#atur-tumpuan) dan [tambahan untuk episode](../../../scripts/aset-bersama/hypoverum/README.md#tambah-gambar-untuk-episode) |
| Mengubah mimik pada satu pose | [Akting wajah](../../../scripts/aset-bersama/hypoverum/README.md#akting-wajah) |
| Memeriksa sebuah potongan | [Pemeriksaan gambar](references/panduan.md#periksa-hasil) dan [editing-decisions](../../../skills/editing-decisions/SKILL.md) |
| Memakai API, merender atau memeriksa media | [fframes-video](../../../skills/fframes-video/SKILL.md) |
| Menelusuri ukuran atau memperbaiki profil | [Riset dan metode ukur](../../../research/hypoverum/README.md) dan [pemeliharaan profil](../../bersama/produksi.md#pemeliharaan-profil) |

## Produksi video bernarasi

1. Jika tugasnya membuat episode dan rekaman belum tersedia, minta rekaman narasi.
2. Dengarkan seluruh rekaman. Catat awal dan akhir tiap kata. Sebelum memakai layanan berbayar, periksa izin pengguna.
3. Pilih format. Tandai kata yang mengungkap jawaban. Periksa nama, angka dan satuan pada sumber tepercaya.
4. Buat [daftar adegan](references/panduan.md#buat-daftar-adegan). Bedakan saat penonton melihat penyebab, saat tokoh menyadarinya dan saat reaksinya terbaca. Catat gerak kamera, [cara masuk](references/panduan.md#peralihan), dan [suasana musik](../../bersama/audio.md#pilih-suasana-musik).
5. [Siapkan proyek](../../../scripts/aset-bersama/hypoverum/README.md#pasang-di-proyek) sebagai [proyek mandiri](../../bersama/aset.md#proyek-mandiri). Jika perlu menggambar aset baru, tulis pilihannya di `gambar/daftar.py`.
6. Buat [contoh awal](../../bersama/produksi.md#contoh-awal). Uji juga bidikan yang paling menentukan pemahaman penonton. Periksa siluet, tatapan, kontak tangan dan gerak kamera pada ukuran ekspor. Untuk menguji genggaman, ambil tiga frame berurutan di sekitar kontak. Pada 60 fps, `frame 59,60,61` mengapit detik pertama.
7. Lengkapi adegan mengikuti rekaman. Atur [teks ucapan](references/panduan.md#tulis-caption) dan [suara](references/panduan.md#susun-suara) dengan `Profil::Hypoverum`. Jalankan `just audio NAMA hypoverum`.
8. Tulis [deskripsi YouTube](references/panduan.md#buat-dokumen-deskripsi). Jalankan `just mandiri NAMA`. Render video. Periksa [berkas ekspor](../../bersama/produksi.md#pemeriksaan-akhir) dan [hasil adegan](references/panduan.md#periksa-hasil).
