# Pengukuran Geoverum

[Panduan produksi](panduan.md) memakai hasil analisis Kasir, Talenan, Permen, dan Nasgor pada 19 Desember 2026.

[Laporan Geoverum](../../../../research/geoverum/README.md) menjelaskan metode dan kolom data. Jika tersedia di komputer ini, buka `research/geoverum/bedah-geoverum.html` untuk memutar cuplikan.

Keempat video memakai 1080 × 1920 piksel pada 30 frame per detik. F0 adalah frame pertama. Rentang tertulis mencakup kedua ujung. Kolom `akhir_eksklusif` di CSV menunjuk frame pertama setelah rentang.

## Narasi dan caption

| Video | Narator keluar | Narator kembali | Akhir kalimat | Awal video |
| --- | --- | --- | --- | --- |
| Kasir | F24 | F1128 | "pantesan" | "banyak minimarket" |
| Talenan | F17 | F1143 | "karena" | "salah pilih talenan" |
| Permen | F24 | F1108 | "cuman kadang" | "warna merah" |
| Nasgor | F19 | F948 | "yang jadi pertanyaan" | "kenapa" |

Caption terakhir Kasir muncul di F1130, dua frame setelah wajah narator kembali. Di Nasgor, caption terakhir muncul di F946, dua frame sebelum wajah kembali.

| Video | Jumlah caption | Median durasi dalam frame | Median kata |
| --- | ---: | ---: | ---: |
| Kasir | 43 | 26 | 2 |
| Talenan | 45 | 25 | 3 |
| Permen | 43 | 27 | 2 |
| Nasgor | 39 | 26 | 2 |

Dari 170 caption, 25 berisi satu kata, 69 berisi dua kata, 59 berisi tiga kata, dan 17 berisi empat kata. Median durasi gabungan adalah 25 frame atau 0,83 detik. Kata "tapi" di Talenan F814 sampai F819 hanya bertahan 6 frame. Frasa "dan warna kurang merata" di Permen F1060 sampai F1106 bertahan 47 frame.

## Huruf dan label

Pusat caption berada di sekitar x = 540. Warna bagian dalam huruf mendekati `#FCFCFC`. Batas bawah huruf tanpa ekor berada di sekitar y = 1388 untuk Kasir, 1399 untuk Talenan, 1397 untuk Permen, dan 1392 untuk Nasgor. Huruf g, p, y, dan j dapat melewati batas ini.

Caption turun sekitar 165 sampai 175 piksel di Talenan F851 sampai F918 dan Nasgor F334 sampai F407. Posisi ini memberi ruang untuk perbandingan usia dan piring di depan koki.

Inter 24pt Bold pada ukuran sekitar 66 piksel mendekati median lebar caption yang terpusat. Nama font asli, jarak antarkarakter, dan pengaturan bayangan tidak bisa dipastikan dari gambar. Angka 24pt dan 18pt merupakan bagian dari nama varian Inter di proyek.

Koordinat berikut menunjukkan sudut kiri atas kotak. Warna menunjukkan median piksel merah pada frame contoh.

| Video | Frame | Teks pada label | x, y | Lebar × tinggi dalam piksel | Warna |
| --- | ---: | --- | --- | --- | --- |
| Kasir | 96 | ANTI-CRIME ORANGE BALL | 94, 965 | 926 × 127 | `#FD0000` |
| Talenan | 901 | 20 TAHUN | 258, 1122 | 395 × 96 | `#FB0000` |
| Talenan | 901 | 18 TAHUN | 614, 264 | 364 × 90 | `#FD0000` |
| Talenan | 1028 | MAPLE / JATI | 214, 180 | 738 × 146 | `#FC0000` |
| Permen | 183 | 70 RIBU EKOR | 236, 464 | 602 × 101 | `#FC0000` |
| Permen | 230 | 70 RIBU EKOR | 272, 166 | 506 × 84 | `#FB0000` |
| Permen | 230 | 0.5KG | 374, 1106 | 316 × 102 | `#FC0000` |
| Nasgor | 62 | BEKAS | 212, 382 | 695 × 184 | `#FA0000` |
| Nasgor | 250 | BARU | 128, 552 | 310 × 124 | `#FB0000` |
| Nasgor | 250 | BEKAS | 612, 552 | 352 × 124 | `#FC0000` |
| Nasgor | 775 | BACILLUS CEREUS | 149, 501 | 809 × 115 | `#FB0000` |

## Gerak dan perpindahan adegan

Setiap angka berikut mewakili satu frame berurutan. Pengukuran memakai siluet atau garis pada gambar 180 × 320 piksel. Posisi garis di tabel sudah mengikuti lebar kanvas 1080 piksel. Sampel ini menunjukkan bentuk gerak tanpa mengidentifikasi fungsi interpolasi asli.

