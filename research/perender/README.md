# Waktu render satu adegan 3D di Apple M1

Pengukuran 2 Januari 2027 ini memakai kode mesin pada `ce06186449`, Rust 1.100.1, macOS 27.3.1, Apple M1 dengan 8 inti CPU dan memori 8 GB. Angka berikut membantu memilih cara merender adegan ini. Ukur ulang dengan model, cahaya, dan kamera episode sebelum menaksir waktu produksi.

## Hasil

Tabel menampilkan median dalam milidetik per frame. Dua angka di dalam kurung menunjukkan waktu terpendek dan terpanjang dari sembilan frame setelah pemanasan. Lihat [72 pengukuran](apple-m1.csv) dan [kode pengujian](../../scripts/aset-bersama/pustaka/examples/ukur_perender.rs).

| Perangkat | Piksel | Raster (ms) | Penelusuran jalur cahaya (ms) |
| --- | --- | ---: | ---: |
| CPU | 640 × 360 | 15,3 (14,7–15,9) | 308,0 (280,8–317,1) |
| Metal | 640 × 360 | 1,8 (1,4–2,5) | 258,3 (231,4–264,4) |
| CPU | 2560 × 1440 | 215,6 (201,1–227,7) | 5638,4 (4602,9–5768,5) |
| Metal | 2560 × 1440 | 14,9 (9,1–18,3) | 4012,7 (3513,4–4097,2) |

Untuk mengatur komposisi dan gerak kamera, raster di Metal memberi umpan balik tercepat dalam uji ini. Jika penonton perlu melihat warna dinding memantul ke lantai atau bayangan dari lampu titik, uji juga hasil penelusuran jalur cahaya. Delapan sampel per piksel masih dapat menimbulkan bintik atau kedipan. Periksa beberapa frame berurutan.

## Cara mengulang

Dari akar repositori, jalankan perintah berikut dengan beban mesin serendah mungkin.

```sh
just ukur-perender gpu 640 9
just ukur-perender gpu 2560 9
just ukur-perender cpu 640 9
just ukur-perender cpu 2560 9
```

- Gunakan mode rilis. Setiap proses mengukur satu perangkat dan satu ukuran 16:9. Simpan keluaran standar sebagai CSV. Informasi perangkat dicetak ke keluaran galat. Untuk GPU, pastikan API sesuai, `software: false`, dan raster mendeteksi GPU. Jika perangkat tidak tersedia, pengujian berhenti.
- Adegan memuat lantai, dinding merah, bola logam, balok yang berputar, cahaya studio, matahari, serta lampu titik. Kedua metode memakai pose dan kamera yang sama untuk setiap pasangan. Metode yang dijalankan pertama bergantian. Pasangan pertama memanaskan jalur render dan tidak masuk CSV.
- Raster memakai setelan bawaan. Penelusuran jalur cahaya memakai 8 sampel per piksel dan batas 4 pantulan. Pengukuran mencakup pembuatan `RayScene` tiap pose, pengolahan warna, serta pembacaan RGBA ke CPU. Pemeriksaan ukuran, jumlah RGB, dan perubahan gambar berlangsung setelah pengukuran.
- Uji ini mengukur biaya dua metode dengan hasil pencahayaan berbeda. Uji tidak mencakup Blender, pengurangan derau, komposisi Skia, atau enkode MP4. Jumlah RGB membantu mendeteksi keluaran kosong atau berulang. Untuk menguji kebenaran bayangan, jalankan `cargo test -p fframes_three_d --test path_tracer`.
