# Pengukuran Geoverum

Berkas ini memuat angka dan metode dari 22 video referensi. Aturan produksi ada di [panduan](../../.agents/skills/geoverum/references/panduan.md). Angka di sini menggambarkan video yang diukur dan bukan target. [Laporan tiap video](README.md) memuat urutan gambar, cara ukur, dan batas tafsiran.

## Konvensi

- Nomor frame mengikuti laju frame video sumber dan dimulai dari F0.
- Rentang dalam teks mencakup kedua ujung. Di CSV, `akhir_eksklusif` adalah frame pertama setelah rentang.
- Kelas A berarti bukti bunyi kuat. Kelas B berarti perkiraan karena bunyi lain ikut terdengar. Kelas C berarti dugaan lemah. Utamakan kelas A, dengarkan ulang kelas B, dan jangan memakai kelas C sebagai dasar aturan.

## Memilih acuan

| Hal yang dibandingkan | Empat video dengan caption bergaris tepi | Sebelas video dengan caption berkotak |
| --- | --- | --- |
| Gambar | 4.401 frame, 146,700 detik | 22.726 frame, 550,123 detik |
| Laju | 30 fps | Tujuh pada 30, dua pada 60 dan dua pada 60000/1001 fps |
| Caption | 170, median 0,833 detik | 541, median 0,967 detik |
| Isi | 128 dari 170 memuat dua atau tiga kata | 381 dari 541 memuat dua atau tiga kata |
| Bentuk | Huruf putih dengan garis hitam | Huruf putih di atas kotak hitam |
| Penutup | Ujung kalimat bersambung ke pembuka | Kalimat selesai dalam video |
| Median kenyaringan per video | −16,505 LUFS | −17,91 LUFS |

Median durasi seluruh 711 caption adalah 0,933 detik. Pilih ukuran huruf sesuai gaya caption yang menjadi acuan proyek.

Untuk mengubah waktu ke proyek 30 fps, hitung detik tiap batas dahulu. Contoh Lebah F1052 berada pada detik 17,551. Frame proyek terdekat adalah F527. Pembagian dua menghasilkan F526 karena sumber sebenarnya memakai 60000/1001 fps. Pakai waktu asli dalam detik untuk pemicu audio.

## Tempo dan bentuk gambar pada sepuluh video

Bagian ini menggabungkan [tujuh video tambahan](tujuh-video.md) dengan Pulau, Lebah, dan Operasi. Angkanya menjadi dasar nilai awal di panduan.

| Ukuran | Hasil | Nilai awal di panduan |
| --- | --- | --- |
| Potongan pertama setelah wajah satu layar, sembilan video | Median 0,73 detik, rentang 0,27 sampai 1,40 detik | 0,7 detik, paling lambat 1,4 detik |
| Durasi 124 adegan pada tujuh video | Median 2,13 detik, persentil ke-25 sampai ke-75 sebesar 1,56 sampai 3,21 detik | 2 detik, rentang 1,5 sampai 3,2 detik |
| Durasi wajah penutup pada tujuh video | Median 2,07 detik | Sekitar 2 detik |
| Median luma pada enam video selain Supermarket | 33,0 sampai 44,6 | 33 sampai 45 |
| Silang merah, dua contoh | Sekitar 10 dan 18 frame | 10 sampai 18 frame |
| Kabur radial ke skala mikroskopis, satu contoh | Sekitar 15 frame | Sekitar 15 frame |

Median bagian aksi pada Pulau, Lebah, dan Operasi adalah 2,30, 2,68, dan 1,80 detik. Ketiganya berada di dalam rentang panduan.

Pada 283 caption berkotak dari enam video tambahan, median durasinya 0,50 detik untuk satu kata, 0,80 untuk dua kata, 1,00 untuk tiga kata, 1,25 untuk empat kata, dan 1,70 untuk lima kata. Selisihnya dari nilai awal panduan paling besar 0,15 detik, sehingga nilai awal tidak diubah.

