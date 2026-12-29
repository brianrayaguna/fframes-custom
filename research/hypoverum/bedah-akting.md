# Cara satu perubahan wajah menggerakkan adegan

**Bedah visual Hypoverum · The 3 WARS of Saddam Hussein [No AI] · 60 fps**

[Data dan cara ukur](ukur-akting/README.md) · [Akting dan kamera di Hypoverum](sistem-akting.md) · [Ukuran garis dan bentuk](gaya-tinta.md)

Di F39142 tokoh tersenyum. Di F39143 satu mata terlipat, rongga mulut terbuka dan guratan di pipi berubah arah. Dua garis di dahi tetap ada. Baru sesudahnya tangan ikut menegaskan sikap. Perpindahan satu frame ini terasa wajar karena gambar di sekitarnya sudah mempersiapkan gerakan. Pada F66688, tugas animator berbeda. Raut dasarnya sudah jelas dan bertahan lama. Selama tawa, mulut, kumis dan tubuh perlu bergerak dengan amplitudo berbeda.

Pada senyum, perubahan utama selesai dalam satu frame. Pada tawa, bentuk yang sama bertahan selama beberapa siklus rahang. Perbedaan itu menentukan kapan gambar tubuh perlu berganti dan kapan gerak wajah saja cukup.

## Batas pengamatan

Video acuan berdurasi 27 menit 36,13 detik. Ada 99.368 frame berukuran 1280 × 640 pada 60 fps dengan rasio 2:1. F0 menandai gambar pertama. Ukuran piksel di sini berasal dari salinan 60 fps. [Data sumber](referensi.csv) juga mencatat salinan 854 × 428 pada 30 fps. Nomor frame kedua berkas berbeda.

- Pemindaian numerik mencakup 99.367 pasang frame bertetangga. Untuk melihat sebaran gaya, tinjau gambar tiap enam detik, lalu buka rangkaian yang relevan pada resolusi asli. Lima rentang diperiksa dengan pengukuran berurutan pada 986 frame. Contoh lain di bawah merupakan pembacaan frame terpilih.
- Transkripsi otomatis bahasa Inggris mencakup seluruh narasi. Pemeriksaan audio terarah mencakup pembuka, pasar, bagian bantuan, peta, tawa di meja dan penutup. Waktu kata adalah perkiraan awal bunyi. Nama dan fakta sejarah tidak diperiksa di sini.
- Perangkat lunak asli, panjang fokus, posisi kamera 3D, jumlah gambar tangan dan jam kerja pembuat tidak tampak di hasil jadi. Tafsiran adegan dan teknik fframes merupakan pilihan penyutradaraan.

### Seberapa banyak yang bergerak

Setiap frame diperkecil dengan penyaringan area ke 320 × 160. Untuk setiap piksel abu-abu 8 bit, hitung selisih mutlak terhadap frame sebelumnya. Pada **68.345 pasang (68,78%)**, kurang dari 1% area berubah lebih dari 24 tingkat. Pada **6.721 pasang (6,76%)**, sedikitnya 10% area melewati ambang itu. Median selisih mutlak rata-rata per pasangan adalah 0,762 tingkat. Hitungan mencakup semua bagian video, termasuk sisipan dan penutup.

Gerak kecil pada mata bisa berada di bawah ambang ini. Perubahan fokus atau cahaya dapat melampauinya tanpa perpindahan benda. Angka ini membantu memilih lokasi untuk diperiksa. Ia tidak mengukur jumlah pose unik, persentase gambar diam atau laju gambar yang digambar ulang.

## 1. Tinta, bentuk dan tekanan

Baca wajah dari jauh dahulu. Rambut membentuk satu massa yang arah sisirannya terlihat dari dua atau tiga bidang cahaya. Tepi luar tebal menahan putih kepala. Sabit bayang berwarna di sisi bawah menempatkan dagu. Mata, mulut dan kumis membentuk pita sempit yang meninggalkan bidang putih luas untuk perubahan raut. Hidung biasanya cukup tersirat oleh arah alis dan pangkal kumis pada contoh ini.

### Tiga tingkat garis pada satu wajah

