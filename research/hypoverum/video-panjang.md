# Riset video panjang Hypoverum

Pengukuran untuk [panduan video panjang](../../.agents/skills/hypoverum/references/panjang.md) memakai satu video sejarah tentang Perang Teluk. Baris 5 di [data sumber](referensi.csv) mencatat resolusi 854 × 428 pada 30 fps. [Riset gaya tinta](gaya-tinta.md) menggunakan salinan 60 fps untuk memeriksa garis dan gerak wajah.

| Ukuran | Hasil |
|---|---|
| Berkas | 854 × 428 piksel (2:1), 30 fps, 49.684 frame, 27 menit 36 detik |
| Y10 / Y50 / Y90 | 32 / 133 / 224 |
| Kenyaringan | −15,4 LUFS, rentang 2,9 LU, puncak sejati +0,7 dBFS |
| Narasi | 4.547 kata, 165 kata per menit |
| Jeda ucapan | 41 jeda minimal 0,4 detik. Terpanjang 2,1 detik. |
| Caption di dalam gambar | Tidak ada. Teks hanya berupa label, tahun, nama, dan papan. |

## Susunan

| Waktu | Isi |
|---|---|
| 0:00 sampai 0:41 | Satu kejadian di satu ruangan, tanpa judul |
| 0:41 sampai 1:03 | Pertanyaan besar dengan cuplikan babak mendatang |
| 1:03 sampai 1:06 | Judul seri |
| 1:17 sampai 2:13 | Sponsor |
| 2:13 sampai 4:32 | Latar belakang, mundur ke masa setelah Perang Dunia II |
| 4:32 sampai 4:55 | Narasi kembali ke kejadian pembuka |
| 7:39 | Perang pertama. Penghitung babak muncul di 7:41. |
| 13:50 | Invasi Kuwait, awal perang kedua. Penghitung muncul di 15:23. |
| 17:14 | Penghitung muncul lagi dengan panah ke kotak ketiga yang kosong |
| 22:34 | Perang ketiga |
| 26:44 sampai 27:14 | Akibat |
| 27:15 sampai 27:24 | Penutup di teras |
| 27:24 sampai 27:36 | Layar akhir berisi kredit dan iklan |

Penghitung 7:41 dan 15:23 meluncur masuk selama 0,5 sampai 0,8 detik. Seluruh penanda pertama tampil sekitar 6 detik.

## Tempo dan letak potongan

Calon potongan memakai skor perubahan adegan FFmpeg di atas 0,3 dengan jarak minimal 0,25 detik. Peralihan larut dan potongan antara dua gambar yang mirip tidak terhitung, sehingga jumlah adegan sebenarnya lebih besar.

| Bagian | Median jarak | Paling panjang |
|---|---:|---:|
| Pembuka, 0:00 sampai 1:03 | 3,6 detik | 8,5 detik |
| Latar belakang | 9,6 detik | 29,8 detik |
| Perang pertama | 11,9 detik | 32,7 detik |
| Perang kedua | 8,9 detik | 36,7 detik |
| Perang ketiga | 10,7 detik | 24,1 detik |

Dari 152 potongan di luar sponsor, 66% jatuh 0 sampai 0,5 detik sebelum awal kalimat. Untuk waktu acak, angkanya sekitar 8%. Puncaknya berada 0,3 sampai 0,4 detik sebelum kalimat. Pada 38 awal ucapan setelah jeda, selisih median antara cap waktu transkripsi dan naiknya energi suara adalah 0 detik. Jadi, cap waktu transkripsi tidak terlambat secara sistematis.

## Gambar

Porsi berikut diperkirakan secara visual dari satu frame per detik, dengan kesalahan sekitar 5 sampai 10 poin.

| Jenis | Empat bagian video | Rata-rata |
|---|---|---:|
| Tokoh dalam tempat | 42, 55, 50, 57% | 51% |
| Peta, termasuk tokoh di atasnya | 28, 22, 29, 19% | 25% |

| Unsur | Pengamatan |
|---|---|
| Tokoh seluruh badan | Tinggi 70 sampai 85% kanvas |
| Kepala pada gambar setengah badan | Tinggi 57 sampai 65%, lebar 29 sampai 35% |
| Dua tokoh | Pusat di sekitar x 33% dan 70% |
| Lencana tahun | Kanan atas, lebar 14 sampai 21%, tinggi 10 sampai 12% |
| Kotak penghitung | x 14 sampai 31%, 42 sampai 59%, 70 sampai 87%, dan y 36 sampai 71% |
| Perubahan pada peta | Setiap 0,5 sampai 3 detik |
| Geser pelan | Sekitar 10% lebar dalam 9 detik, atau 3% dalam 8 detik |
| Pindah fokus | 0,2 sampai 0,6 detik |
| Larut | 0,4 sampai 0,9 detik |
| Mundur dari peta ke ruangan | 0,5 detik (14:21) |
| Memudar ke hitam | Turun 0,5 detik, hitam 0,5 detik (26:43) |

## Yang tidak ditiru

- Sponsor selama 56 detik tepat setelah pembuka.
- Darah, eksekusi, dan jenazah yang diperlihatkan, terutama yang berdampingan dengan lelucon (6:10, 10:49, 26:39).
- Meme, tokoh berhak cipta, dan karikatur agama (7:06, 8:06, 16:22).
- Arsip tanpa sumber yang terlihat (26:26).
- Puncak sejati di atas 0 dBFS.

## Metode dan batas

1. Empat analis membaca seluruh video pada satu frame per detik dan memeriksa momen terpilih pada 10 frame per detik. Porsi, posisi, dan persentase berasal dari pengamatan itu.
2. Penghitung babak, peta di layar rapat, dan penutup diperiksa ulang pada frame rapat.
3. Transkrip berasal dari layanan ucapan ke teks. Beberapa nama dan angka salah tulis. Klaim sejarahnya tidak diperiksa.
4. Musik dan efek suara tidak dianalisis. Aturan jumlah lagu, lama penutup, dan format `.srt` merupakan keputusan produksi.
5. Semua angka berasal dari satu video. Pakai sebagai nilai awal.