Posisi utama caption berkotak sama dengan kelompok lama. Saat menutupi aksi, tepi bawah teks turun ke 1478 sampai 1568. Dikurangi 13 piksel, garis dasarnya 1465 sampai 1555. Panduan memakai y = 1467 dan y = 1550. Saat wajah narator berada di bawah pada Tiket pesawat, tepi bawah teks naik ke 1107, sehingga panduan memakai y = 1095.

Puncak Titanic, Menyetir pesawat, Pulau, dan Operasi melewati 0 dBTP. Median kenyaringan sepuluh video adalah −17,70 LUFS. Panduan tetap memakai −14 LUFS dan puncak di bawah −1 dBTP.

## Kemunculan narator dan cara mengakhiri cerita

Kolom "Wajah di tengah" memuat rentang kemunculan narator selama penjelasan. Kolom "Wajah di akhir" menunjukkan frame pertama saat narator kembali untuk menutup cerita. Batas transisi bertahap merupakan perkiraan.

| Sumber | Potong dari pembuka | Wajah di tengah | Wajah di akhir | Fungsi penutup |
| --- | ---: | --- | ---: | --- |
| [COVID](covid.md) | Wajah kecil memudar | Tidak ada | F3725 | Jari menunjuk ke ajakan di F3842. |
| [Dinosaurus](dino.md) | F17 | F126 sampai F147 dan F860 sampai F882 | F1499 | Minta tebakan setelah benda terang muncul lagi. |
| [Korea Utara](korea.md) | F24 | F632 sampai F661 dan F962 sampai F1007 | F1431 | Reaksi pribadi setelah dua gambar di peta. |
| [Operasi](operasi.md) | F42 | F703 sampai F743 | F1374 | Kamera di awal menjadi bahan lelucon. |
| [Pulau](pulau.md) | F41 | Tidak ada | F1397 | Pertanyaan jenaka sesudah ancaman memenuhi layar. |
| [Lebah](lebah.md) | F47 | F1052 sampai F1119 | F2427 | Minta pengalaman penonton. |
| [Amazon](amazon.md) | F19 | F1091 sampai F1118 | F1394 | Komentar tentang tempat liburan. |
| [Bakteri](bakteri.md) | F20 | F194 sampai F230 | F1395 | Peringatan disertai telunjuk. |
| [Granat](granat.md) | F63 | F1091 sampai F1133 dan sekitar F2059 sampai F2182 | F2664 | Peringatan dan angka tersendiri. |
| [Puasa](puasa.md) | F42 | Tidak ada | F3040 | Ajakan membagikan video. |
| [Laut](laut.md) | F11 | F490 sampai F516 | F1387 | Pilihan antara dua hewan. |

Sepuluh pembuka memakai wajah sebagai gambar utama. Median waktu dari pembuka hingga potongan pertama adalah 0,742 detik. Delapan video menyisipkan wajah di tengah. Di Korea Utara F632, narator membatasi pernyataannya dengan dua kata. Di Laut F490, ia menanyakan asal bukti. Di Lebah F1052, ia mulai menjelaskan jalan keluarnya. Jarak median dari kemunculan wajah terakhir ke akhir gambar sekitar 2,03 detik. Di Amazon, F1450 hanya menyisakan caption.

## Caption berkotak dan hubungannya dengan aksi

Sebelas video memuat 233 bagian aksi. Setelah pembuka tiap video dikeluarkan dari hitungan, tersisa 222 pergantian aksi. Pada 122 pergantian, caption sebelumnya masih tampil. Sebanyak 98 pergantian bertepatan dengan caption baru. Dua lainnya terjadi tanpa caption utama. Di Korea Utara, 18 dari 22 awal bagian masih memakai frasa lama. Di Lebah hanya satu dari 15. Tentukan waktu aksi dan caption secara terpisah.

