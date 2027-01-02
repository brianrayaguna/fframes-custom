# Waktu render satu adegan 3D di Apple M1

Pengukuran 2 Januari 2027 ini memakai mesin 3D dari upstream [`8c2d67ca`](https://github.com/dmtrKovalenko/fframes/commit/8c2d67ca82d4c8a7cad14af8738b3b7f7bfd2c0d), Rust 1.100.1, macOS 27.3.1, Apple M1 dengan 8 inti CPU dan memori 8 GB. Angka berikut membantu memilih cara merender adegan ini. Ukur ulang dengan model, cahaya, dan kamera episode sebelum menaksir waktu produksi.

## Hasil

Tabel menampilkan median putaran pertama dalam milidetik per frame. Dua angka di dalam kurung menunjukkan waktu terpendek dan terpanjang dari sembilan frame setelah pemanasan. Lihat [72 pengukuran awal dan 18 pengukuran ulang](apple-m1.csv) serta [kode pengujian](../../scripts/aset-bersama/pustaka/examples/ukur_perender.rs).

| Perangkat | Piksel | Raster (ms) | Penelusuran jalur cahaya (ms) |
| --- | --- | ---: | ---: |
| CPU | 640 × 360 | 26,0 (18,6–32,5) | 634,8 (325,5–842,3) |
| Metal | 640 × 360 | 2,2 (1,9–3,0) | 265,7 (234,5–270,6) |
| CPU | 2560 × 1440 | 277,1 (263,4–282,6) | 7195,3 (6774,4–7969,1) |
| Metal | 2560 × 1440 | 11,7 (9,1–13,9) | 4103,0 (3544,0–4284,3) |

Pada putaran kedua di CPU pada 640 × 360, median raster menjadi 17,7 ms dan median penelusuran jalur cahaya menjadi 378,4 ms. Kedua putaran memakai biner yang sama. Jumlah nilai RGB tiap frame juga sama. Waktu render dapat berubah cukup jauh dalam satu versi mesin. Ulangi pengukuran dengan beban mesin yang sebanding sebelum menilai dampak pembaruan.

Untuk mengatur komposisi dan gerak kamera, raster di Metal memberi umpan balik tercepat dalam uji ini. Jika penonton perlu melihat warna dinding memantul ke lantai atau bayangan dari lampu titik, uji juga hasil penelusuran jalur cahaya. Delapan sampel per piksel masih dapat menimbulkan bintik atau kedipan. Periksa beberapa frame berurutan.

## Cara mengulang

Dari akar repositori, jalankan perintah berikut dengan beban mesin serendah mungkin.

```sh
just ukur-perender gpu 640 9
just ukur-perender gpu 2560 9
just ukur-perender cpu 640 9
just ukur-perender cpu 2560 9
```

- Gunakan mode rilis. Setiap proses mengukur satu perangkat dan satu ukuran 16:9. Simpan keluaran standar sebagai CSV. Saat menggabungkan hasil, tambahkan kolom `putaran` untuk menandai pengulangan pada perangkat dan ukuran yang sama. Informasi perangkat dicetak ke keluaran galat. Untuk GPU, pastikan API sesuai, `software: false`, dan raster mendeteksi GPU. Jika perangkat tidak tersedia, pengujian berhenti.
- Adegan memuat lantai, dinding merah, bola logam, balok yang berputar, cahaya studio, matahari, serta lampu titik. Kedua metode memakai pose dan kamera yang sama untuk setiap pasangan. Metode yang dijalankan pertama bergantian. Pasangan pertama memanaskan jalur render dan tidak masuk CSV.
- Raster memakai setelan bawaan. Penelusuran jalur cahaya memakai 8 sampel per piksel dan batas 4 pantulan. Pengukuran mencakup pembuatan `RayScene` tiap pose, pengolahan warna, serta pembacaan RGBA ke CPU. Pemeriksaan ukuran, jumlah RGB, dan perubahan gambar berlangsung setelah pengukuran.
- Uji ini mengukur biaya dua metode dengan hasil pencahayaan berbeda. Uji tidak mencakup Blender, pengurangan derau, komposisi Skia, atau enkode MP4. Jumlah RGB membantu mendeteksi keluaran kosong atau berulang. Untuk menguji kebenaran bayangan, jalankan `cargo test -p fframes_three_d --test path_tracer`.
