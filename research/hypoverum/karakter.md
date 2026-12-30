# Karakter Hypoverum dari panggul sampai wajah

**Mulai dari potongan jas dan bentuk celana.** Pada empat kostum bercelana di katalog, latar langsung terlihat di antara kaki begitu jas berakhir. Pada sembilan contoh berdiri di video acuan, masih ada bidang celana utuh di bawah jas, biasanya setinggi kira-kira sepersepuluh tokoh. Bidang itu memberi ruang untuk menggambar arah panggul, pangkal paha dan tarikan kain.

**Atur tumpuan sebelum menggambar kerut.** Pada pengukuran awal, dua belas dari 13 pose bawaan memakai jarak kaki yang sama. Mengangkat tangan, berbisik dan menunjuk mengubah tubuh bagian atas, sementara kedua lutut masih berada pada kedalaman yang sama. Untuk mengubah sikap tokoh, tentukan kaki yang menahan beratnya, baru letakkan panggul, lutut dan dada.

**Rancang poni bersama ekspresi terlebar.** Alis tinggi dan tawa lebar membutuhkan ruang di sisi wajah yang berbeda. Dalam percobaan, dua raut ringan sudah muat pada kelima gaya rambut. Keduanya bisa dipertahankan saat raut lain disesuaikan.