| Gerak | Frame | Nilai per frame |
| --- | --- | --- |
| Lebar bola Kasir sebagai persentase lebar akhir | F516 sampai F524 | 8, 26, 69, 90, 94, 97, 99, 100, 100 |
| Lebar label Permen sebagai persentase lebar akhir | F171 sampai F179 | 26, 51, 72, 86, 92, 96, 98, 100, 100 |
| Posisi x garis pembagi Nasgor dalam piksel | F220 sampai F233 | 1062, 1020, 978, 942, 888, 840, 780, 732, 678, 636, 600, 570, 552, 540 |

Bola dan label membesar dari tengah lalu berhenti tanpa pantulan yang jelas. Garis pembagi melambat ketika mendekati tengah piring.

| Video | Bagian yang menunjukkan teknik penyuntingan |
| --- | --- |
| Kasir | Usapan kain memberi hasil berbeda pada F193 sampai F265 dan F439 sampai F515. Ikon mundur muncul pada F335 sampai F360. Putaran ke polisi berlangsung pada F1007 sampai F1023. |
| Talenan | Kamera mengikuti celah hingga sikat pada F107 sampai F326. Ikon mundur muncul pada F790 sampai F818. Perbandingan usia berlangsung pada F851 sampai F913. |
| Permen | Kamera mendekati permen pada F53 sampai F59. Lingkaran permen berubah menjadi cobek pada F96 sampai F106. Susunan bahan dan hasil bertahan sampai F259. Ikon maju muncul pada F395 sampai F421. Garis menghubungkan tiga piring ke gambar otak pada F592 sampai F657. |
| Nasgor | Kamera mendekati wajan pada F39 sampai F49. Lingkaran piring berpindah ke meja pada F179 sampai F193. Wajan menggantikannya mulai F279. Bandingkan mata koki di F355, F366, dan F380. Ikon mundur muncul pada F648 sampai F675. Putaran menuju pembeli berlangsung pada F890 sampai F908. |

## Warna dan cahaya

Y05, Y50, dan Y95 menunjukkan persentil luma pada skala 0 sampai 255. S menunjukkan rata-rata saturasi HSV satu frame. Tabel memakai median tiap ukuran sepanjang adegan, termasuk teks dan objek di depan kamera.

| Video dan frame | Y05 | Y50 | Y95 | S | Detail yang terlihat |
| --- | ---: | ---: | ---: | ---: | --- |
| Kasir F361 sampai F515 | 9 | 37 | 148 | 0,17% | Kilas balik hampir tanpa warna. Bola oranye muncul pada F516. |
| Kasir F526 sampai F584 | 49 | 88 | 147 | 27,8% | Warna latar kembali setelah bola. Kilau bola tetap tajam di depan latar kabur. |
| Talenan F121 sampai F229 | 16 | 172 | 219 | 20,2% | Celah gelap dan sisa merah terlihat di plastik terang. |
| Talenan F567 sampai F647 | 9 | 48 | 128 | 59,3% | Bakteri hijau terlihat di antara serat kayu cokelat. |
| Permen F59 sampai F95 | 50 | 137 | 205 | 51,2% | Serangga gelap menonjol pada permen merah mengilap. |
| Nasgor F749 sampai F790 | 94 | 201 | 218 | 17,7% | Batas bulir tetap terlihat di balik bakteri hijau dan label merah. |

Nilai ini menggambarkan gambar akhir. Video tidak menyimpan pengaturan kamera atau koreksi warna yang menghasilkan tampilan tersebut.

## Musik

Tempo dalam panduan merupakan tafsiran pola berulang. Frekuensi yang menonjol dapat berasal dari harmonik atau efek suara. Rekaman akhir tidak memastikan judul lagu, instrumen, birama, atau ketukan pertama.

| Video | Pola yang terdengar atau terukur |
| --- | --- |
| Kasir | Energi pada selisih kanal stereo berulang sekitar 2,82 detik. Sebagian nada berjarak 0,53 detik. Puncak muncul di sekitar 330, 390, dan 440 Hz. Pola ini dapat dihitung pada 85 atau 170 ketukan per menit. |
| Talenan dan Nasgor | Pola berulang sekitar 4,49 dan 8,97 detik. Nada sekitar 450, 340, 220, dan 330 Hz muncul pada detik 1,56, 6,05, 6,86, dan 10,58. Pada paruh kedua, energi dekat 3,35 kHz berdenyut setiap 0,56 detik. |
| Permen | Motif berulang setiap 4, 8, dan 16 detik. Nada sekitar 440 Hz bergantian dengan nada lebih rendah. Bas pada 70 sampai 110 Hz makin jelas sekitar detik ke-16. |

