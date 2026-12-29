# Gerak dan tatapan dalam empat video

Saat tokoh mengayun durian, buah berpindah setiap dua frame, lalu bertahan empat frame di ujung ayunan. Kedua kaki tetap menapak. Di video luar angkasa, mata menyipit sementara tetes air di depannya masih terlihat.

[Catatan 20 cuplikan](data/animasi.csv) mencakup perubahan pose, tatapan, kontak, dan urutan lapisan. Bagian yang menampilkan narator di kamera dan suara tidak masuk dalam pengukuran gerak. Cuplikan dipilih untuk melihat cara kerja tiap gerakan. Jumlahnya tidak menunjukkan seberapa sering teknik itu muncul.

Semua nomor frame di sini mengacu pada berkas sumber. [Contoh Durian di Hotel](../../.agents/skills/flofarana/references/contoh.md#urutan-gambar-pada-30-fps) mencatat waktu setelah penyunting menyelaraskan animasi dengan potongan audio pembuka.

## Sumber

Keempat berkas berukuran 1080 × 1920 piksel pada 30 fps. [Daftar sumber](data/animasi-sumber.csv) mencatat identitas, ukuran berkas, dan SHA-256. F0 adalah frame pertama. Rentang di sini mencakup kedua ujung. Di CSV, `akhir_eksklusif` adalah frame sesudah cuplikan.

| Judul | Kode | Frame dalam berkas | Cuplikan yang diperiksa |
| --- | --- | ---: | ---: |
| Jangan pernah bawa durian ke hotel! | `durian` | 1.149 | 7 |
| Jangan pernah nangis di luar angkasa! | `angkasa` | 1.095 | 3 |
| Goa paling misterius di dunia | `gua` | 1.118 | 5 |
| Kenapa Michael Jackson jadi putih... | `sarung` | 1.397 | 5 |

## Ayunan dan pergantian pose

Di video durian, buah terangkat di kiri atas layar pada F90 sampai F100. Satu ayunan lengkap berikutnya berlangsung 12 frame atau 0,4 detik.

| Frame | Posisi buah di layar | Lama pose |
| --- | --- | ---: |
| F101 sampai F102 | Kiri bawah | 2 frame |
| F103 sampai F104 | Tengah | 2 frame |
| F105 sampai F106 | Kanan atas | 2 frame |
| F107 sampai F108 | Tengah | 2 frame |
| F109 sampai F112 | Kiri atas | 4 frame |

Pola yang sama mulai lagi pada F113 dan F125. Mulai F137, hanya empat pose singkat yang terlihat sebelum kamera berpindah. Jeda di ujung ayunan memisahkan satu putaran dari putaran berikutnya.

Reaksi terhadap bau berlangsung jauh lebih cepat. Tokoh masih tersenyum pada F390 dan sudah memencet hidung pada F391. Dua lingkaran di sampingnya tetap tampak. Saat tokoh jatuh ke kanan pada F430 sampai F446, gambar bahan masih mengelilingi buah.

## Mata goyang dan kedipan

Pada F337 di video durian, lebar pupil sekitar 44 px dan lebar bidang putih mata 81 px. Pada F521 di video luar angkasa, ukurannya 119 px dan 216 px. Dalam dua contoh ini, lebar pupil sekitar 55 persen dari lebar mata yang terbuka.

| Cuplikan | Bagian yang diukur, dilihat dari layar | Tinggi pada tujuh frame berurutan (px) |
| --- | --- | --- |
| Durian F337 sampai F343 | Bidang putih mata kiri | 79, 55, 30, 6, 30, 55, 80 |
| Durian F346 sampai F352 | Bidang putih mata kiri | 80, 55, 30, 5, 30, 55, 80 |
| Luar angkasa F521 sampai F527 | Pupil mata kanan | 119, 84, 51, 25, 51, 84, 119 |

Pada kedua kedipan di video durian, lebar bidang putih tetap sekitar 80 px. Mata paling sempit pada F340 dan F349, dengan selang sembilan frame. Di video luar angkasa, mata miring dan sebagian warnanya berubah. Tinggi pupil pada sumbu layar hanya menunjukkan kapan mata menyempit. Nilai 25 px tidak menyatakan seberapa rapat kelopak menutup.

Pada F234 sampai F250 di video luar angkasa, telapak melintas di depan mata kiri dan tetes menghilang sesudahnya. Pada F521 sampai F527 tetes tetap terlihat saat mata menyempit. Pada F646 sampai F675 arah kedua pupil mengikuti gumpalan air yang melewati pangkal hidung. Tatapan tokoh menunjukkan ke mana gumpalan itu bergerak.

## Urutan aksi

| Cuplikan | Urutan gerak | Petunjuk yang tetap terlihat |
| --- | --- | --- |
| Gua F403 sampai F420 | Siluet hewan berubah, bidang nama melebar, kemudian panah putih muncul pada F414. | Tanah tetap menjadi patokan. Ujung panah menghubungkan nama dengan hewan. |
| Gua F500 sampai F533 | Kamera mundur hingga kedua hewan terlihat. Pemangsa menyambar pada F510, berhenti, lalu mangsa terangkat mulai F521. | Jarak kedua hewan terlihat sebelum sergapan. Gerak mangsa memperlihatkan akibatnya. |
| Sarung tangan F182 sampai F203 | Beberapa telunjuk masuk dari tepi. Posisi kepala berganti pada F191. | Arah jari menghubungkan orang yang menunjuk dengan tokoh di tengah. |
| Sarung tangan F515 sampai F534 | Tangan sudah terentang. Sarung tangan masuk dari kiri atas pada F518 dan menutupi jari secara bertahap. | Tangan yang memasang sarung tetap berada di depan pergelangan setelah jari tertutup. |

## Cara ukur dan batas tafsiran

1. FFprobe membaca waktu tayang 4.759 frame. Untuk setiap frame, selisih antara waktu tayang dan hasil pembagian nomor frame dengan 30 kurang dari satu mikrodetik. Lembar kontak setiap 15 frame membantu memilih adegan. Pemeriksaan dilanjutkan pada frame berurutan di sekitar perubahan.
2. Untuk ayunan F101 sampai F144, FFmpeg memotong gambar dengan `crop=800:472:140:760,format=gray`. Setiap frame dibandingkan dengan pendahulunya, mulai dari F100. Rata-rata selisih absolut pada skala 0 sampai 255 mencapai 16,2 sampai 22,9 saat pose berubah. Di sela perubahan, nilainya 0,2 sampai 4,0. Ambang 10 memisahkan 19 perubahan yang diperiksa secara visual. Pada area kaki `crop=900:320:100:1450`, nilai tertinggi hanya 1,75.
3. Untuk mata, bidang potongnya `crop=334:171:375:384,format=gray` pada durian dan `crop=558:326:252:510,format=gray` pada luar angkasa. Piksel di atas 209 menandai bagian putih dan di bawah 40 menandai bagian gelap. Lebar dan tinggi diambil dari kotak pembatas komponen yang terhubung pada delapan arah. Letak komponen diperiksa pada gambar agar alis, kilau, dan tetes tidak tertukar dengan pupil.
4. Angka piksel bergantung pada pemampatan, sudut, dan ambang terang. Batas adegan yang berubah perlahan merupakan tafsiran visual. [Skrip pemeriksaan](README.md#pemeriksaan-ulang) memeriksa tabel dan waktu tayang. Penentuan pose tetap memerlukan pemeriksaan gambar.

## Penerapan pada Flofarana

Dalam [Durian di Hotel](../../.agents/skills/flofarana/references/contoh.md), satu ayunan terdiri atas lima pose. Saat mata menutup, garis kelopak menggantikan bidang putih yang tipis. Pantulan pupil, gaya tinta, dan perpaduan tokoh dengan foto merupakan pilihan ilustrator dan penyunting. [Uji sambungan](sambungan.md) membahas genggaman di Blender. [Panduan produksi](../../.agents/skills/flofarana/references/panduan.md#mata-goyang) menjelaskan cara mengatur tatapan dan kedipan.
