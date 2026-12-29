# Kepala dan akting Hypoverum

[Panduan wajah](../../.agents/skills/hypoverum/references/panduan.md#gambar-wajah) · [Cara memakai pustaka](../../scripts/aset-bersama/hypoverum/README.md#akting-wajah) · [Analisis sumber](bedah-akting.md) · [Data garis](ukur-akting/hasil-tinta.csv) · [Data tawa](ukur-akting/hasil-tawa.csv)

*Kiriman Bersayap* menguji dua tokoh di sebuah kantor pos. Satu kepala berambut belah samping, satu lagi berambut ikal dan berkumis. Keenam puncak tawa muncul pada frame lokal yang sama dengan acuan. Perbedaan masih terlihat pada rambut, proporsi rahang, pakaian, dan cahaya. Pengukuran mencakup siluet, ketebalan garis dan waktu gerak. Hasilnya tidak menentukan persentase kemiripan seluruh gambar.

## Siluet sebelum ekspresi

Di video acuan, rambut, arah kamera, dan bidang bayang mengubah siluet yang tampak. Bentuk tengkorak di balik rambut tidak dapat diukur langsung. Pipi yang sedikit asimetris dan dagu pendek merupakan pilihan bentuk untuk Hypoverum.

- Pertahankan separuh atas agar rambut dan topi tetap duduk pada patokannya. Bentuk separuh bawah di [koordinat lokal](../../scripts/aset-bersama/hypoverum/alat/kepala.py) sebelum merotasi kepala. Lebarkan pipi secara bertahap, beri isi yang sedikit berbeda pada masing-masing sisi, lalu sempitkan lagi di bawah rahang.
- Untuk radius dasar R, titik bawah di sumbu lokal berpindah dari (0, 0, −1) ke (−0,038, 0,057, −0,969) R. Dari depan, ujung dagu bergeser 1,9% lebar dasar, naik 1,55%, dan sedikit maju. Ini parameter ilustrasi. Sisi yang terlihat bisa bertukar saat tokoh dicerminkan.
- Pindahkan kepala, rambut, dan topi sedikit ke arah kamera di sepanjang garis pandang sambil mengecilkan radius dengan rasio yang sama. Ini memisahkan tinta dagu dari kerah dan menjaga proyeksi pusat. Majukan telapak pada pose `pipi`. Uji kembali interaksi dengan benda bila membuat pose baru.
- Pada empat gambar tubuh, periksa garis gelap di antara 0,79 dan 1,12 R di bawah pusat kepala. Ambil 41 kolom merata sepanjang −0,34 sampai +0,34 R dan cari piksel abu-abu di bawah 48. Semua 164 kolom memuat tinta. Median lebar pita gelap pertama sekitar 4,84% diameter dasar pada kurir, 4,88% pada kepala kantor, 2,52% saat mengangkat tangan, dan 4,53% saat panik. Ini uji lokal untuk garis yang putus di dekat kerah. Diameter dasar dan lebar siluet berambut adalah dua ukuran berbeda.

## Ketebalan tinta setelah kompresi

Pengukuran membandingkan senyum pada F39136 video acuan dengan F0 film *Kiriman Bersayap*. Pada kedua gambar, ambil irisan vertikal dari piksel abu-abu di bawah 122. Hitung kedua ujung pita. Lebar kepala pada video acuan sekitar 486 px. Di film uji, lebar siluet sekitar 1.077 px. Kalikan ketebalan film dengan 486/1.077 untuk menyamakan skala. Nilai desimal menunjukkan hasil konversi, dengan ketelitian asal sebatas piksel.

| Bagian | Acuan, px | Film, px | Film pada skala acuan, px |
|---|---:|---:|---:|
| Kerut dahi atas | 3 | 7 | 3,2 |
| Kerut dahi bawah | 4 | 9 | 4,1 |
| Garis senyum | 8 | 17 | 7,7 |
| Isi mata kanan | 23 | 52 | 23,5 |
| Lipatan bawah mata kanan | 6 | 13 | 5,9 |

Garis senyum dan lipatan bawah mata paling tebal di tengah dan meruncing di kedua ujung. Dalam pose murka, tiga sapuan alis tetap terpisah. Kedipan mempertahankan alis pada posisinya. Kedua pupil menerima arah yang sama meskipun bentuk dan rotasi kedua kelopak berbeda.

## Waktu yang terlihat di layar

### Peralihan alis

Pada F134, alis kepala kantor terlepas dari mata. Ujung atas tinta di x803 bergerak melalui y545, 555, 565, 572, 578 dan 583 sampai F139. Pengukuran ini termasuk gerak badan. Kendali alis sendiri memakai sisa angkatan 25, 19, 13, 8, 4, 0 dari [urutan mimbar](ukur-akting/podium.csv).

### Tawa

Bentuk kendali ditentukan dari F66662 sampai F66701. Pada 120 frame lanjutan berlabel uji, galat mutlak rata-rata model dua gambar adalah 20,125 px. Delapan titik waktu menurunkannya menjadi 3,439 px pada skala acuan. Ini simulasi satu besaran pada satu bidikan.

Untuk memeriksa hasil nyata, ambil dua siklus lain dari sumber, F66702 sampai F66781, dan bandingkan dengan F170 sampai F249 di film. Samakan frame awal, tanpa menggeser puncak atau meregangkan waktu. Ukur tinggi dari bawah kumis ke bibir bawah di MP4. Bagi setiap deret dengan maksimum masing-masing, 86 dan 270 px. Rata-rata selisih mutlak sepanjang 80 frame sebesar **2,45 poin persentase**. Normalisasi ini menghilangkan perbedaan ukuran bukaan maksimum.

| Puncak | Frame lokal | Frame acuan | Frame film |
|---|---|---|---|
| Putaran pertama | 5, 15, 25 | 66707, 66717, 66727 | 175, 185, 195 |
| Putaran kedua | 45, 55, 65 | 66747, 66757, 66767 | 215, 225, 235 |

### Lidah

Ambil pergeseran horizontal ujung lidah relatif terhadap pusat bibir dari [25 frame awal](ukur-akting/lidah.csv). Pada 127 frame tersisa, pengulangan pola memberi galat mutlak rata-rata 0,607 px di skala sumber. Ini menguji periodisitas acuan. Film menerapkan pola itu pada bidang lidah yang ukurannya disesuaikan dengan kumis dan rahang.

## Kamera, cerita, dan pemakaian ulang

1. Kurir mengangkat surat. Tutup amplop berputar terhadap lipatan dan kupu-kupu muncul dari balik sisi depan. Jari dan lengan mengikuti titik putar surat.
2. Potong ke sudut balik dengan lampu gantung sebagai patokan. Pertahankan surat kabur di depan. Rak dan jendela berpindah berbeda saat bidikan mendekat. Saat kupu-kupu hinggap, hentikan tawa dan arahkan pupil ke dahi.
3. Perlebar gambar dan turunkan sudut kamera agar kedua tangan serta telunjuk terbaca saat teguran. Kembali ke kurir dengan telapak di pipi. Tahan sesaat sebelum keringat turun.

Empat PNG tubuh berukuran total 9.756.342 byte cukup untuk seluruh film. [Lembar sembilan raut](../../scripts/aset-bersama/hypoverum/README.md#coba-dua-tokoh) memakai dua di antaranya. Simpan satu gambar untuk setiap perubahan pose atau sudut yang memperlihatkan sisi baru. Perubahan waktu dan arah tatap cukup dilakukan di Rust. Jalur tetap menyediakan 18 ekspresi siap pakai. Raut tetap dan raut bergerak punya fungsi yang tumpang tindih sehingga jumlahnya tidak dijumlahkan sebagai emosi unik.

## Batas pemeriksaan

Film berdurasi delapan detik. Semua 480 frame H.264 2560 × 1440, BT.709, 60 fps dapat didekode. Pemeriksa perubahan mendadak memberi 20 peringatan. Sampel sebelum dan sesudah perubahan menunjukkan pergantian raut di F134, pemotongan di F294 dan F368, serta gerak tangan dan sayap pada akhir bidikan. Tiga perubahan antargambar terbesar setelah pengecilan ke 320 × 180 berada tepat di F105, F294 dan F368, ketiga potongan yang direncanakan.

Film uji tanpa suara. Gerak bicara singkat memakai satu aksen ilustratif. Sinkronisasi dengan rekaman Indonesia, adegan panjang, banyak tokoh, dan tata ulang 9:16 memerlukan uji tersendiri. Rasio video acuan 2:1 dan film uji 16:9. Periksa kembali semua irisan jika kamera, cahaya atau posisi tokoh berubah.
