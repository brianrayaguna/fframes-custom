---
name: inverium
description: >-
  Gunakan untuk Inverium, produksi cerita panjang 16:9 bernarasi dengan lukisan
  gouache, tinta dan cat air, serta analisis atau revisi profil Inverium.
  Topik sejarah saja tidak menentukan profil.
---

# Inverium

Baca [aturan bersama](../../bersama/produksi.md) dan ikuti [cakupan permintaan](../../bersama/produksi.md#cakupan-permintaan). Untuk analisis atau perbaikan profil, mulai dari [pengukuran dan contoh bertanda waktu](../../../research/inverium/README.md). Untuk revisi episode, buka bagian yang terkait saja.

## Pilih pekerjaan

Pilih [koleksi Inverium dan aset bersama](../../bersama/aset.md#pilih-koleksi). Untuk mencari ID khusus, jalankan `just aset cari --profil inverium`.

| Yang dikerjakan | Buka |
|---|---|
| Naskah, rekaman dan waktu kata | [Cerita](references/cerita.md) |
| Memilih gambar untuk kalimat, daftar adegan | [Visual](references/visual.md) |
| Gouache, tinta, cahaya dan tulisan | [Gaya](references/gaya.md) |
| Pemeran, tangan, pose dan latar | [Bengkel](references/bengkel.md) |
| Kamera, paralaks, pose bertahap dan peralihan | [Gerak](references/gerak.md) |
| Musik, ruang dan aksen | [Suara](references/suara.md) |
| Menjalankan alat, isi `daftar.py`, Rust, merakit film | [Pustaka](../../../scripts/aset-bersama/inverium/README.md) |
| Memeriksa hasil | [Periksa](references/periksa.md) |

## Produksi episode

1. Jika hanya ada naskah, susun [cerita](references/cerita.md) dengan waktu sementara. Sebelum mengunci waktu, dapatkan rekaman narasi. Pertahankan urutan dan jeda rekaman.
2. Jalankan `just new NAMA --profil inverium --backend skia-metal` di Mac. Sebelum menyunting sumber, jalankan [tahap mulai](../../../scripts/aset-bersama/inverium/README.md#mulai-episode). Ikuti [fframes-video](../../../skills/fframes-video/SKILL.md) untuk API. Gunakan [ukuran ekspor mendatar](../../bersama/produksi.md#ekspor) pada 24 fps.
3. Ambil waktu kata dan buat SRT dengan [perintah transkripsi](references/cerita.md#waktu-kata). Simpan teks ucapan di SRT. Gunakan tulisan di layar untuk informasi yang perlu dilihat.
4. Tentukan apa yang berubah bagi penonton dan pilih [bukti visual](references/visual.md#pilih-bukti). Susun keputusan gambar, kamera dan suara dalam [satu rangkaian](references/visual.md#jalankan-daftar-adegan). Pakai rangkaian yang sama di `render_frame` dan `audio`. Susun ulang dari transkrip setiap kali rekaman berubah.
5. Tulis pemeran, tempat dan pose bagian paling berisiko di [daftar.py](../../../scripts/aset-bersama/inverium/README.md#isi-daftarpy). Setelah tahap `semua`, periksa tekstur kuas pada satu frame dengan [Skia CPU dan GPU](../../../scripts/aset-bersama/inverium/README.md#mulai-episode). Uji satu perubahan makna pada gambar dan suara sesuai [prosedur contoh awal](../../bersama/produksi.md#contoh-awal).
6. Setelah arah visual ditetapkan, kerjakan satu bab sampai selesai sebelum bab berikutnya. Tambah pose dan latar bab itu ke daftar, render rentangnya, lalu uji batas antarbab dengan [pemeriksaan Inverium](references/periksa.md). Perbaiki penyebab setiap temuan sebelum merender ulang.
7. Jalankan `just mandiri NAMA`. [Rakit film](../../../scripts/aset-bersama/inverium/README.md#rakit-film-panjang). Periksa [MP4 akhir dan SRT](references/periksa.md). Laporkan video, SRT, sumber dan bagian yang belum teruji.
