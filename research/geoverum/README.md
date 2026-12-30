# Penyuntingan delapan video standar Geoverum

Di Great Lakes, nomor 1 muncul di atas danau pertama pada frame 184. Dua belas frame kemudian, nomor 5 mulai terlihat. Nama tiap danau menyusul sesuai urutan narasi. Setelah nama terakhir muncul, kelima danau menyala bersama. Peta yang sama tetap terlihat sepanjang bidikan.

Dalam delapan video, median 375 selang antarkejadian adalah 1,5 detik. Satu bidikan bisa memuat beberapa kejadian. Misalnya, garis batas muncul, wilayah berubah warna, lalu namanya terbaca.

[Panduan produksi](../../.agents/skills/geoverum/references/panduan.md) menjelaskan kapan memakai tiap teknik. [Asal aturan](dasar-aturan.md) mencantumkan contoh adegannya. [Metode analisis](../../.agents/skills/geoverum/references/analisis.md) menjelaskan cara mengukur waktunya.

## Video standar

Setiap video memuat 30 frame per detik. Nomor frame dimulai dari 0. Misalnya, G184 berarti frame 184 dalam Great Lakes. Durasi pada tabel sama dengan jumlah frame dibagi 30.

[Daftar sumber](data/sumber.csv) mencatat ID YouTube dan SHA-256 setiap berkas asli. Video dan lembar pemeriksaan tersimpan di luar Git.

| Kode | Video | Durasi dalam detik | Adegan pembanding |
|---|---|---:|---|
| W | The True Size of Hawaii | 67,13 | W59 hingga W90, penomoran pulau. W628 hingga W722, salinan kepulauan di atas daratan. W841 hingga W1337, gerak lempeng dalam tampak samping. |
| S | Which Country Gets the Most Snow? | 70,63 | S149 hingga S451, kedua kutub. S621 hingga S746, syarat terbentuknya salju. S1178 hingga S1276, tiga cuplikan jalan. S1620 hingga S2115, perjalanan uap air ke pegunungan. |
| B | Why is the Netherlands Called Holland? Why Dutch? | 66,23 | B31 hingga B153, dua nama. B365 hingga B444, arti nama. B805 hingga B987, letak dua provinsi. B1573 hingga B1815, perubahan makna kata. |
| G | Why the Great Lakes Are So Great | 79,13 | G184 hingga G337, nomor dan nama. G615 hingga G1050, volume air dan kedalamannya. G1094 hingga G1375, perbandingan luas. G1980 hingga G2100, jalur air. |
| V | Why Virginia Split Into Two States | 72,27 | V78 hingga V304, tiga pasang negara bagian. V832 hingga V1050, perpecahan. V1865 hingga V2118, batas baru dan peta masa kini. |
| F | Florida | 90,13 | F16 hingga F195, tiga harga. F424 hingga F444, perubahan warna. F1670 hingga F1700, peralihan dari darat ke peta. |
| D | Dingo Fence | 62,10 | D246 hingga D250, judul. D289 hingga D380, kamera menjauh dari lahan hingga seluruh benua terlihat. D534, layar terbagi. D1550 hingga D1576, kembali ke peta. |
| H | Halifax | 61,70 | H84 hingga H118, ayunan kapak. H557 hingga H649, kamera mendekati pelabuhan. H798, ledakan. H891 hingga H903, dua ukuran. |

## Susunan cerita