Bagian awal mencatat kondisi pustaka pada `68b98c06` dan percobaan pada gambar diam. [Hasil penerapan](#hasil-penerapan) membahas pengukuran sesudah perubahan. Lihat [ukuran tubuh](ukur-karakter/proporsi.csv), [pemeriksaan 13 pose](ukur-karakter/sambungan.csv) dan [uji awal 30 kombinasi wajah](ukur-karakter/raut.csv). Gambar pembanding lokal ada di `projects/riset-karakter-hypoverum/banding.html`, di luar Git.

## Mengapa paha terlihat seperti dua batang

Pada F38160 (10 menit 36 detik), tiga tokoh berdiri berdampingan. Dua jas terbuka memperlihatkan pinggang dan satu jas tertutup menutupi pinggang. Ketiganya masih memperlihatkan lengkung kain yang menyatukan paha. Pada F48960, lengkung di bawah perut turun ke jahitan pendek, lalu baru terbuka celah sempit di antara kaki. Pada F38880, sabuk dan tepi baju miring bersama badan. Garis miring memberi tahu sisi mana yang terangkat.

Di [pembentuk tubuh](../../scripts/aset-bersama/hypoverum/alat/tokoh.py), enam kostum memakai profil dasar badan yang sama. Batas bawahnya di `z = 0,195 T`. Di belakangnya ada dua tabung terpisah, masing-masing dengan tiga penampang di `0,290`, `0,180` dan `0,055 T`. Keduanya bertumpang tindih di atas, tetapi tiap tabung tetap punya ujung dan kontur sendiri. Jas panjang menyembunyikan pertemuan itu.

### Percobaan pada kurir yang sama

Lima gambar memakai kepala, arah pandang, posisi tangan, cahaya dan kamera yang sama. Semua angka dalam persen tinggi tokoh di layar. Angka acuan dan katalog adalah median per tokoh.

| Gambar | Celana utuh di bawah jas | Dari celah ke lantai | Tinggi sepatu | Jarak pusat sepatu |
|---|---:|---:|---:|---:|
| Acuan, 9 tokoh dalam 6 frame | 9,4 | 21,6 | 4,2 | 17,9 |
| Katalog lokal, 4 kostum | 0,0 | 15,5 | 8,4 | 25,2 |
| A · Kurir bawaan | 0,0 | 16,1 | 8,1 | 25,5 |
| B · Jas dipendekkan | — | 23,1 | 8,1 | 25,5 |
| C · Panggul dan paha menyatu | 9,9 | 21,3 | 8,1 | 25,5 |
| D · Lutut dibentuk dan sol diratakan | 9,7 | 21,8 | 5,5 | 22,1 |
| E · Kaki dirapatkan dan celana diturunkan di atas sepatu | 9,8 | 21,5 | 4,3 | 18,2 |

- **A ke B.** Ujung bawah jas naik ke `0,335 T`. Dua tepi miring di pangkal paha muncul, termasuk celah kecil 13 piksel di tengah. B tidak punya satu bidang celana yang bisa diukur. Memperpendek jas saja bisa memperjelas masalah.
- **B ke C.** Satu volume membulat dimasukkan di bawah jas dan disatukan dengan dua paha memakai [fungsi sambung](../../scripts/aset-bersama/hypoverum/alat/bentuk.py). Ujung tabung hilang. Bahan celana dibuat polos juga, sehingga pengaruh pola tinta perlu dinilai terpisah.
- **C ke D.** Lima penampang membedakan pangkal paha, paha bawah, lutut, betis dan ujung celana. Sepatu mengecil. Jahitan depan sedikit ke samping mengikuti arah hadap dan satu goresan melengkung menunjukkan tarikan di atas celah. Kuda-kuda masih lebar dibandingkan contoh berdiri santai.
- **D ke E.** Pangkal paha tetap di tempat. Lutut dan sepatu bergerak ke dalam. Ujung celana turun dan sedikit menyempit. Porsi sepatu mendekati acuan tanpa membuat badan lebih tinggi. E paling cocok untuk dilanjutkan sebagai contoh jas pendek saat berdiri tenang.

Angka pada [studi gaya tinta](gaya-tinta.md) yang menempatkan kaki di sekitar 20% tinggi tokoh masuk akal sebagai perkiraan bagian yang terlihat terpisah. Sendi paha berada lebih tinggi, di dalam pakaian. Sepatu sudah termasuk dalam ukuran dari celah ke lantai.

### Cara membuat ulang bentuk E

`T` adalah satuan tinggi model Blender. Sumbu x ke kanan layar, y menjauh dari kamera dan z ke atas. Gunakan profil yang dicerminkan untuk dua sisi. Nilai ini mencatat percobaan pada satu jas pendek.

| Penampang celana | Besar x dari tengah | y | z | Jari-jari x / y |
|---|---:|---:|---:|---:|
| Pangkal paha | 0,080 | 0 | 0,310 | 0,088 / 0,101 |
| Paha bawah | 0,0876 | −0,005 | 0,245 | 0,079 / 0,092 |
| Lutut | 0,094 | −0,010 | 0,162 | 0,068 / 0,078 |
| Betis | 0,094 | −0,0046 | 0,102 | 0,063 / 0,071 |
| Ujung celana | 0,094 | 0 | 0,034 | 0,053 / 0,062 |

1. Pertahankan bagian atas jas. Di bawah `z = 0,62`, tambahkan `0,140 × (0,62 − z) / 0,425` pada z. Ini juga memampatkan gambar kerah dan dasi pada percobaan. Untuk kostum akhir, beri kelim kendali sendiri agar panjang kerah bisa dipertahankan.
2. Buat volume panggul berpusat di x dan y nol. Penampang `(z, rx, ry)` dari atas ke bawah adalah `(0.396, .124, .104)`, `(.337, .153, .125)`, `(.295, .163, .134)`, `(.248, .134, .113)`, `(.227, .086, .077)` dan `(.217, .012, .012)`. Satukan dengan paha pada `k = 0,006 T` dan `voxel = 0,0026 T`. Pertahankan celah antarlutut dan pisahkan jas dari celana.
3. Pusat sepatu di `x = ±0,094` dan `y = −0,008`. Pakai penampang `(z, rx, ry)` sebesar `(.057, .039, .044)`, `(.035, .041, .050)`, `(.015, .039, .056)` dan `(0, .036, .055)` dengan `pangkat = 0,79`. Jaga sumbu ujung bawah vertikal agar seluruh sol rata saat menapak.
4. Tambahkan garis ritsleting pendek, lipatan panggul, garis setrika dan kelim setelah siluet terbaca. Ujung goresan kaki kiri dan kanan harus menempel ke kaki masing-masing. Satu ujung yang salah saja bisa membuat garis menyeberangi celah.

## Dari berdiri ke pose yang meyakinkan

Di [daftar pose](../../scripts/aset-bersama/hypoverum/alat/pose.py), hanya `gigil` memakai `rapat = 0,7`. Dua belas lainnya memakai 1. Pengali yang sama menggeser pangkal paha dan pergelangan sekaligus. Jarak antarpusat penampang bawah berubah dari 0,253 menjadi 0,177 T ketika tubuh merapat. Semua pusat penampang kaki tetap di y nol. Arah dada dapat memutar penampang, tetapi lutut tetap sejajar di kedalaman.

**Usulan kendali pertama** adalah memisahkan lebar panggul, arah tekuk tiap lutut dan letak tiap sepatu. Dua studi tambahan memakai pose tangan dan kamera yang berbeda dari seri A–E.

| Situasi | Tindakan yang bisa dicoba | Yang dilihat dari kamera |
|---|---|---|
| Menunjuk, studi `tumpu` | Condongkan dada ke kiri layar, dekatkan kaki kiri ke bawah badan, majukan lutut kanan dan tarik sepatunya sedikit ke belakang. | Telunjuk dan mata menuju sasaran yang sama. Satu kaki tampak lebih tegak, satu lagi lebih longgar. |
| Bersorak, studi `tekuk` | Turunkan panggul dan badan 0,052 T, buka lutut ke luar sekaligus ke depan, tahan sol. | Bentuk luar paha ikut melebar. Jika kedua betis ikut membulat seperti balon, kurangi lebar di bawah lutut. |
| Melangkah atau menyilang | Pada F18823 satu tungkai masih di depan yang lain. F18824 sudah memperlihatkan dua kaki sejajar dan tangan berpindah ke pinggang. | Saat menyilang, putuskan garis kaki yang di belakang di batas kaki depan. Jaga dua betis tetap terpisah di ruang 3D. Pertahankan pergantian pose yang tegas. |
| Duduk atau berlutut | Pada F65520, lihat tokoh berlutut di kanan. Pada F86400, lihat tokoh duduk di kiri. Tentukan dudukan atau titik kontak lutut lebih dahulu. | Paha yang menuju kamera memendek dalam proyeksi. Perlihatkan bidang atas lutut dan tekukan di belakangnya. |
| Jubah atau tunik | Ikuti tarikan kain di atas lutut pada F19800 dan arah kaki depan lewat kelim pada F70560. | Lipatan dan sepatu cukup untuk menunjukkan kaki mana yang maju. Celah antarpaha boleh tertutup seluruhnya. |

### Kontak dan gerak

Pada 13 pose kurir, permukaan celana dan sepatu berpotongan pada **26 dari 26 sambungan**. Namun titik terendah sol sekitar `−0,0084 T` dari bidang nol. [Pembentuk tabung](../../scripts/aset-bersama/hypoverum/alat/bentuk.py) memasang penampang tegak lurus lintasan. Pergeseran pusat menuju ujung sepatu ikut memiringkan sol. Pada E, `tumpu` dan `tekuk`, kedua sepatu masih menyentuh celana dan selisih tinggi sol terhadap nol di bawah `0,000001 T`. Hasil ini hanya menguji model diam.

Untuk adegan yang memperlihatkan perpindahan berat badan, coba urutan berikut.

1. Tempatkan tumit dan ujung sepatu di bidang lantai. Ketika telapak menumpu penuh, tahan keduanya dalam koordinat dunia. Saat tumit terangkat, pertahankan titik ujung sampai kaki lepas. Lihat [Daniel Holden tentang kontak kaki](https://theorangeduck.com/page/inverse-kinematics-foot-locking).
2. Geser panggul ke sisi penopang dan imbangi dengan dada. Pakai tahap kontak, turun, lewat dan naik hanya jika langkah memang diperlihatkan. [Jason Martinsen menunjukkan peran panggul dalam langkah](https://www.animationmentor.com/blog/tutorial-animating-human-walk-cycle/).
3. Jika banyak pose harus memakai panjang paha dan betis yang sama, gunakan [kinematika balik dua ruas](https://theorangeduck.com/page/simple-two-joint). Dengan panjang ruas `a` dan `b`, jarak panggul ke pergelangan `d` berada di antara `|a − b|` dan `a + b`. Sisakan sedikit ruang dari kedua batas, tentukan arah tekuk lutut, lalu pindahkan panggul jika sasaran terlalu jauh. Ketiga studi pose masih diatur dengan tangan.
4. `tokoh.py` mengekspor proyeksi titik nol sebagai `kaki`. Tambahkan patokan tumit dan ujung tiap sepatu melalui `t.titik`. [Rias](../../scripts/aset-bersama/hypoverum/alat/rias.py) sudah mengoreksi titik saat memangkas gambar. Di [panggung](../../scripts/aset-bersama/hypoverum/src/panggung.rs), bandingkan patokan dengan proyeksi titik lantai yang sama saat kamera bergerak. Bayangan mengikuti kaki penopang.

Contoh lokal `pelatih` di `projects/sepatu-sekilo/gambar/adegan.py` sudah menyatukan kedua paha dengan volume panggul saat menendang. Ujung tungkai depan mengikuti koordinat sepatu, sedangkan ujung lainnya ditentukan terpisah. Untuk pose berulang, ambil kedua pergelangan dari sepatu masing-masing agar perubahan sudut sepatu ikut memindahkan sambungan.

## Baju, bahu dan tangan

**Pisahkan potongan pakaian dari warna.** Dua jas pada F96480 masih dapat dibedakan melalui belahan rambut, arah badan dan tepi bawah jas meski paletnya mirip. Coba sembunyikan warna dan detail dalam. Tokoh idealnya tetap dapat dikenali dari bentuk kepala, arah bahu, lebar pinggang dan panjang kelim.

| Potongan | Bentuk luar | Petunjuk di dalam siluet |
|---|---|---|
| Jas pendek | Bahu turun lembut, kelim mengikuti perut, paha terlihat di bawahnya. | Kerah mengarah ke kancing. Belahan bawah sedikit membuka saat berat berpindah. |
| Seragam dengan sabuk | Pinggang menyempit di sabuk, tepi baju kembali melebar di bawahnya. | Satu tarikan diagonal menuju sabuk pada sisi yang tertarik. Pertahankan bentuk saku. |
| Jas lab atau jubah panjang | Kain melewati pangkal paha, sisi yang terangkat mengikuti lutut. | Lipatan panjang dari titik gantung. Sisakan ruang untuk garis tangan dan properti. |

[Pola celana](../../scripts/aset-bersama/hypoverum/alat/kain.py) saat ini menempatkan kerut pada koordinat tekstur tetap. Untuk lutut tertekuk, gunakan prinsip `lipat_siku`. Hitung sisi dalam tekukan dari tiga titik, letakkan satu atau dua goresan pendek di sisi tertekan dan biarkan sisi luar lebih mulus. Kain tebal menahan bentuk lebih besar. Kain tipis mengikuti tarikan lebih dekat. [Contoh lipatan berdasarkan bahan dan tegangan](https://www.clipstudio.net/how-to-draw/archives/157926).

**Pertahankan sambungan bahu yang sudah ada.** Saat `silang` aktif, fungsi `sambung` memperkecil pelembutan di luar bahu. Permukaan yang benar-benar berpotongan masih bisa menyatu. Pada celana, batasi penyatuan ke pangkal paha jika lutut bisa bersilangan. Untuk lengan yang melewati dada, sisakan batas siku atau bayangan jatuh yang menunjukkan bagian depan. Beri garis terluar bobot terbesar dan runcingkan ujung lipatan. [Materi Arc System Works tentang pengendalian garis](https://www.docswell.com/s/ASW_Academy/5LVY67-GG-Toonline-Eng) membahas cara memisahkan kendali kontur dan garis dalam.

Pada baju kurir bawaan, semua rusuk yang diperiksa memiliki dua sisi. Nilai Euler `V − E + F` adalah 2 pada tujuh pose, 0 pada `hai`, `samping`, `gugup` dan −2 pada `lemas`, `bisik`, `periksa`. Nilai selain 2 menandai bentuk yang perlu dilihat lagi. Lingkar tertutup dari lengan ke badan juga bisa mengubahnya. Angka ini tidak membuktikan bahu berlubang. Baju studi `tumpu` masih memberi peringatan −4. Tinjau terutama ketiak dan tangan di pinggang sebelum memakai pose itu.

Untuk tangan yang memegang benda, tempatkan benda dahulu. `pegang` sudah bisa menurunkan posisi pergelangan dari sumbu benda. Periksa apakah telapak masuk ke manset, ibu jari menutup sisi depan benda, bagian gagang yang tertutup kepalan hilang, dan telunjuk tidak bertemu kontur pipi. Ulangi dari kamera akhir setelah mengubah lebar badan.

## Wajah dan rambut perlu diuji bersama

Pertahankan [kepala putih](../../scripts/aset-bersama/hypoverum/alat/kepala.py) dengan pipi sedikit berbeda dan dagu pendek bergeser. Untuk membedakan tokoh, mulai dari belahan, tinggi dahi, massa rambut samping dan bentuk tengkuk. Pada gambar kecil, `klimis` dan `sisir` dalam percobaan ini masih mudah tertukar. Jika dua tokoh itu harus muncul bersamaan, naikkan jambul satu tokoh atau buka salah satu pelipisnya. Uji lagi dengan warna rambut yang sama.

Saat kepala menoleh, tandai garis tengah dahi, titik di antara mata dan ujung dagu. Beri ruang lebih sempit pada pipi yang menjauh. Sesuaikan lebar mata jauh dan arah ujung mulut terhadap garis tengah itu. Menggeser seluruh raut cocok untuk koreksi kecil pada kepala yang sama. Sudut tiga perempat memerlukan pemeriksaan bentuk mata, pipi dan garis rambut dari kamera baru.

### Percobaan lima gaya rambut dan enam raut

Pada kepala yang sama, saya menyilangkan `klimis`, `sisir`, `ombak`, `panjang` dan `sanggul` dari [pustaka rambut](../../scripts/aset-bersama/hypoverum/alat/kostum.py) dengan enam [raut tetap](../../scripts/aset-bersama/hypoverum/alat/wajah.py). Setelan awal disamakan untuk menguji batas ruang wajah. Saya hitung berapa banyak tinta raut, termasuk isi mulut, yang melewati bidang muka.

| Raut | Rambut dengan lebih dari 1% tinta keluar, awal → uji | Setelan uji `(gx, gy, k)` | Apa yang diperiksa |
|---|---:|---|---|
| Datar | 0 → 0 | `(0, .08, .90)` | Jarak mata ke dagu |
| Bicara | 0 → 0 | `(0, .08, .90)` | Bibir bawah dan bayangan dagu |
| Curiga | 1 → 0 | `(−.10, .08, .90)` | Ekor mata di sisi rambut panjang |
| Angkuh | 5 → 1 | `(−.14, .24, .86)` | Busur alis terhadap poni |
| Senyum | 0 → 0 | `(−.10, .08, .90)` | Ujung goresan pipi kanan |
| Girang | 5 → 0 | `(−.16, .04, .90)` | Pipi, sudut mulut dan dagu |

Setelah posisi dan skala disesuaikan per raut, jumlah kombinasi yang melewati ambang turun **dari 11 menjadi 1 dari total 30**. Dengan ambang seketat satu piksel, hasilnya 15 menjadi 2. Percobaan ini memakai satu kepala tanpa kumis dan satu sudut kamera. Angka itu tidak mengukur frekuensi kesalahan di video atau seberapa lucu ekspresinya.

- Pada rambut panjang dan raut girang, luas yang keluar turun dari 1.264 dari 9.699 piksel menjadi nol dari 9.706. Lebar tawa dapat dipertahankan.
- Pada rambut bergelombang dan raut angkuh, alis kanan masih masuk poni. Luas yang keluar turun dari 315/954 menjadi 133/876 piksel. Saat arah kepala didongakkan sekitar 12°, kedua alis terlihat dan hasilnya 0/872. Raut girang dengan rambut yang sama turun dari 7/9.706 menjadi 0/9.708 setelah mendongak.
- Mendongak cocok untuk kesan angkuh. Jika tokoh harus tetap menatap ke bawah, ubah lengkung poni atau turunkan satu alis. Menutup garis alis dengan masker saja dapat menghilangkan maksud ekspresi.

### Membuat raut terasa hidup

Pada F39142 ke F39143, satu mata menyipit dan mulut membuka, sementara mata sebelah serta dua gurat dahi bertahan. Pada [F1269 sampai F1274](bedah-akting.md), bentuk mata dan alis berganti lebih dahulu, kemudian alis turun. Perubahan kecil yang waktunya berbeda membuat penonton bisa mengikuti pikiran tokoh. [Dana Boadway-Masson membahas kaitan antara pemicu, arah pandang dan perubahan ekspresi](https://www.animationmentor.com/blog/facial-animation-101/).

| Maksud | Bagian yang memulai | Bagian yang menyusul atau bertahan |
|---|---|---|
| Curiga pada orang di sebelah | Pupil menuju sasaran, satu kelopak menekan. | Kepala tertinggal, satu alis naik, mulut tetap kecil. |
| Menahan marah | Kedua pangkal alis turun, mata tetap mengunci lawan. | Rahang tertahan sebelum satu suku kata ditekankan. Kaki penopang tetap. |
| Lega | Tekanan kelopak mengendur. | Bahu turun, mulut menyusul, kepala tidak harus berganti sudut. |
| Senyum menjadi tertawa | Satu mata menyipit dan sudut bibir melebar. | Mulut membuka mengikuti aksen suara. Ikuti [pengukuran tawa](hasil-wajah.md) saat menentukan puncak dan jeda. |

`WAJAH` memberi gambar tetap. Untuk `AKTING`, [Mimik](../../scripts/aset-bersama/hypoverum/src/wajah/mod.rs) menyediakan sembilan raut, bukaan rahang, alis, tekanan, kedipan dan saluran lain. [Penggambar raut](../../scripts/aset-bersama/hypoverum/src/wajah/gambar.rs) mengaitkan lirikan pupil dengan `Murka`. Periksa dukungan setiap raut sebelum mengandalkan satu saluran. Uji wajah bergerak pada bukaan minimum dan maksimum serta ketika berkedip. Detail kecil berubah bertahap saat lebar kepala bergerak dari 70 ke 153 satuan kanvas. Setelan tabel hanya diuji pada `WAJAH`.

Untuk rambut, buat bentuk besar dulu, lalu arahkan dua atau tiga kelompok helai mengikuti belahan. Akhiri dengan kilat di sisi terang. Prinsip mengatur massa besar sebelum detail juga dipakai dalam [penelitian Avneet Kaur dan Maryann Simmons](https://www.disneyanimation.com/publications/hierarchical-workflow-for-art-directed-hair-animation/). Uji poni dengan alis paling tinggi, rambut samping dengan senyum terlebar, sanggul dengan kepala mendongak, dan ujung rambut panjang dengan bahu terangkat. Jika tangan menutup pipi, susun lapisan depan setelah tinta wajah supaya mata tidak tergambar di atas jari.

## Hasil penerapan

Pada [contoh tumpuan](../../scripts/aset-bersama/hypoverum/contoh/tumpuan.py), kamera kurir `periksa` menghasilkan gambar 1000 × 1220 sebelum pemangkasan. Gunakan ambang alfa yang sama dengan percobaan A–E. Cari celah di kolom 460–500. Ambil batas atas celana di x480 saat kanal biru melebihi hijau lebih dari 12 tingkat. Ambil awal sepatu kiri di x380 saat merah melebihi biru lebih dari 20 tingkat. Ukur pusat sepatu di y1162.

- **Pakaian dan kaki.** Dari tinggi 1036 piksel, bidang celana utuh mengisi 99 piksel (9,6%). Bagian dari celah sampai lantai mengisi 20,8%, tinggi sepatu 4,3% dan jarak pusat sepatu 18,2%. Untuk jas lab dan jubah, [uji Blender](../../scripts/aset-bersama/hypoverum/tests/uji_blender.py) memeriksa perpotongan kaki dengan sisi kain di atas kelim. Kain boleh menutup celah sepenuhnya.
- **Tumpuan.** Pada `tumpu`, `langkah` dan `menapak`, posisi tumit kiri relatif terhadap proyeksi titik nol bertahan di (−98,17, −7,47) px dan ujungnya di (−88,22, 10,37) px. Sol kanan berada pada ketinggian 0, 0,065 dan 0 T. Pengujian ini mencakup satu langkah dengan kamera tetap. Patokan Rust digunakan setelah tepi PNG dipangkas.
- **Wajah.** [Pengukuran otomatis](ukur-karakter/penerapan-raut.csv) mencakup semua 26 raut tetap pada lima gaya rambut kurir `periksa` serta lima pasangan kostum dan pose pada contoh tumpuan. Gunakan kedua gambar raut pada pusat dan skala yang sama. Ukur gabungan tintanya sebelum pewarnaan dengan batas empat arah yang dijelaskan di bawah. Pertahankan kumis sesuai kostum. Kolom skala membandingkan ukuran raut akhir dengan jari-jari kepala. Pada 260 kombinasi ini, tidak ada piksel tinta beralfa ≥128 di luar bidang wajah. Ukuran ini menguji letak tinta. Keterbacaan emosi, arah tatapan dan tumpang tindih kumis dengan mulut tetap perlu dinilai dari gambar.

## Pengujian lanjutan

1. **Jas pendek dan panggul.** Mulai dari E. Bandingkan depan, tiga perempat dan samping pada badan ramping dan lebar. Periksa kelim, lipatan siku, pangkal paha dan telapak pada ukuran tayang. Lanjutkan ke seragam dan jubah dengan potongan masing-masing.
2. **Tumpuan.** Ulangi langkah dari sisi sebaliknya saat kamera bergerak. Periksa panjang ruas dan arah lutut saat saling menutup.
3. **Akting.** Uji raut ketika tangan menutupi sebagian wajah. Tampilkan gambar kecil tanpa dialog kepada penilai. Minta mereka menunjuk arah pandang, kaki penopang dan emosi yang terlihat. Pisahkan jawaban penilai dari hitungan piksel.

## Catatan pengukuran

- **Bahan.** Pustaka lokal pada `68b98c06`. [Video utama dan sidik berkas](ukur-akting/README.md) berukuran 1280 × 640, 60 fps, mulai F0. Saya meninjau 139 cuplikan berselang 720 frame, lalu memilih gambar dengan kelim, dua kaki yang tidak menyilang dan alas sepatu yang terlihat. Sembilan contoh berasal dari F18000, F38160, F38880, F48960, F92160 dan F96480. Beberapa tokoh berbagi kamera dan adegan.
- **Koordinat.** Dalam [tabel proporsi](ukur-karakter/proporsi.csv), kiri mengikuti layar dan y bertambah ke bawah. `H = y_dasar − y_puncak`, dari rambut atau topi sampai satu piksel setelah sol terendah, tanpa bayangan. `y_kelim` mengikuti tepi bawah depan dekat percabangan. `y_celah` adalah awal latar di antara kaki yang tersambung ke lantai. Abaikan jahitan dan lubang terisolasi. Tinggi celana utuh adalah `y_celah − y_kelim`. Ukur sepatu kiri dari tepi celana sampai akhir sol, dan jarak mendatar antara perkiraan pusat dua sepatu. Bagi setiap ukuran dengan H sebelum mengambil median.
- **Ketelitian.** Titik video dipilih manual dengan ketidakpastian beberapa piksel. Rentang acuan masing-masing 3,7–13,1%, 17,9–24,3%, 2,4–6,2% dan 14,6–21,1% menurut urutan kolom tabel. Jika satu frame dikeluarkan bergantian, median celana utuh berkisar 8,7–9,5%. Angka hanya menggambarkan sampel berdiri ini.
- **Katalog dan model.** `projects/aset-bersama/hypoverum/kostum.png` berukuran 3720 × 620. Sampel adalah `perwira`, `ilmuwan`, `kurir` dan `kepala`. Pisahkan latar jika selisih terbesar terhadap RGB (138, 154, 144) melebihi 28. Pada A–E, Blender 5.2.6 LTS, EEVEE, kamera `(3.2, .52, 0, 1000, (−.36, .36, −.06, 1.06))`, kurir `periksa`, raut `curiga`. Pada PNG mentah 720 × 1120 gunakan alfa ≥128. Cari piksel terisi terakhir per kolom x340–380, ambil y terkecil lalu tambah satu. Periksa batas warna secara visual. [Tabel sambungan](ukur-karakter/sambungan.csv) memakai perpotongan segitiga permukaan asli tanpa lapisan kontur.
- **Wajah.** Kamera sama dengan batas `(−.23, .23, .63, 1.12)`, gambar 460 × 490, jari-jari kepala 115,56 px, warna netral, variasi 0. Awal `(0, .08, .90)`. Ikuti `rias.py` untuk jarak ini, yaitu `k × 1,22`, geser `(gx − .066, gy − .022)` dalam radius kepala mengikuti rotasinya dan ketebalan 1,30. Untuk uji dongak, ganti arah muka dan atas dengan `((0, −1, .22), (.016, .22, 1))`. Hanya dua kombinasi bergelombang yang diuji ulang. Sel kosong di [tabel raut](ukur-karakter/raut.csv) berarti belum diuji.
- **Batas pengukuran tinta.** Pada gambar sebelum dirias, ambil wilayah tersambung empat arah yang memuat pusat kepala, alfa ≥240 dan ketiga kanal warna ≥145. Hitung piksel tinta Skia dengan alfa ≥128 yang jatuh di luar wilayah tersebut. Ambang 130 memberi hitungan kasus yang sama. Pada 160, sebagian bayangan dagu dikeluarkan dan hasil di atas 1% menjadi 11 → 6. Untuk kostum terang atau kepala yang tertutup sebagian, gunakan masker khusus dari model lalu periksa gambar secara langsung.