Pada F39136 lebar kepala tampak sekitar 486 piksel. Di sebelah kiri layar garis cenderung cokelat terkena cahaya dan di kanan hampir hitam. Berikut hasil irisan di [tabel tinta](ukur-akting/tinta.csv). L berarti lebar kepala tampak.

| Detail | Irisan | Hasil | Fungsi |
|---|---|---:|---|
| Tepi pipi kiri dan kanan | y360 | 22 dan 26 px, sekitar 4,5 dan 5,3% L | Menyatukan rambut, kepala dan bayangan sebagai siluet |
| Tengah senyum | x804 | 8 px, sekitar 1,6% L | Lengkung yang dibaca pertama setelah mata |
| Bawah mata kanan | x946 | 6 px, sekitar 1,2% L | Mengulang arah mata tanpa menutup ruang putih |
| Dua guratan dahi | x800 | 3 dan 4 px, sekitar 0,6 dan 0,8% L | Memberi tekanan halus dan mengikuti sudut kepala |
| Isi mata kanan | x946 | 23 px | Luas bidang hitam, sehingga tidak dipakai untuk menaksir tebal pena |

Irisan layar bisa memotong kontur secara miring. Tepi berbayang dan anti-alias ikut masuk. Gunakan urutan beratnya sebagai pegangan. Menaikkan semua ketebalan sekaligus akan menghilangkan sela putih pada bagian yang justru menjelaskan ekspresi.

**Ujung goresan penting.** Ikuti dua garis dahi di F39136. Pada x780 ketebalannya 3 dan 3 piksel, x794 menjadi 3 dan 4, x822 tinggal 1 dan 2, x829 keduanya sudah hilang. Salah satu garis mulai lebih awal. Di F39150 pasangan ini masih tampak di x737 setebal 3 dan 3 piksel setelah kepala bergeser. Pisahkan guratan yang ikut bentuk kepala dari guratan yang hanya muncul saat otot tertentu bekerja.

### Bagian mana yang berubah ketika emosi berganti

| Contoh | Yang terlihat | Cara menggambarnya |
|---|---|---|
| Bingung di aula, F954 | Mata putih bertepi tidak rata, alis pendek yang terangkat di sisi dalam, beberapa gurat di bawah kelopak. Tiga orang punya bentuk mulut berbeda. Tetes sian memberi satu titik warna. | Pilih satu sudut alis sebagai pusat tekanan. Variasikan respons tetangga melalui bibir, arah dahi dan jumlah tetes. |
| Tenang lalu memainkan nada suara, F1200 sampai F1274 | Di F1200 kelopak 4 px dan gurat sela alis 3 px. Di F1272 alis 3 px terpisah jauh dari mata 9 px dan kantung 3 px. Kumis tetap memegang identitas. | Sisakan bidang putih antara alis dan mata. Ganti bentuk mata serta alis sebagai satu ekspresi. Biarkan alis turun sendiri sesudahnya. |
| Murka, F26940 | Di x532 ada tiga bidang gelap 6, 3 dan 5 px yang dipisah putih. Tepi mata 8 dan 10 px. Pupil kecil memperuncing arah tatap. | Bagi tekanan pangkal alis menjadi beberapa sapuan yang berimpit di satu ujung. Sisakan cahaya di antaranya. |
| Senyum menjadi tawa, F39136 sampai F39150 | Mata kiri menjadi bentuk sudut, mata kanan tetap berupa oval hitam. Dua garis condong dari tepi mata ke sudut bibir. Di sisi luar, garis pendek mengembang ke pelipis. | Gambar kelopak, lipatan di bawahnya dan tekanan pipi sebagai kelompok. Tahan mata sisi satunya agar perubahan punya pembanding. |
| Tawa dan tatap tajam, F66688 dan F66892 | F66688 di x560, garis alis setipis 1 px, tepi atas mata 4 px dan bawah terbelah 2 + 2 px. Sesudah badan membungkuk, dua kerut pangkal alis di y310 hanya 2 dan 1 px. | Pertahankan arah baji pada ukuran kecil. Hilangkan garis ketiga bila setelah dikompresi justru menjadi bercak. |

