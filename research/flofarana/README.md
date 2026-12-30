# Riset penyuntingan Flofarana

[Profil Flofarana](../../.agents/skills/flofarana/SKILL.md) dan [panduan produksi](../../.agents/skills/flofarana/references/panduan.md) menjelaskan cara membuat video. Tabel berikut membagi 26 video acuan menurut bagian yang diukur. Kutipan narasi membantu mengenali adegan. Laporan ini tidak memeriksa kebenaran klaim narator.

| Yang diteliti | Bahan | Laporan |
| --- | --- | --- |
| Pose, tatapan, dan urutan lapisan | [20 cuplikan](data/animasi.csv) dari [4 video animasi](data/animasi-sumber.csv) | [Gerak dan tatapan](animasi.md) |
| Pergantian aksi, caption, dan bunyi | [11 video dengan caption berkotak](#sebelas-video-dengan-caption-berkotak) dan [4 video dengan caption bergaris tepi](#empat-video-dengan-caption-bergaris-tepi) | [Pengukuran penyuntingan](pengukuran.md) |
| Durasi adegan dan posisi teks | [7 video tambahan](data/ringkas-sumber.csv) | [Pengukuran ringkas](tujuh-video.md) |
| Ruang, cahaya, dan hubungan narasi dengan kamera | 4 video pendek bertinta di luar 26 video itu | [Analisis ruang dan kamera](../hypoverum/empat-short.md) |

[Uji suara Laron](../audio/desain-suara.md#uji-sistem-produksi) mengukur jarak narasi terhadap musik, waktu ketukan dan pengaruh letupan suara pada campuran lokal.

[Uji sambungan tubuh](sambungan.md) memakai sepuluh pose Blender yang dibuat untuk [Durian di Hotel](../../.agents/skills/flofarana/references/contoh.md). Contoh ini memakai potongan narasi dari salah satu acuan animasi.

## Pemeriksaan ulang

[Skrip pemeriksaan](../../.agents/skills/flofarana/scripts/cek_referensi.py) memerlukan Python 3.11 atau lebih baru. Perintah berikut dijalankan dari akar repositori. Tanpa berkas video, skrip memeriksa hubungan antartabel, batas waktu cuplikan, dan median hasil uji huruf.

```sh
python3 .agents/skills/flofarana/scripts/cek_referensi.py
```

Untuk memeriksa media, penyunting memilih perintah sesuai kelompok sumber. Skrip mencari `*.mp4` di folder yang dipilih tanpa menelusuri subfolder. Nama berkas bebas karena skrip mencocokkan ukuran dan SHA-256.

```sh
python3 .agents/skills/flofarana/scripts/cek_referensi.py --animasi /lokasi/empat-video-animasi
python3 .agents/skills/flofarana/scripts/cek_referensi.py --media /lokasi/video-utama-dan-ringkas
```

| Opsi | Alat | Cakupan |
| --- | --- | --- |
| `--animasi` | FFprobe | Identitas, jumlah frame, dan waktu tayang tiap frame pada empat acuan animasi. |
| `--media` | NumPy, SciPy, FFmpeg, dan FFprobe | Identitas [11 video utama](data/sumber.csv) dan [7 video tambahan](data/ringkas-sumber.csv). Untuk 11 video utama, skrip juga memeriksa waktu tayang, kenyaringan, batas frasa, puncak pada 129 rentang dengar, dan kemiripan 30 pasangan bunyi. |

Keempat video dengan caption bergaris tepi memiliki [pemutar dan catatan tersendiri](#cara-memeriksa). Skrip tidak memeriksa kelompok ini. Penilaian pose, ejaan, dan hubungan antaradegan tetap memerlukan pemeriksaan gambar.

## Sebelas video dengan caption berkotak

Pada 122 dari 222 pergantian aksi setelah pembuka, caption sebelumnya masih tampil. Di [Korea Utara](korea.md), misalnya, penjepit turun di depan grafik ketika kata "caranya" masih terlihat.

Pada sebelas video ini, kalimat penutup selesai sebelum video berakhir. Pada empat video dengan caption bergaris tepi, kalimat terakhir berlanjut ke pembuka.

Sebelas video ini mencakup 22.726 frame atau 550,123 detik gambar, 541 caption, 233 bagian aksi, dan 129 catatan dengar. Setiap laporan memuat urutan adegan dan waktu tiap bunyi.

| Laporan | fps | Frame | Detik | Caption | Median detik per caption | Aksi | Audio | LUFS | dBTP |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| [COVID](covid.md) | 60 | 3878 | 64,633 | 47 | 1,267 | 23 | 14 | −18,17 | −5,56 |
| [Dinosaurus](dino.md) | 30 | 1543 | 51,433 | 49 | 0,900 | 23 | 9 | −17,72 | −5,68 |
| [Korea Utara](korea.md) | 30 | 1492 | 49,733 | 51 | 0,967 | 23 | 10 | −17,84 | −5,76 |
| [Operasi](operasi.md) | 30 | 1450 | 48,333 | 44 | 1,050 | 23 | 11 | −18,25 | 0,05 |
| [Pulau](pulau.md) | 30 | 1439 | 47,967 | 52 | 0,967 | 21 | 12 | −17,87 | 0,10 |
| [Lebah](lebah.md) | 59,94 | 2561 | 42,726 | 53 | 0,784 | 16 | 11 | −18,76 | −5,49 |
| [Amazon](amazon.md) | 30 | 1451 | 48,367 | 49 | 0,967 | 24 | 12 | −18,35 | −2,45 |
| [Bakteri](bakteri.md) | 30 | 1456 | 48,533 | 51 | 0,933 | 21 | 11 | −17,49 | −5,26 |
| [Granat](granat.md) | 59,94 | 2828 | 47,180 | 54 | 0,809 | 18 | 12 | −17,32 | −5,79 |
| [Puasa](puasa.md) | 60 | 3183 | 53,050 | 45 | 1,183 | 19 | 14 | −19,32 | −6,11 |
| [Laut](laut.md) | 30 | 1445 | 48,167 | 46 | 1,083 | 22 | 13 | −17,91 | −4,58 |

### Kapan gambar dan caption berganti

Hitungan dimulai setelah pembuka. "Bersamaan" berarti aksi dan caption dimulai pada frame yang sama. "Berlanjut" berarti caption sudah terlihat pada frame sebelumnya. Kolom terakhir hanya menghitung aksi yang dimulai setidaknya 0,1 detik setelah caption muncul dan 0,1 detik sebelum caption hilang.

| Video | Awal aksi | Bersamaan | Berlanjut | Tanpa caption | Berlanjut dengan jarak minimal 0,1 detik |
| --- | ---: | ---: | ---: | ---: | ---: |
| COVID | 22 | 18 | 2 | 2 | 0 |
| Dinosaurus | 22 | 8 | 14 | 0 | 7 |
| Korea Utara | 22 | 4 | 18 | 0 | 9 |
| Operasi | 22 | 4 | 18 | 0 | 14 |
| Pulau | 20 | 6 | 14 | 0 | 11 |
| Lebah | 15 | 14 | 1 | 0 | 1 |
| Amazon | 23 | 6 | 17 | 0 | 13 |
| Bakteri | 20 | 5 | 15 | 0 | 10 |
| Granat | 17 | 14 | 3 | 0 | 1 |
| Puasa | 18 | 15 | 3 | 0 | 0 |
| Laut | 21 | 4 | 17 | 0 | 9 |
| **Jumlah** | **222** | **98** | **122** | **2** | **75** |

Di Operasi, gambar beralih ke tripod pada F42. Caption pertama masih tampak sampai F44. Pada F287, kamera bergerak ketika caption kedelapan masih punya 41 frame tayang. Sebaliknya, di Lebah 14 dari 15 pergantian bagian bertepatan dengan frasa baru. Satu bagian Lebah bisa memuat beberapa gerak kecil. Angka ini bergantung pada pembagian aksi dan tidak menghitung semua potongan gambar.

## Cara membaca sebelas analisis

Di [Operasi](operasi.md), kamera mendekati perekam pada F1042 lalu menjauh pada F1083. Dua baris berkode `operasi` di [catatan dengar](data/bunyi.csv) memuat cuplikan pendek mulai detik 34,42 dan cuplikan panjang mulai detik 35,64. Kolom `selisih_ms` membandingkan waktu puncak bunyi dengan frame acuan. Nilai negatif berarti puncak mendahului frame tersebut.

### Sumber dan waktu

[Daftar sumber](data/sumber.csv) memuat judul video, ID, ukuran berkas, SHA-256, durasi setiap trek, dan hasil pengukuran FFmpeg 7.1.6. Semua berkas memakai H.264 1080 × 1920 dan AAC stereo 44.100 Hz. FFprobe membaca waktu tayang seluruh frame. Hasil pembagian nomor frame dengan laju sumber berselisih kurang dari satu mikrodetik dari waktu tayang terukur. Lebah dan Granat memakai tepat 60000/1001 fps. Pembulatan 59,94 hanya berlaku di tabel ringkas.

Nomor frame dan indeks sampel audio dimulai dari nol. Rentang di laporan mencakup kedua ujung. Di tabel CSV, batas akhir berada sesudah frame atau sampel terakhir yang termasuk. Kolom detik memakai titik desimal. Durasi gambar berasal dari jumlah frame dibagi laju. Audio berakhir sekitar 47 sampai 92 milidetik sesudah gambar. Pengukuran kenyaringan mencakup seluruh audio.

### Gambar, gerak, dan teks

Pengukuran otomatis mencakup semua frame. Lembar kontak memperlihatkan urutan gambar, pergantian caption, dan perubahan besar antargambar. Pemeriksaan per frame mencakup aksi terpilih, huruf, dan angka pada resolusi asli. Saat gerak berubah perlahan, batasnya merupakan taksiran.

| Berkas | Isi |
| --- | --- |
| [Frame](data/frame.csv) | Kode video dan nomor frame menunjukkan satu gambar. Kolom `aksi_id` dan `caption_id` merujuk ke tabel adegan dan frasa untuk video itu. Nilai `caption_id` nol berarti teks utama tidak tampil. |
| [Adegan](data/adegan.csv) | Satu baris mengikuti satu bagian aksi. Satu bagian bisa mencakup beberapa potongan, misalnya montase berita. Perubahan lokasi, tujuan gerak atau pusat perhatian menjadi dasar pemisahan. |
| [Frasa](data/frasa.csv) | Satu baris per caption utama. Teks mengikuti ejaan layar, termasuk salah ketik. Jumlah kata mengikuti spasi. Garis dasar merupakan taksiran. |
| [Label](data/label.csv) | Sembilan belas contoh kotak merah. Koordinat menyatakan pojok kiri atas pada 1080 × 1920. Kotak bertingkat diukur bersama. |

Pada gambar 144 × 256, MAD mengukur rata-rata selisih absolut kanal RGB terhadap frame sebelumnya. Kilatan dan gerak cepat bisa menghasilkan MAD tinggi. Y05, Y50, dan Y95 adalah persentil luma pada skala 0 sampai 255. Rumus lumanya `0,2126 R + 0,7152 G + 0,0722 B`. Kolom `S_persen` berisi rata-rata saturasi HSV. Sampel warna diambil setiap dua piksel pada kedua sumbu. Tabel adegan memakai median nilai per frame.

Lebar bidang merah pada gambar 144 × 256 menunjukkan perubahan ukuran label. Untuk garis putih di [Amazon](amazon.md), pengukuran memakai gambar asli 1080 × 1920 pada F65 sampai F114 dan F144 sampai F151. Sampel diambil setiap dua baris. Sebuah kolom termasuk garis jika lebih dari 84 persen sampelnya memiliki luma di atas 214 pada skala video. Pusat garis berada di tengah antara tepi kiri kolom pertama dan tepi kanan kolom terakhir. Jika garis keluar layar, hanya bagian yang terlihat yang terukur.

Deteksi caption mengikuti perubahan bentuk huruf terang di dekat bidang hitam. Di COVID, Amazon, dan Bakteri, sebagian caption bergeser ke bawah. Di Amazon pada F1255 sampai F1257, label kecil di dekat teks memicu deteksi meski caption tetap sama. Hitungan caption utama mengecualikan balon ucapan, tombol ajakan, label merah, dan tulisan bawaan klip.

Uji batas waktu membandingkan bidang huruf setiap frame dengan bidang yang sama di tengah frasa pada gambar 540 × 960. Piksel bernilai di atas 170 tergolong terang. Skor adalah jumlah piksel yang berubah kategori dibagi jumlah piksel terang di frame tengah. Pada sebelas sumber, skor tertinggi di dalam frasa mencapai 0,0323 dan skor terendah tepat di luarnya 0,5893. Skrip memakai ambang 0,1 dan 0,4 untuk membedakan kedua kelompok.

### Uji bentuk huruf

[Tabel huruf](data/huruf.csv) memuat 3.246 perbandingan. Setiap pasangan `video` dan `id` di [tabel frasa](data/frasa.csv) memiliki enam hasil render. Kolom `sampel_F` menunjuk frame tengah frasa.

1. Pada gambar sumber beresolusi asli, kotak ukur mengelilingi inti huruf terang di atas kotak hitam. Pengukuran mengecualikan latar di luar kotak. Batas terangnya Y ≥ 171 pada rentang video.
2. fframes merender setiap frasa pada kanvas hitam 1080 × 200 dengan Arial Bold dan Inter 24pt Bold. Keduanya berbobot 700. Setiap fon diuji pada 52, 53, dan 54 px. Pusat teks berada di x = 540, garis dasar di y = 112, dan jarak antarhuruf mengikuti setelan bawaan fon. Pada hasil render dengan rentang penuh, piksel di atas 180 tergolong terang.
3. Pengukuran lebar mengikuti piksel inti huruf setelah rasterisasi. Bidang pembanding pada gambar sumber mencakup tambahan enam piksel di setiap sisi. Pengujian menyelaraskan titik tengah horizontal dan tepi atas kedua bidang, lalu menggesernya dari −2 sampai +2 piksel di kedua sumbu. Kolom `dx` dan `dy` mencatat posisi dengan skor tertinggi. Nilai positif berarti ke kanan atau ke bawah.
4. Skor IoU membagi jumlah piksel terang yang berimpit dengan jumlah piksel yang terang pada salah satu atau kedua gambar. [Hasil uji](pengukuran.md#uji-bentuk-huruf) memakai median tiap kombinasi fon dan ukuran. Setiap frasa mendapat bobot yang sama.

### Audio

Semua rekaman didengarkan sampai akhir. Pemisahan kanal dipakai untuk meninjau ulang bunyi yang tertutup suara narator. [Catatan dengar](data/bunyi.csv) memuat 34 rentang A dan 95 rentang B. A menandai bunyi yang jelas atau berulang. B menandai perkiraan saat beberapa suara bercampur. Rentang tersebut termasuk konteks sekitar aksi. Jumlahnya tidak menyatakan banyaknya berkas efek, lagu atau jalur rekaman.

M adalah setengah jumlah kanal kiri dan kanan. S adalah setengah selisih kedua kanal. H memakai M setelah filter lolos tinggi Butterworth orde tiga pada 2,6 kHz. Puncak di tabel bunyi memakai RMS tertinggi pada jendela geser 10 milidetik dalam pita yang dipilih. Waktu puncak menunjuk tengah jendela. Ucapan bisa memengaruhi nilai ini. Waktu tersebut berbeda dari awal bunyi. Di tabel frame, angka pada nama pita adalah batas frekuensi dalam Hz. RMS dihitung pada batas waktu tiap frame yang dibulatkan ke sampel terdekat. Batas bawah pelaporan adalah −120 dBFS.

[Pengulangan bunyi](data/ulang.csv) berisi 30 pasangan dari pencarian cuplikan yang sejajar pada kanal S atau H. Kolom `panjang_sampel` menentukan jumlah sampel yang diambil mulai dari `sampel_a` dan `sampel_b`. Skor kemiripan adalah hasil kali titik kedua vektor setelah masing-masing dibagi dengan norma Euklidesnya. Beberapa baris menguji sisi berbeda dari kejadian yang sama. Angka mendekati 1 mendukung kemiripan bunyi. Pasangan lemah atau saling tumpang tindih tidak cukup untuk mengenali aset.

FFmpeg `loudnorm` memberi nilai masukan LUFS, puncak sejati, dan rentang kenyaringan. Persentase frame dengan S di atas −65 dBFS membantu memilih bagian untuk didengar ulang. Musik dan efek di tengah dapat hilang pada S. Volume jalur asli dan otomasi penurunan musik tidak dapat ditentukan dari campuran akhir.

## Empat video dengan caption bergaris tepi

Pemutar lokal `bedah-flofarana.html` mencakup Kasir, Talenan, Permen, dan Nasgor. Pemutar dan subtitel SRT tersimpan terpisah dari repositori.

Di Nasgor, bagian "Pop koloni 1" memuat tiga aksen pada F794, F804, dan F815. "Plup celah" pada Talenan F221 memberi contoh bunyi sejenis. Di Nasgor, bunyi "Hembusan berat" berulang setelah 355 frame. Mode "Selisih L−R" mengurangi suara tengah agar aksennya lebih mudah didengar. Keseimbangan suara dinilai dari campuran asli.

### Temuan utama

Di keempat video, kalimat penutup berlanjut ke pembuka. Di tengah, aksi sering berlanjut melintasi beberapa caption. Dari 170 caption, 128 berisi dua atau tiga kata. Pada Kasir F516 sampai 526, objek berwarna kembali sebelum latarnya. Pada Permen F170 sampai 209, label pertama tetap terbaca ketika label kedua menyusul. Pada Talenan F851 sampai 918, jalur caption turun agar dua usia dan ekspresi bisa dibaca bersama.

| Catatan per video | Frame | Detik gambar | Caption | Aksi | Frasa musik | Anotasi efek |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| [Kasir Jepang](kasir.md) | 1.147 | 38,233 | 43 | 40 | 8 | 33 |
| [Talenan](talenan.md) | 1.157 | 38,567 | 45 | 36 | 8 | 41 |
| [Permen merah](permen.md) | 1.124 | 37,467 | 43 | 37 | 9 | 37 |
| [Nasi goreng](nasgor.md) | 973 | 32,433 | 39 | 31 | 9 | 38 |
| **Total** | **4.401** | **146,700** | **170** | **144** | **34** | **149** |

Setiap laporan mencantumkan judul, ID video, dan SHA-256 berkas sumber.

### Cara memeriksa

Berkas HTML memuat empat pratinjau H.264 berukuran 720 × 1280 dengan audio AAC. Pemutar bisa dibuka langsung di peramban yang mendukung kedua format itu tanpa perlu server atau koneksi internet.

| Kontrol | Fungsi |
| --- | --- |
| Spasi atau tombol putar | Memulai atau menjeda video. |
| Panah kiri dan kanan | Berpindah satu frame. Jika Shift ditekan, pemutar berpindah sepuluh frame. Langkah satu frame membantu memeriksa gerak yang terlewat saat video diputar cepat. |
| Klik pada gelombang | Berpindah ke waktu yang dipilih. Garis oranye menandai posisi pemutar. |
| Blok atau baris daftar | Memilih cuplikan. Tombol `+` memperbesar tampilan. "Ulang pilihan" menyertakan lima frame sebelum dan sesudah cuplikan jika tersedia. |
| B/C | Menampilkan atau menyembunyikan efek yang sulit dikenali. Semua frasa musik tetap terlihat. |

Garis putus-putus menandai perkiraan ketukan. Titik emas menunjukkan puncak nada lokal pada selisih stereo. Letak vertikalnya menunjukkan frekuensi.

| Kelas | Anotasi | Dasar pengelompokan |
| --- | ---: | --- |
| A | 76 | Bunyi terdengar jelas, polanya berulang, atau sinyalnya menonjol. |
| B | 68 | Bunyi bercampur dengan musik atau narasi. Perkiraan mengikuti apa yang terdengar, aksi di layar, dan energi sinyal. |
| C | 5 | Bukti terlalu lemah untuk menarik kesimpulan. |

Satu dari 149 anotasi mencatat sisipan suara. Beberapa anotasi memisahkan frekuensi rendah dan tinggi dari satu transisi. Satu anotasi juga bisa mencakup serangkaian bunyi berulang. Jumlah anotasi tidak menunjukkan berapa banyak rekaman, jalur audio, atau efek yang dipakai.

### Dasar waktu

Metadata dari Video Understanding mencantumkan durasi 76,467, 77,133, 74,933 dan 64,867 detik. Pada berkas ini durasi tersebut dua kali isi gambar. FFprobe membaca waktu tayang setiap frame sumber. Semua 4.401 frame mengikuti urutan F/30 dari F0 dengan galat pembulatan di bawah satu mikrodetik. Audio 44.100 Hz stereo memiliki 1.470 sampel per kanal per frame. Selisih ujung audio dan gambar di setiap video kurang dari 9 ms. Campuran diukur dari sumber asli. Analisis per frame berhenti di akhir gambar.

Setiap frame didekode tanpa interpolasi, dihitung metriknya, dan diperiksa berurutan pada lembar kontak. Perubahan teks ditinjau melalui potongan beresolusi asli, termasuk dua bagian dengan posisi caption rendah. Beberapa frame penting diperiksa pada skala lebih besar. Angka di layar pemutar memakai menit, detik, dan frame. Dalam CSV rentang mencakup frame awal dan mengecualikan frame akhir. Dalam laporan naratif rentang frame mencakup kedua ujung. SRT membulatkan waktu ke milidetik. Subtitel mempertahankan teks dan ejaan yang tampil di layar.

### Kamus pengukuran

Untuk setiap video, [folder data](data/) memuat lima tabel CSV. Satu tabel tambahan membandingkan cuplikan audio antarvideo.

| Akhiran | Isi dan batas pembacaan |
| --- | --- |
| -frame.csv | Satu baris setiap frame berikut posisi waktu, gerak, caption, warna, pita audio, dan ID kejadian aktif. MAD mengukur rata-rata beda absolut RGB dengan frame sebelumnya. Nilai besar dapat muncul saat zoom atau lampu berkedip. |
| -aksi.csv | Pembagian aksi secara editorial. Satu bagian dapat berisi beberapa pose atau satu fase transisi. |
| -caption.csv dan .srt | Interval teks, perkiraan kotak inti huruf putih di sumber 1080 × 1920, warna inti, dan subtitel siap baca. Posisi x dan y adalah sudut kiri atas, berbeda dari garis dasar huruf. |
| -audio.csv | Awal dan akhir perkiraan, durasi, frame acuan, selisih, caption, fungsi, saran pencarian, level, frekuensi, envelope, dan stereo. Nilai acuan adalah aksi atau penanda sinkronisasi yang dipilih. Nilai negatif berarti bunyi mulai lebih dulu. |
| -nada.csv | Puncak lokal kanal samping 150 sampai 950 Hz per jendela 100 ms. Resolusi 10 Hz, ambang sekitar −50 dBFS. 275 kandidat, beberapa adalah harmonik atau efek. |
| [kecocokan.csv](data/kecocokan.csv) | 32 perbandingan gelombang dalam rentang yang disejajarkan, termasuk beberapa kecocokan lemah untuk menunjukkan batas pembacaan. |

#### Gambar

Ukuran dan warna caption diukur pada potongan gambar selebar 1080 piksel. Pengukuran mengikuti inti huruf yang terang di dekat garis tepi gelap. Jika huruf bertumpang tindih dengan benda putih, batasnya dikoreksi dengan melihat gambar. Warna label berasal dari median piksel merah di dalam label pada frame contoh. Pada sumber BT.709, kompresi bisa menggeser nilai warna.

Pengukuran seluruh gambar memakai versi 180 × 320, termasuk objek dan teks.

| Ukuran | Arti |
| --- | --- |
| Y05, Y50, Y95 | Persentil luma dengan rumus `0,2126 R + 0,7152 G + 0,0722 B`. |
| S | Saturasi HSV. |
| Kroma90 | Persentase piksel dengan selisih nilai kanal tertinggi dan terendah minimal 90. |
| Warna dominan | Median kelompok RGB terpadat setelah kuantisasi 3 bit per kanal pada sampel piksel. |
| Detail | Perkiraan respons Laplacian. |

#### Gerak

Perkiraan gerak antargambar memakai korelasi silang pada 28 bidang bertekstur di gambar 90 × 160. Hasilnya dipakai untuk memperkirakan pergeseran, skala, dan rotasi yang sama pada sejumlah bidang.

- `dx` dan `dy` menunjukkan pergeseran pusat pada skala 1080 × 1920. Nilai positif berarti ke kanan dan ke bawah.
- Rasio skala 1 berarti ukuran tetap. Rotasi positif searah jarum jam.
- `Inlier` menunjukkan jumlah bidang yang geraknya konsisten. Kolom kosong berarti jumlahnya terlalu sedikit.

Objek besar atau caption dapat mendominasi perkiraan gerak. Karena itu, angkanya tidak langsung menunjukkan gerak kamera. Kurva gerak benda diukur terpisah melalui lebar siluet dan posisi garis.

#### Pita audio

Sinyal tengah memakai `M = (L + R) / 2`. Sinyal samping memakai `S = (L − R) / 2`. Batas tiap pita frekuensi bersifat nominal karena filter melemahkan sinyal secara bertahap.

| Pita | Sinyal | Frekuensi |
| ---: | --- | --- |
| 0 | M | Seluruh rentang |
| 1 | S | Seluruh rentang |
| 2 | S | 12 sampai 105 Hz |
| 3 | S | 145 sampai 950 Hz |
| 4 | S | 1,6 sampai 12,5 kHz |
| 5 | M | 2,3 sampai 13,5 kHz |
| 6 | M | 45 sampai 1.100 Hz |
| 7 | M | 160 sampai 6.100 Hz |

Pemutar menampilkan puncak absolut tiap 147 sampel pada skala logaritmik sekitar −72 sampai 0 dBFS. Filter dengar berlaku untuk seluruh video. Mode selisih stereo memperkuat dan mengompresi sinyal hanya saat pemantauan. Mode bas dan atas memakai filter stereo 120 Hz dan 2 kHz. Ketiga mode dengar ini terpisah dari delapan pita pengukuran.

Puncak pita adalah RMS maksimum pada jendela 3,33 ms. Frekuensi dominan dan pusat energi spektrum berasal dari spektrum daya berjendela Hann hingga 100 ms di sekitar puncak. Jarak antarbin setelah interpolasi sebesar 5 Hz. Tiga nilai RMS merangkum awal, tengah, dan akhir bunyi. Waktu absolut `t05` dan `t95` dalam milidetik membatasi 90 persen energi pita.

Selisih kanal kanan dan kiri, rasio S terhadap M, serta korelasi L/R menggambarkan campuran pada rentang itu. Filter `loudnorm` FFmpeg mengukur LUFS, puncak sejati, dan LRA pada sinyal masukan. Campuran akhir tidak cukup untuk menentukan selubung bunyi, gema, perubahan nada, pengaturan volume, posisi stereo, atau kenyaringan setiap jalur.

#### Perbandingan bunyi

Di [tabel kecocokan](data/kecocokan.csv), S adalah selisih stereo. H memakai S dengan frekuensi di bawah 1,6 kHz yang dilemahkan. M memakai sinyal tengah dengan frekuensi di bawah 2,6 kHz yang dilemahkan.

Waktu di tabel menandai awal cuplikan pembanding. Cuplikan dipilih setelah pencarian bunyi yang berulang dan bisa lebih pendek daripada keseluruhan bunyi. Kemiripan kosinus membandingkan bentuk gelombang yang sejajar tanpa memperhitungkan perbedaan volume. Skor mendekati 1 menunjukkan kemiripan bentuk. Skor saja tidak dapat mengidentifikasi lagu atau pustaka efek.