Beberapa gerak dimulai sangat dekat dengan batas teks. Untuk melihat seberapa besar pengaruhnya, hitung jarak awal aksi ke kedua batas frasa. Dari 122 pergantian yang masih menampilkan caption sebelumnya, 75 berjarak setidaknya 0,1 detik dari kedua batas. Di Operasi, kamera mulai mendekat pada F287. Caption "dan pasiennya kembali sehat" sudah tampil sejak F277 dan bertahan sampai F327. Lihat [rincian setiap video](README.md#kapan-gambar-dan-caption-berganti).

| Kata menurut spasi | Jumlah | Median detik | Persentil ke-25 sampai ke-75 dalam detik |
| ---: | ---: | ---: | --- |
| 1 | 58 | 0,550 | 0,433 sampai 0,692 |
| 2 | 193 | 0,784 | 0,667 sampai 0,933 |
| 3 | 188 | 1,092 | 0,912 sampai 1,233 |
| 4 | 88 | 1,433 | 1,258 sampai 1,633 |
| 5 | 14 | 1,583 | 1,288 sampai 1,775 |

Kata "cuman" di Korea Utara F891 sampai F898 dan "karena" di Bakteri F418 sampai F425 bertahan 0,267 detik. Lima kata di COVID F3147 sampai F3302 bertahan 2,60 detik selama klip berita berganti. Di luar caption utama, COVID F109 sampai F242 memberi ruang pada nama dan F3842 sampai F3877 pada ajakan. Dinosaurus F75 sampai F124 mencakup balon dialog. Bakteri melepas teks pada F1455.

Median posisi tengah teks berada di x = 540. Lebar teks memiliki median 403 piksel, persentil ke-90 sebesar 662 piksel, dan nilai maksimum 847 piksel. Pada latar terang, tinggi kotak terukur sekitar 82 sampai 88 piksel. Tinggi 84 dan ruang samping 18 piksel adalah pilihan produksi.

| Sumber | Perkiraan garis dasar utama pada 1080 × 1920 | Saat posisi berubah |
| --- | ---: | --- |
| COVID | 1363 | F1682 sampai F1937 dekat 1605. F1938 sampai F2267 dekat 1516. |
| Dinosaurus | 1374 | Tetap saat gambar berubah menjadi penampang. |
| Korea Utara dan Bakteri | 1365 | Hanya Bakteri yang turun. F233 sampai F358 dekat 1569, F722 sampai F809 dekat 1463. |
| Operasi | 1371 | Tetap pada peralihan hijau ke biru. |
| Pulau dan Puasa | 1367 | Tetap meski angka dan label berganti. |
| Amazon | 1366 | F872 sampai F982 dekat 1440 untuk peta yang lebih tinggi. |
| Lebah dan Granat | 1424 | Posisi rendah sejak pembuka. |
| Laut | 1467 | Posisi rendah bertahan saat klip mendatar masuk. |

Dua puluh caption bergeser dari posisi utama videonya. Garis dasar merupakan taksiran dari huruf tanpa ekor. Lihat [kotak inti huruf per frasa](data/frasa.csv) sebelum mengatur ulang posisi teks.

### Uji bentuk huruf

Uji ini membandingkan [541 caption dengan enam hasil render per frasa](data/huruf.csv). fframes menggambar setiap frasa pada ukuran asli tanpa meregangkan huruf. Kolom lebar menyatakan median selisih absolut terhadap lebar inti huruf di video. Skor IoU membandingkan bentuk huruf. Semakin dekat ke 1, semakin besar bagian yang bertumpang tindih.

| Font tebal | Ukuran dalam piksel | Selisih lebar dalam piksel | Median IoU |
| --- | ---: | ---: | ---: |
| Arial | 52 | 8 | 0,593 |
| Arial | 53 | 1 | 0,897 |
| Arial | 54 | 7 | 0,649 |
| Inter 24pt | 52 | 12 | 0,438 |
| Inter 24pt | 53 | 4 | 0,638 |
| Inter 24pt | 54 | 4 | 0,722 |

Arial Bold 53 piksel memberi median IoU tertinggi pada setiap video. Di antara ukuran Inter yang diuji, 54 piksel memberi median IoU tertinggi pada setiap video. Di Amazon, selisih lebar mediannya nol, tetapi hanya 34 dari 49 caption yang lebarnya persis sama. Pada 492 caption dari sepuluh video lain, median selisih lebar adalah satu piksel. Hasil ini mendukung pilihan font untuk rekonstruksi. Identitas font asli tetap tidak diketahui.

Uji ini hanya mencakup caption berkotak. Lihat [metode pengukuran huruf](README.md#uji-bentuk-huruf) untuk batas piksel dan toleransi posisi.

## Gerak, warna dan urutan baca

| Teknik | Frame sumber | Pengamatan dan keputusan |
| --- | --- | --- |
| Garis pembanding | Amazon F65 sampai F114 | Pada kanvas asli, pusat garis melewati x = 541,5 pada F76 dan mencapai x = 1000 pada F114. Dari F83 sampai F104 garis hanya bergeser 9 piksel dalam 0,73 detik. |
| Sapuan balik | Amazon F144 sampai F151 | Garis bergerak dari kanan ke kiri dalam delapan frame. Pusatnya melewati x = 511,5 pada F146 dan mencapai x = 71 pada F149. Pada F151 hanya kolom paling kiri yang tersisa. |
| Label yang melambat | Operasi F163 sampai F169 | Lebar label merah pada gambar 144 × 256 mencapai 46, 66, 77, 82, 86, 88, 90 piksel. Sekitar 0,20 detik memisahkan sampel pertama dan terakhir. Nama tetap terlihat saat panah menyusul. |
| Label pada 60 fps | Puasa F1176, F1179, F1182, F1185, F1188 | Lebar berturut-turut 20, 44, 60, 68, 76 piksel pada gambar 144 × 256. Rentang waktu juga 0,20 detik. Caption istilah baru mulai F1199. |
| Waktu cerita | Operasi F587 sampai F617 dan Pulau F280 sampai F308 | Operasi memakai gangguan garis di atas organ yang tetap di tempat. Pulau juga memakai ikon mundur. Pilih ikon bila arah waktu perlu dijelaskan. |
| Menahan angka | Amazon F374 sampai F404 dan Pulau F985 sampai F1002 | Nilai akhir bertahan 1,03 dan 0,60 detik. Ular menutupi sebagian angka Pulau, sehingga 0,60 detik tidak dipakai sebagai batas waktu baca. Panduan memakai 1 detik. |
| Jam dan ucapan | Puasa F311 sampai F314 | Caption menyebut durasi sebelum angka jam berganti. Tiga frame sumber memberi selisih 0,05 detik. |
| Mengubah cuaca | Dinosaurus F1115 sampai F1124 lalu F1141 sampai F1160 | Median luma Y50 turun dari 136,4 ke 89,5. Saturasi turun dari 31,7% ke 12,6%. Posisi leher hewan menunjukkan lokasinya tetap. |
| Sorotan selektif | Pulau F1099 sampai F1110 lalu F1130 sampai F1184 | Median Y50 turun dari 84,8 ke 27,4 saat daun terbuka. Tubuh kuning tetap terlihat. Pertahankan warna objek ketika menurunkan terang latar. |

Untuk kolase, catat frame pertama saat nilai dan satuannya lengkap serta frame pertama saat salah satunya tertutup atau berubah. Hitung selisih waktunya. Pisahkan durasi kenaikan angka dari waktu baca hasil. Sebagai pembanding, [penghitung pada iklan](../editing-decisions/README.md#18--vetted--fixe-studio-on-mixed-media) memperlihatkan kenaikan cepat, tetapi nilai akhirnya hanya muncul satu frame.

[Ukuran 19 label](data/label.csv) memperlihatkan dua penempatan. Di Operasi F183, nama di atas foto berukuran 682 × 110 pada x = 190, y = 356. Di Puasa F1230, istilah di bawah objek berukuran 571 × 117 pada x = 255, y = 973. Tiga blok berita COVID selalu mulai di y = 260, tetapi lebarnya berubah mengikuti baris kedua. Warna hasil dekode bergantung pada konversi warna. Panduan memakai `#FC0000`.

### Waktu label dan bunyi

Catat waktu berikut dalam detik:

1. Awal gerak, kontak, aksen bunyi, dan frame pertama yang menunjukkan hasilnya.
2. Frame saat teks atau potongan berikutnya menutupi hasil itu.
3. Untuk ucapan yang melintasi potongan: frame terakhir wajah, awal sisipan bukti, frame saat wajah kembali, dan batas frasa.
4. Untuk perbandingan bunyi: saat perbedaan mulai terdengar dan saat narator menjelaskannya.

Dengarkan tanpa gambar sebelum membaca label. Jika mengukur hening, tulis ambang, panjang jendela, dan kanal yang diperiksa. Jika mulut tertutup objek, catat bagian yang tidak dapat dinilai. Aksen yang menandai kontak dapat lebih pelan daripada puncak lain dalam rekaman yang sama.

[Uji sintetis](../editing-decisions/README.md#pemeriksaan-di-fframes) memuat contoh perhitungan awal trek, `offset`, dan `rate`.

## Bunyi pada sebelas sumber

Tabel [pengulangan bunyi](data/ulang.csv) membandingkan 30 pasangan. Setiap waktu di bawah adalah awal cuplikan pembanding. Puncak energi dan frame acuan ada di [129 catatan dengar](data/bunyi.csv). Ada 34 contoh kelas A dan 95 kelas B. Satu rentang dengar dapat memuat ucapan dan beberapa bunyi sekaligus.

| Cuplikan awal dalam detik | Pembanding dalam detik | Durasi uji | Kemiripan kosinus | Fungsi |
| --- | --- | ---: | ---: | --- |
| Operasi 9,600 | Operasi 34,467, Amazon 19,733 dan Laut 15,267 | 0,45 | 0,994 sampai 0,998 | Sapuan pendek saat arah pandang berubah. |
| Operasi 35,960 | Pulau 8,393 dan Amazon 10,993 | 0,56 | 0,999 | Gerak luas yang membuka ruang atau peta. |
| Pulau 31,270 | Laut 20,603 dan Amazon 29,303 | 0,13 | 0,903 sampai 0,928 | Klik untuk masuknya angka atau detail. |
| COVID 25,500 | COVID 42,267 dan 54,967 | 1,50 | 0,911 sampai 0,914 | Aksen berulang pada pose di lorong. |
| Laut 33,300 | Laut 35,300 | 0,55 | 0,887 | Dua pulsa mengiringi gelombang dan pergantian sudut. |

Di Operasi, puncak sapuan pertama ada pada detik 9,829 atau 129 milidetik setelah F291. Puncak berikutnya pada detik 34,696 mendahului F1042 sekitar 38 milidetik. Kedua frame menandai perubahan gambar terbesar di sekitar aksi. Bentuk gelombangnya serupa, tetapi waktunya perlu mengikuti gerak.

Di Puasa, iringan terdengar melintasi pergantian tempat. Cuplikan selisih stereo detik 21 mirip dengan detik 6,564 dan 35,436 pada jendela satu detik. Di Operasi, perbedaan kiri dan kanan terutama menonjol pada sapuan. Selisih stereo yang kecil juga bisa berarti iringan berada di tengah. Dengarkan campuran asli untuk memastikan apakah musik terdengar.

[Data campuran per sumber](data/sumber.csv) menunjukkan rentang −19,32 sampai −17,32 LUFS. Puncak Operasi +0,05 dBTP dan Pulau +0,10 dBTP menunjukkan perlunya mengukur ulang puncak setelah enkode AAC. Panduan meminta puncak di bawah −1 dBTP.

## Empat video dengan caption bergaris tepi

Kasir, Talenan, Permen, dan Nasgor memakai 1080 × 1920 piksel pada 30 fps. Pemutar lokal `research/geoverum/bedah-geoverum.html` hanya memuat keempat video ini.

### Narasi dan caption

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

Durasi awal caption di panduan mengikuti median kedua kelompok video. Dari caption berkotak, baris satu kata berisi 58 contoh, dua kata 193, tiga kata 188, empat kata 88, dan lima kata 14.

| Kata | Caption bergaris tepi (detik) | Caption berkotak (detik) | Nilai awal (detik) |
|---:|---:|---:|---:|
| 1 | 0,50 | 0,55 | 0,5 |
| 2 | 0,80 | 0,78 | 0,8 |
| 3 | 1,03 | 1,09 | 1,1 |
| 4 | 1,23 | 1,43 | 1,4 |
| 5 | Tidak ada | 1,58 | 1,6 |

Caption terlebar mencapai 855 px pada gaya bergaris tepi dan 847 px pada gaya berkotak. Batas 860 px di panduan berasal dari kedua angka ini.

Dari 170 caption, 25 berisi satu kata, 69 berisi dua kata, 59 berisi tiga kata, dan 17 berisi empat kata. Median durasi gabungan adalah 25 frame atau 0,83 detik. Kata "tapi" di Talenan F814 sampai F819 hanya bertahan 6 frame. Frasa "dan warna kurang merata" di Permen F1060 sampai F1106 bertahan 47 frame.

### Huruf dan label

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

### Gerak dan perpindahan adegan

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

### Warna dan cahaya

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

### Musik

Tempo dalam panduan merupakan tafsiran pola berulang. Frekuensi yang menonjol dapat berasal dari harmonik atau efek suara. Campuran akhir tidak cukup untuk memastikan judul lagu, instrumen, birama, atau ketukan pertama.

| Video | Pola yang terdengar atau terukur |
| --- | --- |
| Kasir | Energi pada selisih kanal stereo berulang sekitar 2,82 detik. Sebagian nada berjarak 0,53 detik. Puncak muncul di sekitar 330, 390, dan 440 Hz. Pola ini dapat dihitung pada 85 atau 170 ketukan per menit. |
| Talenan dan Nasgor | Pola berulang sekitar 4,49 dan 8,97 detik. Nada sekitar 450, 340, 220, dan 330 Hz muncul pada detik 1,56, 6,05, 6,86, dan 10,58. Pada paruh kedua, energi dekat 3,35 kHz berdenyut setiap 0,56 detik. |
| Permen | Motif berulang setiap 4, 8, dan 16 detik. Nada sekitar 440 Hz bergantian dengan nada lebih rendah. Bas pada 70 sampai 110 Hz makin jelas sekitar detik ke-16. |

Pada detik ke-10 sampai ke-11, kemiripan kosinus antara sinyal selisih stereo Talenan dan Nasgor mencapai 0,929. Hasil ini mendukung dugaan bahwa keduanya memakai iringan serupa.

### Efek suara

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

Dari 149 anotasi efek, 76 masuk kelas A, 68 kelas B, dan 5 kelas C.

Di Nasgor, desis mulai sekitar F533 saat embusan rendah masih berlangsung. Embusan mereda setelah F560. Garis bas dan desis dapat mewakili bagian dari satu sampel. Interjeksi koki pada F367 sampai F386 mengisi jeda sebelum frasa "ala restoran".

#### Bunyi yang berulang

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

### Kenyaringan rekaman

LUFS mengukur kenyaringan keseluruhan. dBTP mengukur puncak sinyal termasuk perkiraan di antara sampel. LRA menunjukkan rentang kenyaringan dalam LU.

| Video | Kenyaringan dalam LUFS | Puncak dalam dBTP | LRA dalam LU |
| --- | ---: | ---: | ---: |
| Kasir | −16,58 | −1,99 | 2,0 |
| Talenan | −16,51 | +0,20 | 1,5 |
| Permen | −16,50 | −4,13 | 1,8 |
| Nasgor | −16,26 | +0,17 | 1,7 |

Puncak Talenan dan Nasgor melampaui 0 dBTP. Panduan produksi menyisakan ruang agar hasil enkode tidak mencapai batas itu.

Empat rekaman di atas hanya menyediakan campuran akhir. Volume tiap jalur, kompresi, pemerataan frekuensi, gema, posisi stereo, dan penurunan musik saat narator berbicara tidak diketahui.