Pada detik ke-10 sampai ke-11, kemiripan kosinus antara sinyal selisih stereo Talenan dan Nasgor mencapai 0,929. Hasil ini mendukung dugaan bahwa keduanya memakai iringan serupa.

## Efek suara

Tabel berikut membedakan perkiraan awal bunyi, frame aksi yang dipakai sebagai acuan, dan waktu energi tertinggi dalam pita frekuensi yang diperiksa. Suara narator atau musik dapat memengaruhi puncak itu.

| Video dan bunyi | Awal bunyi | Acuan aksi | Puncak pita dalam detik | Bukti |
| --- | ---: | ---: | ---: | --- |
| Nasgor, embusan rendah saat beralih ke warung | F523 | F537 | 18,055 | A |
| Nasgor, pop pertama | F792 | F794 | 26,628 | A |
| Nasgor, pop kedua | F802 | F804 | 26,962 | A |
| Nasgor, pop ketiga | F813 | F815 | 27,328 | A |
| Talenan, label usia papan | F855 | F857 | 28,635 | B |
| Talenan, kemunculan anak | F862 | F865 | 28,855 | A |
| Talenan, label usia anak | F878 | F878 | 29,388 | A |

Dalam catatan audio, A menandai bukti kuat. B menandai perkiraan karena bunyi lain ikut terdengar. C menandai dugaan lemah. Dari 149 anotasi efek, 76 masuk kelas A, 68 kelas B, dan 5 kelas C.

Di Nasgor, desis mulai sekitar F533 saat embusan rendah masih berlangsung. Embusan mereda setelah F560. Garis bas dan desis dapat mewakili bagian dari satu sampel. Interjeksi koki pada F367 sampai F386 mengisi jeda sebelum frasa "ala restoran".

### Bunyi yang berulang

Frame di bawah menandai awal cuplikan pembanding. Pengukuran memakai kemiripan kosinus pada cuplikan yang sejajar. Nilai yang mendekati 1 menunjukkan bentuk gelombang yang mirip. Angka ini tidak mengidentifikasi berkas suara asal.

| Bunyi | Awal cuplikan | Panjang | Kemiripan |
| --- | --- | ---: | ---: |
| Sapuan pendek | Kasir F183 dibandingkan dengan Talenan F489, F558, F916, Permen F309, dan Nasgor F406 | 9 frame | 0,983 sampai 0,990 |
| Embusan panjang | Kasir F264 dibandingkan dengan Talenan F107 dan Nasgor F531 serta F886 | 21 frame | 0,994 sampai 0,995 |
| Seret bilah | Talenan F46 dibandingkan dengan F141, F166, dan F190 | 3 frame | 0,907 sampai 0,947 |
| Gesekan sikat | Talenan F306 dibandingkan dengan F360 dan F397 | 3 frame | 0,839 sampai 0,877 |
| Cairan | Kasir F202 dibandingkan dengan F372 | 3 frame | 0,833 |
| Klik grafis | Talenan F880 dibandingkan dengan Talenan F1016, Permen F660 dan F737, serta Nasgor F585 | 3 frame | 0,704 sampai 0,951 |

Sapuan dan embusan memakai selisih kanal stereo. Empat baris lainnya memakai sinyal tengah dengan frekuensi di bawah 2,6 kHz yang dilemahkan. Berkas `research/geoverum/data/kecocokan.csv` memuat semua pasangan, termasuk yang kemiripannya rendah.

## Kenyaringan rekaman

LUFS mengukur kenyaringan keseluruhan. dBTP mengukur puncak sinyal termasuk perkiraan di antara sampel. LRA menunjukkan rentang kenyaringan dalam LU.

| Video | Kenyaringan dalam LUFS | Puncak dalam dBTP | LRA dalam LU |
| --- | ---: | ---: | ---: |
| Kasir | −16,58 | −1,99 | 2,0 |
| Talenan | −16,51 | +0,20 | 1,5 |
| Permen | −16,50 | −4,13 | 1,8 |
| Nasgor | −16,26 | +0,17 | 1,7 |

Puncak Talenan dan Nasgor melampaui 0 dBTP. Panduan produksi menyisakan ruang agar hasil enkode tidak mencapai batas itu.

Proyek Torani memakai −26 LUFS untuk musik dan −28,5 LUFS untuk kumpulan efek. Nilai tersebut berlaku untuk Torani. Empat rekaman di atas hanya menyediakan campuran akhir. Volume tiap jalur, kompresi, pemerataan frekuensi, gema, posisi stereo, dan penurunan musik saat narator berbicara tidak diketahui.