Warna akhir ikut pencahayaan. Pada F66688 median bidang kecil 5 × 5 di sekitar (635,114) mendekati `#fdfdfd`, rongga di (651,177) `#c8b6ba` dan lidah di (632,231) `#d08677`. Warna dasar aset bisa berbeda. Yang perlu dijaga ialah pemisahan rona dingin rongga, bagian lidah yang hangat, dan garis pengikat di bawah kumis.

## 2. Akting per frame

### Alis, perubahan satu frame yang diikuti pemulihan

Di [mimbar](ukur-akting/podium.csv), lengan yang tadinya menunjuk masih tampak pada F1268. Pada F1269 lengan keluar dari siluet, dua alis menjadi busur terpisah dan kelopak mengendur. Perhatikan dua penanda layar.

| Frame | 1268 | 1269 | 1270 | 1271 | 1272 | 1273 | 1274 |
|---|---:|---:|---:|---:|---:|---:|---:|
| Y tinta teratas wilayah mata kiri | 241 | 187 | 193 | 199 | 204 | 208 | 212 |
| Y atas kumis | 270 | 273 | 273 | 271 | 268 | 266 | 267 |

Tanda teratas berpindah 54 piksel ke atas saat kumis bergerak 3 piksel ke bawah. Setelah pergantian gambar, tanda itu turun lagi 25 piksel dalam lima interval. Menggeser seluruh kepala akan ikut memindahkan kumis. Menginterpolasi semua titik wajah akan melewati bentuk yang tidak jelas. Lebih tepat mengganti bentuk saat maksud berubah, lalu meredakan tinggi alis.

### Kedipan dan persetujuan, tiga waktu yang berurutan

- **F39136 sampai F39142.** Senyum masih utuh saat kepala turun. Dua mata menjadi patokan menjelang perubahan.
- **F39143.** Mata kiri terlipat dan bentuk mulut diganti dalam satu frame. Garis pipi mengikuti tekanan baru. Lidah dan bidang terang di tepi rongga langsung terbaca.
- **F39144 sampai F39149.** Ibu jari masuk dan terangkat. Wajah mendahului penegas tangan sekitar sepersepuluh detik. Ekspresi masih terlihat di F39200.
- **Hubungan dengan narasi.** Di sekitar 652,14 detik, narasi berpindah ke dukungan Amerika Serikat. F39143 jatuh pada 652,38 detik. Pin bendera, raut puas dan gestur jempol menyampaikan sikap tokoh sementara latar yang kabur mempertahankan ironi situasinya.

### Teriakan, gerak kecil dalam bentuk besar

Pada [F19881 sampai F20032](ukur-akting/lidah.csv), pedagang memiliki rongga mulut tinggi dengan tepi bergerigi di bawah alis. Siluet mulut tetap mudah dikenali selama narator melaporkan teriakan berulang. Ujung lidah bergerak dari x476,5 sampai 496,1. Sesudah dikurangi titik tengah dua tepi bibir, simpangannya masih −2,45 sampai +10,95 piksel.

Bandingkan posisi relatif lidah dengan dirinya beberapa frame kemudian. Selisih mutlak rata-rata pada jarak 6 frame adalah 8,12 piksel. Pada jarak 12 dan 13 frame angkanya 0,98 dan 1,14 piksel. Jadi ada ayunan mendekati 12 sampai 13 frame pada contoh ini. Warna, perubahan bentuk dan sudut kepala juga memengaruhi pengukuran. Pertahankan rongga yang kuat, gerakkan lidah di dalamnya, lalu gerakkan lengan pada aksen yang lebih panjang.

### Tawa, tiga denyut dalam satu tarikan

[Tabel tawa](ukur-akting/tertawa.csv) menelusuri pita vertikal tujuh piksel di tengah kepala. Tinggi ialah jarak tepi bawah kumis sampai area putih di bawah bibir, termasuk garis bawah. Ukuran ini dapat diulang dari berkas yang sama.

| Fase dari F66662 | 0 | 5 | 10 | 15 | 20 | 25 | 26 | 31 | 40 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Tinggi terukur, px | 9 | 89 | 65 | 88 | 62 | 87 | 87 | 30 | 10 |

