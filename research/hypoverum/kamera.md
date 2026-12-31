# Gerak kamera pada lima video tegak

[Data per frame](kamera.csv) · [Panduan gerak kamera](../../.agents/skills/hypoverum/references/panduan.md#gerakkan-kamera) · [Contoh kamera di Rust](../../scripts/aset-bersama/hypoverum/README.md#bidik-satu-patokan)

Ada dua cara membuat sasaran mudah diikuti. Kamera dapat mempertahankan letak sasaran sambil mengubah ukuran dan latarnya. Kamera juga dapat berhenti agar penonton melihat gerak benda terhadap tempat yang tetap.

Pada video merpati, posisi akhir mata hanya 8 px lebih rendah dari posisi awal saat lis dinding naik 108 px. Pada video Cyclops, tepi pagar bertahan di baris yang sama saat benda di depannya membesar. Untuk membedakan kedua keadaan itu, ukur sasaran dan satu benda tetap di belakangnya.

Semua ukuran di bawah memakai gambar analisis 360 × 640. Kalikan jarak piksel dengan tiga untuk kanvas tegak Hypoverum. Waktu mengikuti video sumber. Rentang pengukuran menunjukkan bagian yang dapat dilacak dalam satu bidikan.

## Mendekat tanpa kehilangan sasaran

### How Desert Beetles Drink Fog

Pada detik 7,37 sampai 8,88, lebar satu tetes bertambah dari 21 menjadi 61 px. Titik tengahnya berada di x = 170 sampai 187 dan y = 316,5 sampai 323,5. Tetes lain lewat di depannya. Lengkung punggung berubah posisi di belakangnya. Walaupun bidang di sekitar tetes berubah, penonton masih bisa mencari tetes yang sama di dekat pusat.

Perubahan ukuran paling banyak terjadi pada awal rentang. Pada detik 7,87 lebarnya sudah 43 px. Dalam setengah detik pertama, tetes mengalami 55% dari seluruh pertambahan lebar. Pertumbuhan tetes sendiri dan perubahan sudut ikut memengaruhi angka ini. Rasio 2,90 kali menggambarkan lebar di gambar. Angka itu tidak menentukan panjang fokus lensa.

Pada detik 18,62 sampai 19,35, bidang pandang melebar hingga bukit pasir memenuhi bagian bawah gambar. Tepi punggung turun 70 px. Dalam lima selang frame pertama, tepi itu sudah turun 37 px. Pada akhir gerak, perpindahan per frame mendekati nol. Bila tempat baru terlihat di akhir gerak mundur, perlambatan ini memberi waktu untuk melihat posisi subjek di dalamnya.

### Could Cyclops Roast A Marshmallow

Pada detik 4,00 sampai 4,50, tepi pagar di kanan naik dari y = 356 ke 331. Sampai detik 5,34, tingginya tetap 331 px pada cuplikan itu. Benda di depan terus membesar. Satu tepi horizontal membuktikan kestabilan vertikal di lokasi itu saja. Ukuran benda yang mendekat tidak cukup untuk menyimpulkan bahwa kamera ikut maju.

Bidikan mata memperlihatkan tiga laju yang berbeda.

| Waktu dalam detik | Lebar iris | Perubahan yang tampak |
|---|---:|---|
| 14,01 sampai 15,22 | 74 menjadi 179 px | Bidang di sekitar mata menyempit. |
| 15,62 sampai 16,62 | 185 menjadi 189 px | Batas iris hampir tetap selama satu detik. |
| 16,62 sampai 16,82 | 189 menjadi 259 px | Gambar membesar lagi di sekitar pupil. |

Pada tahap kedua, lebar iris masih bertambah sekitar 2%. Tahap ketiga menambah 70 px dalam 0,20 detik. Jika seluruh pembesaran memakai satu laju, batas iris terus bergeser selama penonton mengamati bagian dalam mata. Untuk gambar bertinta, uji dua gerak maju yang mengapit satu jeda. Hentikan gerak pertama saat detail sudah cukup besar.

## Melewati benda depan dan bergeser ke sasaran lain

### She Had To Wear Clothes She Hated

Pada detik 3,34 sampai 4,67, pusat lampu naik 66,5 px dan lebar lampu bertambah dari 175 menjadi 217 px. Pada saat yang sama, tepi rak di belakang naik 15 px. Pada detik 5,34, lampu sudah keluar dari gambar dan kedua orang di depan berada di tepi. Wajah di antara mereka tetap terlihat. Perbedaan perpindahan ini sesuai dengan kamera yang maju di antara lapisan ruang. Jika semua lapisan diperbesar dengan faktor yang sama, perbandingan ukuran lampu dan rak tidak berubah.

Gerak melambat menjelang akhir. Pada detik 4,67 sampai 5,34, tepi rak naik 37 px. Selama 0,67 detik berikutnya, tepi itu naik 12 px. Selama 0,67 detik sesudahnya, selisih kedua ujung hanya 1 px. Saat menguji gerak serupa, lihat dulu apakah benda depan sudah menyingkir sebelum kamera berhenti.

Pada detik 20,25 sampai 21,15, garis gelap pegangan tangga bergeser 59 px ke kanan. Di saat yang sama, wajah di depan mengisi bagian kiri gambar. Pergantian ketajaman ikut mengarahkan perhatian. Posisi pegangan yang berubah menunjukkan bahwa susunan ruang juga berubah. Jika kedua wajah sudah berada di tempat yang tepat, perubahan ketajaman saja cukup untuk diuji lebih dahulu.

## Mundur untuk memperlihatkan hubungan

### The Factory Worker Linked To 40 Crimes

Pada detik 12,88 sampai 14,15, lebar foto di papan menyusut dari 266 menjadi 49 px. Pusat irisan foto bergeser 7,5 px ke kiri, sekitar 2,1% lebar layar. Posisi foto yang hampir tetap menghubungkan gambar dekat dengan kumpulan catatan yang kemudian terlihat.

| Frame sumber | Detik | Lebar foto | Pengurangan sejak baris sebelumnya |
|---|---:|---:|---:|
| 386 | 12,88 | 266 px | |
| 396 | 13,21 | 220 px | 46 px |
| 406 | 13,55 | 154 px | 66 px |
| 416 | 13,88 | 67 px | 87 px |
| 424 | 14,15 | 49 px | 18 px dalam delapan selang frame |

Gerak tercepat pada tabel terjadi sebelum tujuan. Transkripsi menempatkan awal penyebutan jumlah pada sekitar detik 14,28. Papan sudah terlihat pada detik 14,15. Untuk Hypoverum, bedakan saat susunan papan terlihat dari saat angka jawaban boleh terbaca. Jika kamera membuka angka bersama papan, geser waktu tiba ke kata penentu.

Pada detik 50,55 sampai 52,55, tepi atas mesin turun dari y = 152 ke 261. Tampak lebih banyak ruang di sekitar mesin dan kotak masuk di bagian bawah. Di sini sasaran boleh bergeser untuk memberi tempat pada lapisan depan. Mengunci setiap benda di tengah akan membatasi ruang bagi kotak.

## Mengikuti benda atau mempertahankan pembanding

### Why Pigeons Bob Their Heads

Pada detik 7,67 sampai 8,71, pusat pupil berpindah dari x = 176 ke 183 dan y = 338,5 ke 346,5. Lis dinding di kanan naik dari y = 467 ke 359. Posisi pupil yang hampir tetap terhadap layar tidak membuktikan bahwa kepala diam terhadap ruangan. Untuk mengukur hal itu, kamera perlu mempertahankan patokan ruang yang sama.

Pada detik 32,03 sampai 32,63, tepi tirai bergeser 1 px. Lalu tepi itu bergerak ke kanan dari x = 116 ke 239 sampai detik 34,33. Kemiringan batang tirai juga berubah. Perpindahan ini berguna untuk melihat ruangan. Selama pengukuran terhadap dinding, gerak semacam ini justru mengubah pembanding. Selesaikan pengenalan ruang sebelum memulai perbandingan.

## Perhatian dan kedalaman

[Rogers dan Graham](https://pubmed.ncbi.nlm.nih.gov/471676/) menunjukkan dalam eksperimen bahwa perbedaan gerak pada gambar dapat memberi petunjuk kedalaman. Pada bidikan meja, lampu dan rak memberi dua patokan yang terpisah. Di Hypoverum, tempatkan keduanya pada kedalaman berbeda. Periksa apakah bidang depan menyingkir cukup cepat tanpa menutup sasaran.

[Boucheix dan Lowe](https://lead.ube.fr/wp-content/uploads/2023/09/000191-an-eye-tracking-comparison-of-external-pointing-cues-and-internal-continuous-cues-in-learning-with-complex-animations.pdf) menguji petunjuk visual pada animasi mekanisme piano. Hasilnya bergantung pada kecocokan tempat dan waktu petunjuk dengan bagian mekanisme yang perlu dipahami. Eksperimen itu tidak menguji kamera Hypoverum. Hipotesis untuk kamera adalah bahwa penonton lebih mudah mengikuti perubahan kecil bila gerak mendekat selesai sebelum perubahan itu terjadi.

Untuk menguji hipotesis tersebut, bandingkan dua versi dengan ukuran akhir, waktu kejadian dan durasi yang sama. Pada versi pertama, hentikan kamera sebelum perubahan. Pada versi kedua, lanjutkan gerak melewati perubahan. Setelah sekali putar, minta penonton menunjukkan bagian yang berubah dan letaknya terhadap patokan. Catat jawaban yang benar dan bagian yang terlewat. Kelima berkas tidak memuat data tatapan atau retensi penonton.

## Kurva gerak di layar

Untuk tiap rentang, gunakan nilai awal dan akhir yang sama. Misalkan `u` adalah bagian waktu yang sudah lewat. Bandingkan garis lurus `u`, kurva `halus = u² × (3 − 2u)` dan kurva `cepat = 1 − (1 − u)³`. Hitung rata-rata selisih mutlak antara ukuran teramati dan hasil interpolasi pada frame yang tersedia. Galat di bawah memakai piksel. Bandingkan kolom dalam baris yang sama.

| Patokan dan frame | Lurus | `halus` | `cepat` |
|---|---:|---:|---:|
| Lebar tetes F221 sampai F266 | 4,47 | 4,60 | 5,18 |
| Tepi punggung F558 sampai F580 | 15,00 | 15,00 | 1,71 |
| Lebar iris F420 sampai F456 | 10,11 | 15,80 | 17,49 |
| Posisi pegangan F607 sampai F634 | 6,13 | 3,59 | 10,69 |
| Lebar foto F386 sampai F424 | 10,76 | 5,79 | 49,76 |
| Tepi mesin F1515 sampai F1575 | 6,75 | 5,16 | 21,87 |
| Posisi tirai F978 sampai F1029 | 17,76 | 17,04 | 13,11 |

Untuk gerak mundur, punggung kumbang dan foto memberi pilihan berbeda. Punggung sudah bergerak cepat saat pengukuran dimulai. Foto mula-mula mengecil perlahan, lalu lebih cepat sebelum melambat. Pada tirai, ketiga kurva meleset lebih dari 13 px. Pertahankan awal yang tenang dan ukur lagi waktu percepatan jika ketepatan gerak itu diperlukan. Galat kecil pada satu patokan tidak mengungkap kurva asli kamera.

Durasi awal di panduan mengikuti perpindahan pegangan selama 0,90 detik dan pengecilan foto selama 1,27 detik. Rentang 0,8 sampai 1,2 detik untuk mendekat dan 0,6 detik untuk menahan gambar merupakan pilihan penyutradaraan. Sebagai pembanding, lebar iris berubah sedikit selama 1,00 detik dan tepi rak hampir tetap selama 0,67 detik. Durasi tersebut belum diuji pada penonton.

## Cara mengulang pengukuran

Setiap berkas berukuran 2160 × 3840 dengan laju 30000/1001 fps. Tabel memakai huruf pada kolom `video` di [data pengukuran](kamera.csv).

| Kode | Video | ID | Jumlah frame | Awal SHA-256 |
|---|---|---|---:|---|
| b | How Desert Beetles Drink Fog | RijN_j7lrVY | 638 | fa636503ca3e9643 |
| c | Could Cyclops Roast A Marshmallow | 1lphUE4S8t0 | 1144 | 9edf9ae724972acb |
| f | The Factory Worker Linked To 40 Crimes | 6CkVmJChW00 | 1576 | b959c240b23f2178 |
| p | Why Pigeons Bob Their Heads | 1ARd_Ap53xc | 1147 | 69f4e2dd944830ed |
| s | She Had To Wear Clothes She Hated | cczHRLWuzkM | 800 | 2b0bb42e7dfa06c3 |

F0 adalah gambar pertama. Waktu dalam detik sama dengan nomor frame dikali 1001 dibagi 30000. Untuk memetakan ke Hypoverum, kalikan waktu absolut dengan 60 lalu bulatkan ke frame terdekat. Ukur jarak waktu dengan selisih dua nomor frame. Kedua ujung masuk dalam data. Satu frame dapat memiliki beberapa patokan.

Dekode seluruh berkas dengan FFmpeg memakai `-vf scale=360:640:flags=area -q:v 2 -start_number 0 %04d.jpg` di folder terpisah. Tinjau gambar setiap 20 frame dan gambar terakhir. Periksa gerak pada rentang terpilih dengan frame berurutan. Untuk waktu ucapan, gunakan `just transkrip VIDEO --lang en --pause-split 0.4 --hold-word -o kata.csv`. Waktu transkripsi merupakan perkiraan.

Gunakan OpenCV dengan kanal merah R, hijau G dan biru B dalam bilangan bulat bertanda. Titik nol ada di kiri atas. Nilai x bertambah ke kanan dan y ke bawah. Semua rentang piksel berikut menyertakan kedua ujung. Kolom posisi mengikuti pusat kotak atau pusat irisan yang diukur. Jika hanya satu sumbu yang diukur, sumbu lain menunjukkan letak irisan. Kolom lebar kosong untuk satu tepi.

Untuk tetes, pupil dan lampu, cari komponen dengan delapan arah sambungan dan luas minimal delapan piksel. Pilih kotak yang pusat geometrisnya paling dekat dengan titik acuan. Untuk menghitung jarak pemilihan, tambahkan setengah lebar dan tinggi ke sudut kiri atas. Untuk melaporkan pusat piksel, ambil rata-rata indeks kedua tepi.

| Patokan | Cara ukur |
|---|---|
| tetes | Pilih B dikurangi R di atas 55 dan G di atas 85 dekat x = 180, y = 320. Abaikan F231 dan F232 karena tetes di depan mengganggu batas warna. |
| punggung | Rata-ratakan abu-abu OpenCV pada x = 180 sampai 214. Cari baris pertama di bawah 120 pada y = 190 sampai 414. |
| iris | Rata-ratakan B pada y = 316 sampai 320. Ambil kolom setelah nilai terakhir di atas 150 sebelum x = 165. Hentikan sebelum nilai pertama di atas 165 mulai x = 194. Pantulan cahaya membatasi ketelitian. |
| pagar | Rata-ratakan G pada x = 314 sampai 340. Cari baris pertama di bawah 120 pada y = 290 sampai 390. |
| foto | Rata-ratakan G dikurangi R pada y = 298 sampai 302. Ambil kolom setelah nilai terakhir di atas 9 sebelum x = 163. Hentikan sebelum nilai pertama di atas 9 mulai x = 181. |
| mesin | Rata-ratakan G pada x = 306 sampai 315. Cari baris pertama di bawah 90 pada y = 100 sampai 299. |
| pupil | Pilih piksel dengan ketiga kanal di bawah 48 dekat x = 180, y = 343. Lewati F238 sampai F243 saat mata berkedip. |
| lis | Rata-ratakan R pada x = 283 sampai 292. Cari baris pertama di atas 170 pada y = 300 sampai 479. |
| tirai | Rata-ratakan R pada y = 176 sampai 180. Cari kolom pertama di atas 130 mulai x = 86. |
| lampu | Pilih R di atas 185 dekat x = 180, y = 100. Akhiri pada F142 sebelum lampu terpotong. |
| rak | Rata-ratakan G pada x = 155 sampai 179. Cari minimum pertama mulai y = 40 sampai satu baris sebelum `min(160, round(173 − 0,67 × (F − 100)))`. Batas ini memisahkan rak atas dari rak di bawahnya. |
| pegangan | Rata-ratakan G pada y = 123 sampai 127. Cari minimum pertama pada x = 125 sampai 259. |

Tabel memuat 627 pengukuran dari 558 frame berbeda. Ada 12 patokan dalam 10 rentang terpilih. Kompresi, batas warna, bagian yang tertutup dan gerak subjek dapat menggeser hasil. Gambar akhir saja tidak menentukan apakah pembuat video memindahkan kamera, mengubah panjang fokus, atau memangkas gambar. Perbandingan dengan [bidikan pasar pada acuan Hypoverum](ukur-akting/ruang.csv) juga menunjukkan perbedaan skala antarlapisan. Pada F19560 sampai F19800, ukuran bagian rambut dan kacamata bertambah sekitar 7,1% sementara pintu bertambah sekitar 2,1%.