| Video | Pembuka | Penjelasan | Penutup |
|---|---|---|---|
| W | Delapan pulau tampak kecil dibandingkan dengan daratan Amerika Serikat. | Sorotan memanjang mengikuti deretan pulau. Salinannya melintang di atas daratan. Tampak samping memperlihatkan bagian gunung yang terendam. | Setelah narator menjelaskan status Midway, pesawat mendarat di atol itu. |
| S | Salju menutupi wajah di peta. | Kamera berpindah dari kutub ke Jepang, lalu mendekati Kota Aomori. Garis angin dan tetes air menunjukkan bagaimana salju terbentuk di lereng gunung. | Judul pembuka muncul lagi dengan panah ke Jepang. |
| B | Nama Holland dan Netherlands muncul berdampingan. | Tanda sama dengan berubah menjadi tanda tidak sama dengan. Peta menunjukkan dua provinsi yang disebut Holland. | Sebutan setempat muncul di samping bendera. |
| G | Garis batas Amerika Serikat dan Kanada muncul sebelum kelima danau menyala. | Air danau menutupi daratan. Tingginya terlihat di kaki seseorang. Kontur beberapa negara mengelilingi satu danau untuk membandingkan luasnya. | Ikon manusia dan hewan mengitari danau saat judul muncul kembali. |
| V | Tiga pasang negara bagian memiliki nama serupa. | Dua pasangan meredup. Pada peta Virginia, ikon tambang dan perkebunan memperlihatkan perbedaan ekonomi kedua wilayah. | Peta masa kini menggantikan peta perang. Virginia Barat tetap menonjol. |
| F | Tiga harga muncul berurutan. Harga Florida $0. | Peta kertas muncul pada detik 12,1. Dua tokoh berunding di darat. | Warna Florida, Texas, lalu Meksiko berubah. |
| D | Kaca pembesar mencari pagar di peta Australia yang semula terbalik. | Dingo muncul di depan kisi biru. Kilas balik mulai pada detik 33,0. | Pagar memisahkan domba dan dingo. |
| H | Sebatang pohon menempuh perjalanan dari Kanada ke Boston. | Kilas balik mulai pada detik 8,7. Kamera mendekati pelabuhan untuk memperlihatkan tabrakan. Kereta kemudian membawa bantuan. | Lampu pada pohon yang sama menyala di Boston. |

Dalam Florida, Dingo Fence, dan Halifax, pergantian latar menandai awal kilas balik. Dalam Virginia, peta tetap di tempatnya saat tahun, bendera, dan batas berubah. Video Belanda memakai peta kertas dua kali. Peta pertama menjelaskan arti nama Netherlands. Peta kedua memperlihatkan perubahan arti kata Dutch.

## Kepadatan dan kamera

| Video | Kejadian | Median selang dalam detik | Selang di atas 3 detik | Citra satelit luas | Dugaan potongan | Frame terlacak | Frame bergerak | Gerak | Median lama gerak dalam frame |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| W | 47 | 1,5 | 0 | 61% | 3 | 96% | 71% | 28 | 38 |
| S | 50 | 1,43 | 0 | 61% | 8 | 89% | 78% | 41 | 27 |
| B | 46 | 1,5 | 0 | 75% | 2 | 99% | 67% | 34 | 35 |
| G | 60 | 1 | 1 | 74% | 3 | 97% | 68% | 36 | 40 |
| V | 51 | 1,5 | 1 | 100% | 1 | 99% | 68% | 32 | 46,5 |
| F | 52 | 1,5 | 4 | 42% | 9 | 98% | 53% | 45 | 28 |
| D | 36 | 1,5 | 1 | 47% | 2 | 94% | 54% | 31 | 24 |
| H | 41 | 1,35 | 3 | 38% | 1 | 93% | 73% | 30 | 44 |

Persentase gerak kamera dihitung dari frame yang berhasil dilacak. Porsi citra satelit luas dihitung dari durasi [adegan](data/adegan.csv) dengan latar utama `citra satelit`. Semua persentase dibulatkan.

Dalam Virginia, peta satelit tetap terlihat di balik ikon dan warna sepanjang video. Di Florida, peta kertas mengisi 30% durasi dan adegan di darat 28%. Dingo Fence memakai peta kertas selama 31% durasi, kisi biru 17%, dan citra lahan 5%. Halifax memakai peta perang selama 18% durasi dan citra kota 45%.

### Jarak antarkejadian

Dalam [daftar kejadian](data/kejadian.csv), satu deret nomor dihitung sekali jika narator hanya menyebut jumlahnya. Setiap nama yang diucapkan terpisah dihitung sebagai satu kejadian. Selang diukur antara dua kejadian berurutan dalam video yang sama.

Dalam delapan video terdapat 383 kejadian dan 375 selang. Median selangnya 1,5 detik dengan kuartil 1 dan 2 detik. Pada W, S, B, G, dan V, 254 kejadian menghasilkan 249 selang dengan median yang sama.

### Lama gerak kamera

[Skrip pengukur](../../.agents/skills/geoverum/scripts/ukur.py) melacak titik di luar area caption pada gambar 540 × 960 piksel. Gerak terhitung jika sedikitnya 35% titik mengikuti transformasi yang sama dan salah satu syarat berikut terpenuhi.

- Gambar bergeser lebih dari 1,5 piksel per frame pada ukuran asli.
- Skala berubah lebih dari 0,15% per frame.

