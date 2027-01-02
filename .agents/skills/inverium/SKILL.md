---
name: inverium
description: >-
  Gunakan untuk Inverium, produksi cerita panjang 16:9 bernarasi dengan lukisan
  gouache, tinta dan cat air, serta analisis atau revisi profil Inverium.
  Topik sejarah saja tidak menentukan profil.
---

# Inverium

Baca [aturan bersama](../../bersama/produksi.md) dan ikuti [cakupan permintaan](../../bersama/produksi.md#cakupan-permintaan). Untuk analisis atau perbaikan profil, mulai dari [pengukuran dan contoh bertanda waktu](../../../research/inverium/README.md). Untuk revisi episode, buka bagian yang terkait saja.

## Produksi episode

Pilih [koleksi Inverium dan aset bersama](../../bersama/aset.md#pilih-koleksi). Untuk mencari ID khusus, jalankan `just aset cari --profil inverium`.

1. Jika hanya ada naskah, susun [cerita](references/cerita.md) dengan waktu sementara. Sebelum mengunci waktu, dapatkan rekaman narasi. Pertahankan urutan dan jeda rekaman.
2. Buat proyek mandiri dengan `just new NAMA --format landscape --fps 24 --backend skia-metal`. Ikuti [fframes-video](../../../skills/fframes-video/SKILL.md) untuk API. Gunakan [ukuran ekspor mendatar](../../bersama/produksi.md#ekspor) dan `gop_size: 12`.
3. Ambil waktu kata dan buat SRT dengan [perintah transkripsi](references/cerita.md#waktu-kata). Simpan teks ucapan di SRT. Gunakan tulisan di layar untuk informasi yang perlu dilihat.
4. Tentukan apa yang berubah bagi penonton dan pilih [bukti visual](references/visual.md#pilih-bukti). Terjemahkan keputusan [lukisan dan tipografi](references/gaya.md), [kamera dan aksi](references/gerak.md) serta [suara](references/suara.md) ke [satu rangkaian](references/visual.md#jalankan-daftar-adegan). Pakai rangkaian yang sama di `render_frame` dan `audio`. Susun ulang dari transkrip setiap kali rekaman berubah.
5. Siapkan [pustaka dan tekstur](references/gaya.md#siapkan-alat). Ikuti [langkah produksi pemeran, tangan, latar, kuas dan lapisan](references/bengkel.md) pada bagian paling berisiko. Uji satu perubahan makna pada gambar dan suara sesuai [prosedur contoh awal](../../bersama/produksi.md#contoh-awal).
6. Setelah arah visual ditetapkan, buat adegan per bab. Uji batas antarbab dengan [pemeriksaan Inverium](references/periksa.md). Perbaiki penyebab setiap temuan sebelum merender ulang rentang yang terdampak.
7. Jalankan pemeriksaan akhir dan ekspor. Laporkan video, SRT, sumber dan bagian yang belum teruji.