Tiga puncak dipisahkan oleh dua penutupan dangkal. Penutupan panjang baru datang setelah puncak ketiga. Titik terendah berulang di F66662, F66702, F66742, F66782 dan F66822. Selang 40 frame setara 0,667 detik. Tinggi puncak pertama turun dari 89 ke 86, 83, 81 lalu 82 piksel. Lebar kepala pada y178 juga mengecil dari 295 ke 283 piksel pada kelima puncak itu. Sebagian perubahan skala berasal dari komposisi.

Rincian satu penutupan dan pembukaan berikutnya, satu angka per frame.

| Rentang | Tinggi dalam piksel |
|---|---|
| F66688 sampai F66697 | 87 · 76 · 64 · 53 · 41 · 30 · 28 · 24 · 22 · 21 |
| F66698 sampai F66707 | 19 · 17 · 14 · 12 · 10 · 23 · 41 · 55 · 70 · 86 |

Dari F66688 ke F66702, tepi kumis turun dari y163 ke y186 dan ujung bawah mulut naik dari y250 ke y196. Dua tepi saling mendekat. Pada F66707 keduanya berada di y178 dan y264. Penutupan memakan 14 interval, pembukaan hanya 5. Menyetel satu sinus seragam untuk kepala, mulut dan bahu akan menghilangkan perbedaan ini.

### Dari tawa ke ancaman

Di F66852 sampai F66856 badan memendek. Pada F66857 puncak rambut maju, mata hampir tersembunyi, tangan berpindah ke meja. Kedua tangan menetap sekitar F66862 sampai F66863. Aksen cahaya kuning pendek tampak F66866 sampai F66868. Wajah kemudian diperbesar dan tubuh menjadi bingkai gelap di kedua sisinya. Kata yang membawa perubahan niat terdengar sekitar 1114,22 detik. F66857 berada di 1114,28 detik. Dorongan kamera berikutnya pada F67032 sampai F67035 berdekatan dengan penekanan kecepatan di 1117,42 detik.

Susunan ini memisahkan antisipasi, pose baru, kontak, aksen dampak, lalu penahanan. Bila semua dipasang tepat di satu frame, penonton kehilangan waktu untuk melihat tangan mendarat.

## 3. Ruang dan sudut kamera

### Pasar, detik 330

Pada F19800, **titik hilang kelompok nat lantai sekitar (531,175)** atau 41,5% dari kiri dan 27,3% dari atas. Empat [garis terukur](ukur-akting/nat.csv) bertemu di dekat pintu. Pada F19470, enam garis memberi (533,178). Dua pengamatan ini lebih mendukung posisi tersebut daripada perkiraan lama 30% dan 15% untuk bidikan detik 330. Hasil ini hanya berlaku pada keluarga garis lantai itu. Satu titik hilang belum cukup untuk menetapkan seluruh orientasi kamera.

Muka pedagang berada dekat (416,190), sekitar 115 piksel ke kiri dari titik hilang. Lantai membawa mata ke pintu. Kontras wajah putih dan pola merah memindahkan perhatian sedikit ke kiri. Kepala pembeli di kanan depan kira-kira 3,3 kali lebar kepala pedagang. Rambut dan bahunya keluar bingkai. Celah di antara kedua sosok mempertahankan pandangan ke arah lawan bicara. Bayang elips menyambungkan kaki pedagang dengan lantai. Tinggi batas lantai dan dinding di sekitar separuh gambar tidak sama dengan tinggi titik hilang.

### Bukti kedalaman selama kamera bergerak

Hasil pelacakan [F19560 sampai F19800](ukur-akting/ruang.csv), selang empat detik. Pergeseran diukur di titik patokan masing-masing bidang, dengan sumbu y ke bawah.

| Wilayah | Perubahan ukuran | Geser x / y | Titik pendukung |
|---|---:|---:|---:|
| Kepala dan kacamata depan | +7,09% | +24,1 / −4,6 px | 94 |
| Pedagang | +2,20% | −5,7 / −2,4 px | 141 |
| Pintu belakang | +2,11% | −3,0 / −2,0 px | 33 |
| Dinding kiri | +2,28% | −11,1 / −1,0 px | 47 |