Skrip menghitung persentase frame bergerak sebelum menggabungkan gerak yang terpisah jeda paling lama 2 frame. [Daftar gerak](data/gerak.csv) hanya memuat gerak yang berlangsung setidaknya 6 frame setelah penggabungan.

Median 277 gerak dalam delapan video adalah 34 frame. Kuartil bawahnya 22 frame dan kuartil atasnya 51 frame. Untuk 171 gerak dalam W, S, B, G, dan V, mediannya 39 frame dengan kuartil 22 dan 54 frame.

Saat kamera menyusuri puncak gunung di Hawaii, sumber magma mulai menyala pada W993. Kamera masih bergerak sampai W1009.

| Video | Awal | Akhir | Lama dalam frame | Gerak kamera |
|---|---|---|---:|---|
| W | W845 | W1009 | 164 | Menyusuri deretan puncak gunung |
| S | S791 | S936 | 145 | Mendekati Jepang |
| H | H557 | H649 | 92 | Mendekati pelabuhan |
| D | D289 | D380 | 91 | Menjauh dari pagar hingga seluruh Australia terlihat. Citra berganti pada D331. |
| F | F2 | F58 | 56 | Mendekati Amerika Utara |

### Pemeriksaan potongan

Detektor menandai [dugaan potongan](data/potongan.csv) saat warna dan kecerahan berubah mendadak dan hanya sedikit titik yang masih bisa dilacak. Gerak kamera yang cepat bisa terbaca sebagai potongan. Sapuan yang berlangsung beberapa frame bisa luput. [Ringkasan durasi bidikan](data/ringkasan.csv) memakai hasil detektor. Tabel ini membandingkannya dengan gambar asli.

| Video | Frame kandidat | Yang terlihat saat diperiksa |
|---|---|---|
| W | 841, 1125, 1337 | Pergantian ke irisan, sapuan gelap ke irisan kedua, lalu kembali ke peta. Pada W1926, kamera mendekati atol. |
| S | 148, 449, 1176, 1207, 1238, 1274, 1441, 1527 | Bola Bumi mulai S149, peta datar S451. Cuplikan jalan mulai S1178, S1207, S1238. Sapuan gelap menutupi jalan S1274. Peta mulai terlihat lagi S1276. Ilustrasi mulai S1441 dan peta kembali S1528. |
| B | 280, 777 | Dua potongan terjadi saat kamera bergerak ke nama resmi dan batas provinsi. Detektor melewatkan garis pembagi pada B31, lembar peta pada B365, dan pergantian zaman sekitar B1573. |
| G | 1050, 1431, 1539 | Pada G1050, kamera mendekati satu danau. Dua tanda lainnya muncul saat lingkaran menutup lalu membuka peta. Detektor melewatkan kisi pada G1094 dan sapuan pada G1184. |
| V | 400 | Batas modern hilang dan warna koloni muncul di lokasi yang sama. Perpecahan, pergantian warna dan sapuan V2110 berlangsung tanpa kandidat baru. |

## Waktu gambar dan ucapan

Pada [55 pasangan gambar dan kata](data/teknik.csv), gambar mendahului ucapan dengan median 5 frame. Kuartil bawah dan atasnya masing-masing 3 dan 8 frame. Waktu munculnya gambar berkisar antara 27 frame sebelum kata dan 15 frame sesudahnya. Median 41 pasangan dari W, S, B, G, dan V juga 5 frame.

Selisihnya adalah nomor frame awal kata dikurangi nomor frame saat gambar mulai terlihat. Pengenalan ucapan otomatis bisa meleset beberapa frame.

