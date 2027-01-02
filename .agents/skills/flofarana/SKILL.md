---
name: flofarana
description: >-
  Profil fframes untuk video edukasi pendek berbahasa Indonesia dengan narasi,
  animasi patah-patah, dan mata goyang atau googly eyes. Flofarana memadukan
  tokoh baru bergaya tinta Hypoverum yang dibuat di Blender dengan foto asli
  sesuai kebutuhan cerita. Profil ini juga mencakup analisis video acuan
  dan penyuntingan panduan Flofarana.
---

# Flofarana

Flofarana memakai format tegak 9:16 pada 30 fps. Narator menjelaskan kejadian dari luar layar. Gerakkan tiap bagian gambar sesuai narasi. Saat tokoh bereaksi, tubuh dapat diam sementara mata melirik dan elemen pendukung tetap bergerak.

Gunakan Flofarana sebagai pilihan awal untuk video edukasi pendek bernarasi dalam bahasa Indonesia jika pengguna tidak memilih gaya lain. Gambar tokoh bertinta dengan gaya Hypoverum. Buat semua unsur lain tampak nyata dengan [modul `latar`](../../../scripts/aset-bersama/hypoverum/README.md#latar-dan-benda-nyata), termasuk latar, benda, hewan di lingkungan, api, asap, dan air. Pertahankan tempo dan caption khas Flofarana.

## Produksi

Untuk episode baru, jalankan `just new NAMA --profil flofarana`. Pertahankan 30 fps saat memakai alat gambar Hypoverum. Untuk menahan pose, atur waktu pergantian gambar. Biarkan kamera, tatapan, dan caption mengikuti waktunya masing-masing.

Pilih [koleksi Flofarana dan aset bersama](../../bersama/aset.md#pilih-koleksi). Untuk mencari ID khusus, jalankan `just aset cari --profil flofarana`.

Baca [aturan bersama](../../bersama/produksi.md) untuk prioritas, [kontrak lintas profil](../../bersama/produksi.md#kontrak-lintas-profil), [cakupan revisi](../../bersama/produksi.md#cakupan-permintaan), dan setelan ekspor. Ikuti [panduan produksi Flofarana](references/panduan.md) untuk menyusun adegan.

| Tahap | Pekerjaan |
| --- | --- |
| Narasi | Minta rekaman jika belum tersedia. Dengarkan seluruh rekaman, lalu tandai pembuka, kata penekanan, jeda, perubahan nada, dan penutup dalam [daftar adegan](references/panduan.md#daftar-adegan). |
| Gambar | Buat [pemeran baru di Blender](references/panduan.md#ilustrasi-bertinta) dengan alat Hypoverum. Periksa [sambungan tubuh](references/panduan.md#sambungan-tubuh) dan siapkan tinta wajah di Skia. Jika penonton perlu melihat detail asli, [telusuri sumber foto](references/panduan.md#foto-asli). |
| Animasi | Atur [pergantian pose](references/panduan.md#gerak-patah-patah) dan [arah tatapan](references/panduan.md#mata-goyang) di fframes. Untuk pose yang berulang, gunakan [FrameSequence](../../../skills/fframes-video/references/api.md#animation) hanya pada lapisan yang mengulang. Pertahankan waktu tatapan dan ucapan pada jalur narasi. Tentukan waktu [caption](references/panduan.md#caption-dan-label) dan [aksen suara](references/panduan.md#suara) secara terpisah. |
| Suara | Gunakan [Profil::Flofarana](references/panduan.md#suara) dan jalankan `just audio NAMA flofarana`. |
| Pemeriksaan | Putar video tanpa suara untuk menilai kejelasan aksi. Ikuti [pemeriksaan ekspor](../../bersama/produksi.md#pemeriksaan-akhir). Periksa [hasil render](references/panduan.md#pemeriksaan-hasil), terutama saat tangan menyentuh benda, ekspresi berganti, atau ilustrasi beralih ke foto. |

Lihat [Durian di Hotel](references/contoh.md) untuk contoh susunan lapisan dan waktu gerak dalam 15 detik. Baca [editing-decisions](../../../skills/editing-decisions/SKILL.md) untuk potongan dan jeda, serta [fframes-video](../../../skills/fframes-video/SKILL.md) untuk petunjuk teknis render dan pemeriksaan.

## Analisis dan pemeliharaan

Saat menganalisis animasi, lewati bagian yang menampilkan narator di kamera. Periksa frame sebelum dan sesudah setiap perubahan pose, kedipan, kontak, atau potongan. Bedakan gerak kamera dan gerak tokoh dengan membandingkan posisi tokoh terhadap titik tetap di dekatnya.

Catat sumber, laju video, nomor frame, dan batas pengamatan dalam laporan. Cocokkan SHA-256 untuk mencegah penghitungan ganda. Jika suara ikut dianalisis, sebutkan bagian yang didengarkan. Gunakan rekaman narasi yang sama saat membandingkan dua suntingan.

Baca [analisis animasi](../../../research/flofarana/animasi.md), [indeks riset](../../../research/flofarana/README.md), dan [petunjuk pemeriksaan ulang](../../../research/flofarana/README.md#pemeriksaan-ulang) untuk menjalankan [skrip pemeriksa](scripts/cek_referensi.py). Terapkan [aturan pemeliharaan profil](../../bersama/produksi.md#pemeliharaan-profil) untuk perubahan lintas episode.