Pembesaran seragam bisa menggerakkan benda di kiri dan kanan ke arah berlawanan. **Bukti yang lebih kuat ada pada perbedaan skala lokal.** Satu transformasi pembesaran seragam tidak dapat sekaligus menghasilkan +7,09% dan +2,11%. Gerak aktor bisa ikut berperan. Di fframes, letakkan bidang depan, pemain dan set pada kedalaman terpisah, lalu periksa skala layar serta penutupannya di awal, tengah dan akhir lintasan.

### Mengganti posisi penonton

| Frame | Keputusan gambar | Pengaruh terhadap cerita |
|---|---|---|
| F0 → F42 → F75 | Dari balik kepala penonton di balkon. Fokus berpindah ke panggung, lalu penghalang menghilang. | Penonton menemukan ruang seperti seorang saksi. |
| F86 → F155 | Berpindah ke bawah podium. Tepi panggung miring sekitar −12° dalam gambar, bendera juga menyimpang dari vertikal. | Memberi kuasa dan ketidakstabilan. Kemiringan satu garis tidak cukup untuk membaca sudut putar kamera. |
| F354 → F390 → F438 | Kamera rekam menjadi bingkai gambar arsip, kilatan putih memutusnya, lalu figur gambar kembali. | Menghubungkan bukti arsip dengan lelucon tanpa perlu judul tambahan. |
| F13700 | Tangan dekat kamera memindahkan figur kecil di atas papan. | Hubungan penguasa dengan orang lain terbaca lewat ukuran, kontak dan pilihan benda. |
| F26940 | Tokoh diapit siluet wilayah dengan tanda visual yang bertentangan. | Penilaian dua pihak diubah menjadi pertentangan bentuk dan posisi. |
| F32400 → F33360 | Sudut rendah dengan merah menyala beralih dalam rangkaian itu ke sosok kecil di depan matahari. | Perubahan skala mengalihkan perhatian dari ekspresi ke arah gerak dan akibat. |
| F50000 | Kepala dan bahu besar terpotong di kanan, kelompok kecil bergerombol jauh di atas bidang miring. | Jarak dan arah kedatangan bisa dibaca serentak. |
| F80640 dan F87120 | Tiga kepala mengelilingi kertas, lalu pada contoh lain tiga prajurit berhimpit dengan variasi raut. | Arah kepala, tinggi, dan sela negatif membentuk kelompok tanpa mengulang wajah yang sama. |
| F94140 → F94320 → F94680 | Penutup bergeser dari atas. Terlihat orang di bawahnya. Kemudian kamera berada di dalam lubang menghadap bukaan. | Satu benda dan satu sumbu vertikal menyambungkan geografi dengan rasa terkurung. |
| F98340 | Sosok bergeser ke kanan dengan bidang langit dan garis pagar panjang di kiri. | Ruang kosong menurunkan tekanan sebelum penutup. |

## 4. Cara gambar mengikuti narasi

**Kapan penonton boleh mengenali informasi?** Jawabannya dapat berbeda dari saat benda pertama kali muncul atau saat namanya disebut.

### Aula

- F892 (14,87 dtk) sudah memperlihatkan kerumunan menjelang klausa tentang ketidaktahuan pada sekitar 15,00 dtk. Di kanan, kamera rekam sudah hadir dalam keadaan kabur.
- Antara F1015 dan F1026 perhatian beralih ke kanan selama sekitar 183 milidetik. Kata penghubung terdengar sekitar 16,86 dtk, tindakan menyadari pada 17,52 dtk, dan nama bendanya sekitar 18,46 dtk. Penonton mendapat kesempatan menemukan apa yang salah lebih dahulu.
- F1184 (19,73 dtk) kembali ke mimbar menjelang sapaan pada sekitar 19,94 dtk. Raut berganti pada F1269 (21,15 dtk), sedikit mendahului klausa berikutnya sekitar 21,30 dtk. F1407 membawa reaksi ke pihak pendengar.