Dalam video salju, Jepang mulai memutih pada S866. Narator baru menyebut Jepang pada S875. Selisih 9 frame ini menunjukkan bagaimana sorotan bisa membocorkan jawaban. Dalam produksi Geoverum, [jawaban muncul saat diucapkan](../../.agents/bersama/produksi.md#gambar-dan-jawaban).

### Dua tempo untuk daftar

| Fungsi | Frame pertama tiap penanda | Selang dalam frame |
|---|---|---|
| Nomor delapan pulau | W59, 61, 63, 65, 66, 67, 68, 69 | 2, 2, 2, 1, 1, 1, 1 |
| Nomor lima danau | G184, 187, 190, 193, 196 | 3, 3, 3, 3 |
| Lima nama danau yang diucapkan | G221, 242, 263, 282, 297 | 21, 21, 19, 15 |
| Tiga kota yang diucapkan | B1098, 1124, 1149 | 26, 25 |

Waktu masuk dihitung sejak nomor, label, atau ikon mulai terlihat, sekalipun masih kecil. Untuk nomor, median 11 selang adalah 2 frame dengan rentang 1 sampai 3 frame. Untuk nama yang diucapkan, median 6 selang adalah 21 frame dengan rentang 15 sampai 26 frame.

Di Great Lakes, nama danau yang sudah disebut tetap terlihat saat nama berikutnya muncul. Di Virginia, tiga pasang negara bagian menyala bergiliran. Dua pasangan lalu meredup hingga hanya pasangan Virginia yang menonjol, seperti terlihat pada V78 hingga V304.

### Angka dan pembanding

| Ukuran | Angka mulai terlihat | Nilai akhir tercapai | Lama | Waktu baca |
|---|---|---|---:|---|
| Panjang kepulauan | W461 | W494 | 33 frame | Setidaknya 77 frame, sampai W570 saat kamera mulai mendekat |
| Lama musim | S549 | S583 | 34 frame | 41 frame hingga S623, lalu angka kabur dan tertutup |
| Luas danau | G1189 | G1237 | 48 frame | Setidaknya 127 frame, sampai G1363 bersama kontur negara lain |

Durasi penghitung dimulai saat sebagian angka terlihat. Frame pertama dengan nilai akhir menandai awal waktu baca. Median durasi ketiga penghitung adalah 34 frame. Di G1641, tinggi gelombang langsung muncul dengan satuannya.

Dalam video Hawaii, salinan kepulauan melintasi laut menuju daratan pada W631 hingga W661. California dan Texas menyala di kedua ujungnya pada W689 dan W709. Dalam Great Lakes, bentuk danau tetap di tempatnya saat kontur negara lain muncul di sekelilingnya pada G1219 hingga G1363. Dingo Fence dan Halifax menempatkan dua ukuran di panel terpisah.

Pada G615 hingga G954, air menutupi daratan. Sebuah lingkaran memperbesar gambar kaki seseorang untuk menunjukkan kedalaman air. Pada S1348 hingga S1490, penggaris, orang, dan bangunan bergantian menunjukkan tinggi salju. S1375 dan S1490 menampilkan tinggi yang sama dalam meter, tetapi nilai dalam satuan kaki berbeda.

### Gerak yang menjelaskan proses alam

Dalam Hawaii, sumber panas tetap di tempat saat lempeng dan puncak gunung bergeser pada W841 hingga W1337. Dalam video salju, tetes air melengkapi persamaan pada S716 hingga S719. Saat angin mencapai lereng, tetes air berubah menjadi keping salju pada S1916 hingga S1935. Di Great Lakes, garis bercahaya menghubungkan danau dengan muara pada G1980 hingga G2100.

### Bingkai tegak dan sorotan wilayah

Citra satelit memenuhi bingkai pada W33, S1053, B939, G271, dan V149. Di sekitar Hawaii, relief dasar laut masih terlihat. Pada W33 dan V149, area di luar sorotan lebih gelap. Di G271, danau kecil berpijar dan garis tipis menghubungkannya dengan nama di luar batas danau. Di B939, nama dua provinsi yang berdekatan memakai alas kuning.

Pada W384 dan W512, angka mengikuti kemiringan gugus pulau. Caption tetap mendatar. Di S1401, angka berada di samping penggaris. Di G1302, luas danau tertulis di dalam batasnya.

Pijar biru pada pertanyaan pembuka di S68 muncul kembali pada judul penutup di S2080. Panah di bawah judul penutup menunjuk Jepang. Judul Great Lakes juga muncul lagi di atas kelima danau menjelang akhir.

| Contoh | Mulai | Paling pucat | Warna tetap | Lama memudar |
|---|---|---|---|---:|
| California | W689 | W691 | W702 | 11 frame |
| Texas | W709 | W711 | W722 | 11 frame |
| Jepang | S866 | S869 | S883 | 14 frame |
| AS | G25 | G29 | G51 | 22 frame |
| Kanada | G41 | G45 | G67 | 22 frame |
| Louisiana | F16 | F20 | F36 | 16 frame |
| Alaska | F106 | F110 | F127 | 17 frame |
| Texas | F424 | F426 | F444 | 18 frame |
| Meksiko | F2664 | F2666 | F2692 | 26 frame |
| Kanada | H7 | H9 | H30 | 21 frame |

Setiap sorotan memiliki tiga titik ukur. Kolom "Mulai" mencatat saat wilayah mulai terang. "Paling pucat" mencatat frame pertama dengan warna paling terang. "Warna tetap" mencatat saat warna wilayah berhenti berubah.

Untuk Hawaii dan Great Lakes, sampel warna berasal dari bagian dalam wilayah yang bebas tulisan dan garis. Di video salju, sorotan putih berubah menjadi oranye saat kamera bergerak. Pergeseran relief membuat waktu akhir perubahan warna lebih sulit ditentukan.

Dalam 10 contoh, waktu menuju warna paling pucat berkisar antara 2 dan 4 frame dengan median 2,5 frame. Warna kemudian memudar selama 11 sampai 26 frame dengan median 17,5 frame. Setelah pembulatan, kedua durasinya menjadi 3 dan 18 frame. Dingo Fence juga memakai sorotan ini, tetapi durasinya tidak diukur per frame.

### Pergantian latar dan patokan

Di Great Lakes dan Virginia, garis putih menyapu layar dari kanan ke kiri. Garis itu terlihat pada G1184 hingga G1191 dan V2110 hingga V2117. Pada G1192 dan V2118, garis sudah hilang. Kedua sapuan berlangsung 8 frame. Danau dan Virginia Barat tetap di tempat saat latar berganti.

Dalam video Belanda, garis pembagi masuk dari kanan pada B31. Garis berhenti di tengah sekitar B48 hingga B62, lalu keluar pada B86. Selama jeda itu, kedua nama terbaca berdampingan. Di Halifax, garis muncul pada H891. Kedua panel terbaca 6 frame kemudian pada H897. Di Dingo Fence, garis juga masuk dari kanan pada D534.

Di Florida dan Dingo Fence, gambar mengecil dan kabur sebelum potongan. Gerak ini berlangsung 11 frame pada F1670 hingga F1681 dan 9 frame pada D1550 hingga D1559. Gerak searah berlanjut masing-masing 19 dan 17 frame setelah potongan. Median dua contoh itu 10 frame sebelum potongan dan 18 frame sesudahnya. Pada H262, posisi benua tetap saat peta berganti. Potongan S149 dan V400 terjadi saat kamera bergerak cepat.

### Waktu benturan

Di Halifax, ayunan awal kapak berlangsung dari H84 hingga H92. Kapak mengenai pohon sekitar H96. Pohon mulai miring pada H112 dan rebah pada H118. Di Virginia, bola berantai muncul pada V351. Permukaan sudah retak pada V352 dan debu menyebar pada V355.

## Teks

| Video | Garis dasar pada 1080 × 1920 | Tinggi huruf tegak | Warna caption | Nomor frame sampel |
|---|---:|---:|---|---|
| W | 1385 | sekitar 39 px | Putih | 29, 85, 195, 595, 710, 1629 |
| S | 1369 | sekitar 42 px | Kuning pada kata aktif | 19, 64, 417, 746, 1248, 2098 |
| B | 1385 | sekitar 39 px | Putih | 30, 54, 235, 456, 805, 1609 |
| G | 1385 | sekitar 39 px | Putih | 38, 55, 136, 252, 1655, 2095 |
| V | 1377 | sekitar 39 px | Putih | 15, 90, 149, 449, 938, 2035 |
| F | 1385 | 39 px | Putih, dialog miring | Tidak tercatat |
| D | 1385 | 38 px | Putih | Tidak tercatat |
| H | 1369 | 42 px | Kuning `#EBD24F` | Tidak tercatat |

Pada W, S, B, G, dan V, pengukuran memakai gambar ukuran asli pada baris piksel 1300 hingga 1424. Letak garis dasar mengikuti tepi bawah huruf tanpa ekor. Tinggi huruf diukur pada huruf tegak yang terlihat utuh. Huruf yang sedang memudar atau menyatu dengan latar terang diperiksa satu per satu. Untuk delapan video, median garis dasar berada di y = 1385 dan median tinggi huruf sekitar 39 piksel. Jenis huruf asli belum diketahui.

Caption menempati satu baris pendek. Di Florida, Dingo Fence, dan Halifax, tiap baris berisi satu sampai lima kata dan mencapai opasitas penuh dalam sekitar 4 frame. Pada W, B, G, dan V, semua kata tetap putih. Di S dan H, kata yang sedang diucapkan berwarna kuning.

[Detektor caption](data/caption.csv) membandingkan posisi piksel putih atau kuning antarframe. Di video Belanda, detektor hanya menemukan 9 rentang meski frasa berganti jauh lebih sering. Durasi hasil deteksi hanya mewakili sebagian ucapan.

Nama wilayah dan angka bergerak terpisah dari caption. Pada H8 dan D246, judul bertambah satu huruf tiap frame. Pada G29 hingga G56, nama kedua negara muncul bertahap dengan huruf timbul. Nama kota memakai alas kuning pada B1104 hingga B1160 dan alas gelap pada S417. Pada S1401, angkanya kuning dan satuannya putih. Pada W512, keduanya putih.

Dalam video Belanda, balon percakapan mengikuti kapal pada B1375 hingga B1560. Caption tetap menampilkan ucapan narator. Di Florida, wajah muncul pada wilayah negara. Di Dingo Fence, kanguru bermata besar. Di video salju, mata pada peta bergerak saat salju menumpuk.

## Suara

| Video | Kenyaringan dalam LUFS | Rentang dalam LU | Puncak dalam dBTP | Kata per menit | Jeda di atas 0,4 detik |
|---|---:|---:|---:|---:|---:|
| W | −14,8 | 1,5 | +0,1 | 212 | 6 |
| S | −14,5 | 2,3 | +0,3 | 187 | 6 |
| B | −14,5 | 1,9 | −0,8 | 203 | 9 |
| G | −14,7 | 2,0 | −0,8 | 181 | 11 |
| V | −14,7 | 1,8 | +0,3 | 173 | 10 |
| F | −14,3 | 2,8 | +0,1 | 165 | 21 |
| D | −14,4 | 2,1 | +0,1 | 185 | 14 |
| H | −14,3 | 2,4 | +0,1 | 204 | 9 |

Pengukuran campuran asli memakai FFmpeg dengan filter `ebur128=peak=true`. Median kenyaringan delapan video adalah −14,5 LUFS. Puncak sejati semua video melebihi [batas audio produksi](../../.agents/bersama/audio.md). Kecepatan bicara dihitung dengan membagi jumlah kata yang dikenali dengan durasi dalam menit antara awal kata pertama dan akhir kata terakhir.

Dalam lima video yang didengarkan, suara narator lebih jelas daripada musik. Tabel ini mencatat bunyi yang terdengar saat gambar berubah.

| Video | Detik | Bunyi dan gambar |
|---|---|---|
| W | 42 hingga 45 | Gemuruh terdengar saat puncak gunung bertambah. |
| S | 63 hingga 65 | Bunyi pendek terdengar saat tetes air berubah menjadi salju. |
| B | 36 hingga 39 | Bunyi pendek terdengar bergiliran saat kincir muncul. |
| G | 21 hingga 29 | Bunyi air berlanjut saat air menutupi benua demi benua. |
| V | Sekitar 11,7 | Benturan terdengar saat bola jatuh. |

Di Halifax, tingkat suara berkisar antara −32 dan −28 dBFS pada H796 hingga H799. Suara naik pada H800, dua frame setelah ledakan terlihat pada H798.

## Batas analisis

- W, S, B, G, dan V mencakup 10.662 frame berukuran 1080 × 1920 piksel atau 355,4 detik. Pengukuran dengan `ukur.py` mencakup setiap frame. Pemeriksaan visual dengan `lembar.py` mengambil satu gambar tiap 15 frame. Pemeriksaan per frame mencakup dugaan potongan dan teknik terpilih.
- Untuk F, D, dan H, laporan memakai hasil ukur yang sudah tersedia. Sampel visualnya juga mencakup dua gambar per detik. Analisis suara ketiga video ini terbatas pada hasil ukur. Hanya W, S, B, G, dan V yang didengarkan sampai akhir.
- Ketelitian waktu kejadian pada lembar gambar sekitar 0,5 detik. Peralihan yang lebih singkat bisa luput. Gerak benda besar bisa terbaca sebagai gerak kamera. Gambar kabur menyulitkan pengukuran skala.
- Waktu kata pada W, S, B, G, dan V berasal dari transkripsi otomatis dengan `faster-whisper` model `small`. Alat transkripsi lain bisa menghasilkan waktu kata yang berbeda. Narasi sumber berbahasa Inggris. Tempo narasi Indonesia mengikuti rekamannya sendiri.
- Musik, efek, dan ucapan menyatu dalam satu trek. Tingkat suara tiap unsur tidak diukur terpisah.
- Analisis ini terbatas pada penyuntingan. Klaim geografis, skala, tahun, batas wilayah, dan izin penggunaan ulang aset belum diverifikasi.