| [Aula](ukur-akting/aula.csv) | F1015 | F1020 | F1026 |
|---|---:|---:|---:|
| Tepi kuat penonton kiri | 5,658% | 1,723% | 0% |
| Tepi kuat kamera kanan | 0% | 0,003% | 1,129% |

### Pasar

F19470 memperlihatkan ponsel sebagai sebab. Pedagang mulai masuk sekitar F19476. Di F19509 pembeli sudah berbalik, dekat penyebutan pedagang pada 324,92 detik. Sekitar F19835 sampai F19853 gambar mendekat ke pembicara. Rongga mulut yang ditahan dan lidah yang bergoyang menerjemahkan pengulangan tanpa mengeja setiap suku kata narator.

F20036 (333,93 detik) membalik sudut ke reaksi pembeli menjelang narasi tentang segera pergi. Fokus bergerak dari pedagang di kiri ke pembeli di kanan. Tetes keringat, arsiran dagu dan kilap kacamata mengambil alih dialog. Ia baru keluar sekitar F20398 dan pada F20430 kacamata tertinggal di udara. Jeda antara klaim narator dan aksi memberi ruang untuk lelucon kedua.

| [Pasar](ukur-akting/pasar.csv) | F20079 | F20086 | F20096 |
|---|---:|---:|---:|
| Tepi kuat pedagang kiri | 1,592% | 1,654% | 0% |
| Tepi kuat pembeli kanan | 0% | 7,546% | 10,285% |

Di aula, kedua wilayah sempat kehilangan banyak tepi. Di pasar, sasaran baru sudah tajam saat yang lama masih terlihat. Pilih jeda kabur singkat untuk perpindahan perhatian yang terasa mengejutkan. Pertahankan tumpang tindih saat penonton perlu membaca reaksi sambil mengingat penyebab.

### Peta

Pada F51665 peta memenuhi gambar. F51682 memperlihatkan batas papan dan catatan kecil di bawah. Menjelang F51694, sekitar kata yang bermakna semua pihak pada 861,56 detik, dua punggung masuk mengapitnya. F51717 menahan komposisi baru dan warna peta makin surut. Penonton menyadari bahwa yang dilihatnya sekarang adalah benda yang sedang ditonton orang lain. Letak figur pada peta mempertahankan kesinambungan saat makna ruang berubah.

## 5. Lingkungan, warna dan kepadatan detail

Di pasar, kotak ubin mengecil ke belakang. Pola titik kerudung mengikuti lipatan. Sambungan panel pintu lebih halus daripada kerah pembeli. Gagang pintu kecil menjaga skala arsitektur. Di meja, jajaran bingkai, tepi meja melengkung dan lengan gelap mengitari wajah. Di senja, hanya siluet dan bayang panjang yang diperlukan. **Detail terpadat ditempatkan pada bahan yang menerangkan benda atau tindakan.**

| Contoh | Median abu-abu | Area abu-abu < 45 |
|---|---:|---:|
| F33360, senja | 139 | 3,9% |
| F19800, pasar | 149 | 8,9% |
| F1200, mimbar | 81 | 16,1% |
| F954, aula | 85 | 30,2% |
| F66688, tertawa | 62 | 39,4% |
| F66892, membungkuk di meja | 51 | 45,7% |

Keenam contoh memakai ambang terang 45 pada resolusi asli. Luas bidang gelap berubah menurut pencahayaan. Pada matahari terbenam, siluet dapat memenuhi sebagian besar layar. Di ruang kerja, tepi pipi dan pakaian tetap perlu terpisah dari latar.

## 6. Hubungan dengan produksi

Pada bidikan pasar, arah nat dan pergeseran tiap lapisan memberi petunjuk tentang letak kamera. Di mimbar, penonton membaca perubahan sikap dari sela antara alis dan mata. Pada bidikan tawa, waktu bukaan rahang bisa diperiksa meskipun jumlah piksel pada wajah berubah.

Lihat [penerapan pada tubuh dan kamera](sistem-akting.md) serta [perbandingan tinta dan gerak setelah enkode](hasil-wajah.md).
