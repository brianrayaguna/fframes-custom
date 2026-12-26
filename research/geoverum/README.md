# Geoverum dalam 22 video

[Panduan produksi](../../.agents/skills/geoverum/references/panduan.md) dan [catatan pengukuran](pengukuran.md) menggabungkan tiga kelompok referensi: sebelas video dengan caption berkotak, empat video dengan caption bergaris tepi, dan [tujuh video tambahan](tujuh-video.md) yang diukur secara ringkas. Seluruh laporan membahas penyuntingan. Kutipan caption dan angka di layar membantu mengenali adegan. Pemeriksaan kebenaran klaim narasi berada di luar cakupan analisis.

## Sebelas video dengan caption berkotak

**Waktu aksi terpisah dari waktu caption.** Di Korea Utara, penjepit turun di depan grafik saat caption "caranya" masih terlihat. Di Lebah, narator kembali tepat saat caption "untungnya" muncul. Pada 122 dari 222 pergantian aksi setelah pembuka, caption sebelumnya masih tampil. Waktu aksi mengikuti kata pemicunya, bukan batas caption.

**Bentuk penutup mengikuti ucapan.** Pada empat video dengan caption bergaris tepi, kalimat terakhir berlanjut ke pembuka. Pada sebelas video dengan caption berkotak, kalimat penutup selesai sebelum video berakhir. Delapan di antaranya menampilkan narator di tengah penjelasan. Di Laut, pertanyaan tentang asal bukti mengantar penonton ke foto. Di Bakteri, narator kembali di akhir untuk memberi peringatan.

Sebelas video ini mencakup 22.726 frame atau 550,123 detik gambar, 541 caption, 233 bagian aksi, dan 129 catatan dengar. Tautan pada judul mengarah ke urutan adegan dan waktu setiap bunyi.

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

Setiap baris menghitung awal bagian aksi sesudah pembuka. Kolom "Bersamaan" berarti aksi dan caption dimulai pada frame yang sama. "Berlanjut" berarti caption sudah terlihat pada frame sebelumnya. Kolom terakhir menghitung sebagian dari "Berlanjut". Awal aksi berjarak minimal 0,1 detik dari awal dan akhir caption tersebut. Ambang ini membantu memisahkan selisih beberapa frame dari perubahan di tengah frasa.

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

Pada [Operasi](operasi.md) F1042, kamera mendekati perekam. Pada F1083, kamera bergerak menjauh. Cari dua baris itu di [catatan dengar](data/bunyi.csv) dengan kode `operasi`. Dengarkan bagian pendek mulai 34,42 detik dan bagian panjang mulai 35,64 detik. Bandingkan waktu puncaknya dengan saat kamera bergerak paling cepat. Kolom `selisih_ms` bernilai negatif jika puncak mendahului frame acuan.

### Sumber dan waktu

[Daftar sumber](data/sumber.csv) memuat judul video, ID, ukuran berkas, SHA-256, durasi setiap trek, dan hasil pengukuran FFmpeg 7.1.6. Semua berkas memakai H.264 1080 × 1920 dan AAC stereo 44.100 Hz. FFprobe membaca waktu tayang seluruh frame. Hasil pembagian nomor frame dengan laju sumber berselisih kurang dari satu mikrodetik dari waktu tayang terukur. Lebah dan Granat memakai tepat 60000/1001 fps. Pembulatan 59,94 hanya berlaku di tabel ringkas.

Nomor frame dan indeks sampel audio dimulai dari nol. Rentang di laporan mencakup kedua ujung. Di tabel CSV, batas akhir berada sesudah frame atau sampel terakhir yang termasuk. Kolom detik memakai titik desimal. Durasi gambar berasal dari jumlah frame dibagi laju. Audio berakhir sekitar 47 sampai 92 milidetik sesudah gambar. Pengukuran kenyaringan mencakup seluruh audio.

### Gambar, gerak, dan teks

Semua frame melewati pengukuran otomatis. Pemeriksaan visual memakai lembar kontak berdasarkan urutan waktu, pergantian caption, dan perubahan gambar besar. Urutan rapat di sekitar aksi terpilih, potongan teks beresolusi asli dan angka di layar diperiksa terpisah. Batas gerak yang berangsur adalah pilihan penyunting.

| Berkas | Cara memakai |
| --- | --- |
| [Frame](data/frame.csv) | Pilih kode video dan nomor F. Hubungkan `aksi_id` dan `caption_id` ke tabel video yang sama. Nilai caption 0 berarti teks utama sedang tidak tampil. |
| [Adegan](data/adegan.csv) | Satu baris mengikuti satu bagian aksi. Satu bagian bisa mencakup beberapa potongan, misalnya montase berita. Perubahan lokasi, tujuan gerak atau pusat perhatian menjadi dasar pemisahan. |
| [Frasa](data/frasa.csv) | Satu baris per caption utama. Teks mengikuti ejaan layar, termasuk salah ketik. Jumlah kata mengikuti spasi. Garis dasar merupakan taksiran. |
| [Label](data/label.csv) | Sembilan belas contoh kotak merah. Koordinat menyatakan pojok kiri atas pada 1080 × 1920. Kotak bertingkat diukur bersama. |

MAD adalah rata-rata beda absolut kanal RGB terhadap frame sebelumnya pada 144 × 256. Kilatan dan gerak cepat juga dapat menghasilkan MAD tinggi. Untuk Y05, Y50, dan Y95, gunakan persentil luma 0,2126 R + 0,7152 G + 0,0722 B pada skala 0 sampai 255. Kolom `S_persen` berisi rata-rata saturasi HSV. Warna memakai tiap piksel kedua pada kedua sumbu. Tabel adegan memakai median nilai per frame. Untuk kurva label, ukur lebar bidang merah pada gambar 144 × 256. Untuk mengukur garis putih Amazon, gunakan bidang luma asli 1080 × 1920. Ambil sampel setiap dua baris. Pilih kolom yang lebih dari 84% sampelnya memiliki luma di atas 214 pada skala video. Pusat garis adalah titik tengah antara batas kiri kolom pertama dan batas kanan kolom terakhir. Saat garis keluar layar, hasilnya hanya mencakup bagian yang terlihat. Di [laporan Amazon](amazon.md), lihat F65 sampai F114 dan F144 sampai F151.

Untuk caption, cari perubahan bentuk huruf terang yang berdekatan dengan hitam. Periksa jalur yang lebih rendah saat teks menghilang. Contohnya ada di COVID, Amazon, dan Bakteri. Pada F1255 sampai F1257 di Amazon, label kecil di dekat teks sempat memicu deteksi. Caption tetap sama. Balon ucapan, tombol ajakan, label merah, dan tulisan bawaan klip tidak dihitung sebagai caption utama.

Untuk menguji waktu, kecilkan gambar menjadi 540 × 960 dan ambil bidang huruf yang sama. Bandingkan piksel di atas 170 dengan pola frame tengah. Bagi jumlah piksel yang berubah dengan jumlah piksel terang pola. Pada sebelas sumber, skor terbesar di dalam rentang 0,0323. Skor terkecil tepat di luar rentang 0,5893. Pemeriksaan ini menguji pergantian gambar teks. Ejaan dan makna tetap memerlukan pembacaan.

### Uji bentuk huruf

[Tabel huruf](data/huruf.csv) memuat 3.246 perbandingan. Setiap baris merujuk pada satu pasangan `video` dan `id` di [tabel frasa](data/frasa.csv). Gunakan frame tengah yang tercantum pada kolom `sampel_F`. Pada resolusi asli, ukur batas piksel terang di dalam kotak hitam. Keluarkan bagian latar yang ikut masuk ke kotak pengukuran.

Render tiap frasa dengan fframes pada kanvas hitam 1080 × 200. Gunakan Arial Bold atau Inter 24pt Bold, bobot 700, ukuran 52, 53, atau 54 piksel. Pusatkan teks di x = 540 dengan garis dasar y = 112. Pertahankan jarak bawaan antarhuruf. Ukur lebar inti huruf sesudah rasterisasi. Lebar ini berbeda dari jarak penempatan karakter yang dihitung oleh layanan tata letak teks.

Ambang inti huruf adalah Y ≥ 171 untuk luma sumber dalam rentang video dan nilai di atas 180 untuk hasil render dalam rentang penuh. Gunakan area sumber dengan tambahan enam piksel pada setiap sisi. Sejajarkan titik tengah horizontal dan tepi atas kedua bidang huruf. Uji pergeseran horizontal dan vertikal dari −2 sampai +2 piksel. Kolom `dx` dan `dy` mencatat pergeseran dengan skor tertinggi. Nilai positif berarti ke kanan atau ke bawah.

Skor IoU membagi jumlah piksel terang yang sama pada kedua gambar dengan jumlah piksel yang terang pada salah satu atau kedua gambar. Hitung median per kombinasi font dan ukuran dengan bobot yang sama untuk tiap frasa. Skor ini hanya mengukur bentuk huruf setelah penyelarasan. Lihat [hasil uji](pengukuran.md#uji-bentuk-huruf).

### Audio

Semua rekaman didengarkan sampai akhir. Pemisahan kanal dipakai untuk meninjau ulang bunyi yang tertutup suara narator. [Catatan dengar](data/bunyi.csv) memuat 34 rentang A dan 95 rentang B. A menandai bunyi yang jelas atau berulang. B menandai perkiraan saat beberapa suara bercampur. Rentang tersebut termasuk konteks sekitar aksi. Jumlahnya tidak menyatakan banyaknya berkas efek, lagu atau jalur rekaman.

M adalah setengah jumlah kanal kiri dan kanan. S adalah setengah selisih kedua kanal. H memakai M setelah filter lolos tinggi Butterworth orde tiga pada 2,6 kHz. Puncak di tabel bunyi memakai RMS tertinggi pada jendela geser 10 milidetik dalam pita yang dipilih. Waktu puncak menunjuk tengah jendela. Ucapan bisa memengaruhi nilai ini. Waktu tersebut berbeda dari awal bunyi. Di tabel frame, angka pada nama pita adalah batas frekuensi dalam Hz. RMS dihitung pada batas waktu tiap frame yang dibulatkan ke sampel terdekat. Batas bawah pelaporan adalah −120 dBFS.

[Pengulangan bunyi](data/ulang.csv) berisi 30 pasangan dari pencarian cuplikan yang sejajar pada kanal S atau H. Ambil `panjang_sampel` mulai dari `sampel_a` dan `sampel_b`, normalkan masing-masing dengan panjang Euclidean, lalu hitung hasil kali titik. Beberapa baris menguji sisi berbeda dari kejadian yang sama. Angka mendekati 1 mendukung kemiripan bunyi. Pasangan lemah atau saling tumpang tindih tidak cukup untuk mengenali aset.

FFmpeg `loudnorm` memberi nilai masukan LUFS, puncak sejati, dan rentang kenyaringan. Persentase frame dengan S di atas −65 dBFS membantu memilih bagian untuk didengar ulang. Musik dan efek di tengah dapat hilang pada S. Volume jalur asli dan otomasi penurunan musik tidak dapat ditentukan dari campuran akhir.

### Pemeriksaan ulang

Skrip juga memeriksa tiga tabel `ringkas-*.csv` dari [tujuh video tambahan](tujuh-video.md). Dengan `--media`, folder perlu memuat ketujuh MP4 tersebut.

Jalankan [skrip pemeriksaan](../../.agents/skills/geoverum/scripts/cek_referensi.py) dari akar repositori dengan Python 3.11 atau lebih baru. Perintah pertama memeriksa hubungan antartabel dan menghitung ulang median hasil uji huruf tanpa media. Perintah kedua memerlukan NumPy, SciPy, FFmpeg, dan FFprobe. Gunakan `--media` untuk menentukan folder yang memuat sebelas MP4 asli beserta tujuh MP4 tambahan. Nama berkas boleh berbeda karena skrip memeriksa ukuran dan SHA-256.

```sh
python3 .agents/skills/geoverum/scripts/cek_referensi.py
python3 .agents/skills/geoverum/scripts/cek_referensi.py --media /lokasi/video
```

Pemeriksaan media membaca ulang waktu tayang, kenyaringan, semua batas frasa, puncak di 129 rentang dengar dan kemiripan 30 pasangan bunyi. Skrip mencetak skor maksimum di dalam frasa dan minimum di luar frasa. Ambang 0,1 dan 0,4 memisahkan hasil pada sebelas rekaman ini. Skrip membaca hasil rasterisasi huruf dari CSV. Periksa gerak, pilihan kata, dan hubungan antaradegan secara visual.

## Empat video dengan caption bergaris tepi

Pemutar lokal `bedah-geoverum.html` mencakup Kasir, Talenan, Permen, dan Nasgor. Pemutar dan subtitel SRT tersimpan terpisah dari repositori.

**Mulai dari Nasgor F794.** Pilih "Pop koloni 1", perbesar timeline, lalu dengarkan tiga aksen pada F794, F804, dan F815. Bandingkan dengan "Plup celah" Talenan F221. Untuk mendengar bunyi yang lebih panjang, pilih "Hembusan berat" Nasgor dan bandingkan dengan kemunculannya lagi 355 frame kemudian. Pilih "Selisih L−R" untuk mengurangi suara tengah. Dengarkan kembali campuran asli untuk menilai keseimbangan suara.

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

Pemutar menyimpan empat pratinjau H.264 720 × 1280 dan audio AAC di dalam HTML. Buka secara lokal di peramban modern yang mendukung H.264 dan AAC. Tidak diperlukan server atau koneksi internet. Gunakan tombol putar, spasi, panah kanan dan kiri, atau Shift + panah untuk 10 frame. Pilih blok atau baris daftar, gunakan + untuk memperbesar dan aktifkan Ulang pilihan. Pemutaran ulang menambahkan 5 frame pada kedua sisi jika tersedia. Klik pada gelombang untuk berpindah. Pada kecepatan tinggi peramban dapat melewatkan tampilan sesaat. Majukan satu frame setiap kali memeriksa gerakan cepat.

- **Garis oranye** menandai posisi pemutar. Garis putus-putus menunjukkan interpretasi pulsa. Titik emas adalah puncak nada lokal dari selisih stereo. Posisi vertikalnya mewakili frekuensi.
- **Kontrol B/C** menampilkan atau menyembunyikan efek dengan bukti lebih lemah. Semua frasa musik tetap terlihat karena pembagiannya interpretatif.
- **A, 76 anotasi.** Bunyi dapat didengar cukup jelas, mempunyai pola berulang, atau mempunyai bukti audio yang menonjol. Identitas aset asli tetap tidak diketahui.
- **B, 68 anotasi.** Perkiraan berdasarkan pendengaran, konteks aksi, dan energi suara yang tertutup sumber lain. Sebagian dapat berasal dari musik atau suara narator.
- **C, 5 anotasi.** Dugaan lemah. Jangan dipakai sebagai dasar aturan.

Dari 149 anotasi, satu mencatat sisipan suara. Beberapa anotasi memisahkan frekuensi rendah dan tinggi dari transisi yang sama. Satu anotasi juga dapat mencakup serangkaian bunyi berulang. Jumlah anotasi tidak menunjukkan jumlah rekaman, jalur audio, atau efek yang dipakai saat menyunting.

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

**Gambar.** Ukuran dan warna caption diukur pada potongan gambar selebar 1080 piksel. Pengukuran mengikuti inti huruf yang terang di dekat garis tepi gelap. Bagian yang tumpang tindih dengan objek putih dikoreksi secara visual. Warna label diambil dari median piksel merah dalam wilayah label pada frame contoh. Sumber BT.709 terkompresi dapat menggeser warna beberapa nilai. Metrik global memakai versi 180 × 320. Y05, Y50, dan Y95 adalah persentil luma berbobot 0,2126 R + 0,7152 G + 0,0722 B. S adalah saturasi HSV. Kroma90 adalah persentase piksel dengan rentang antarkanal minimal 90. Warna dominan adalah median kelompok RGB terpadat setelah kuantisasi 3 bit per kanal pada sampel spasial. Detail mengukur respons Laplacian kasar. Angka luma dan warna menggambarkan hasil komposit, termasuk objek dan teks.

**Gerak.** Estimasi perpindahan antargambar menggunakan 28 bidang bertekstur pada 90 × 160, korelasi silang, dan penyesuaian transformasi keserupaan. dx dan dy menunjukkan pergeseran pusat pada skala 1080 × 1920, positif ke kanan dan bawah. Rasio skala 1 berarti tetap. Rotasi positif searah jarum jam. Inlier adalah jumlah blok yang konsisten. Kolom kosong berarti dukungan tidak cukup. Perpindahan ini kasar dan bisa mengikuti objek besar atau caption. Angka ini tidak dapat langsung dipakai sebagai keyframe kamera. Kurva benda di profil diukur secara terpisah memakai lebar siluet dan posisi garis.

**Audio.** M = (L+R)/2 dan S = (L−R)/2. Dalam tabel audio pita 0 adalah M penuh, 1 adalah S penuh, 2 adalah S 12 sampai 105 Hz, 3 adalah S 145 sampai 950 Hz, 4 adalah S 1,6 sampai 12,5 kHz, 5 adalah M 2,3 sampai 13,5 kHz, 6 adalah M 45 sampai 1.100 Hz dan 7 adalah M 160 sampai 6.100 Hz. Batas nominal mempunyai lereng halus. Garis gelombang adalah puncak absolut per 147 sampel pada skala logaritmik sekitar −72 sampai 0 dBFS. Filter dengar berlaku untuk seluruh video. Selisih stereo diperkuat dan dikompresi hanya untuk pemantauan. Mode bas dan atas memakai filter 120 Hz dan 2 kHz pada stereo. Ketiganya berbeda dari pita analisis numerik.

Puncak pita memakai RMS maksimum jendela 3,33 ms. Frekuensi dominan dan centroid berasal dari spektrum daya berjendela Hann sampai 100 ms di sekitar puncak, dengan jarak bin interpolasi 5 Hz. Centroid adalah pusat energi spektrum. Tiga nilai RMS merangkum bagian awal, tengah, dan akhir. t05 dan t95 dalam milidetik absolut membatasi 90% energi pita. Waktu angka lebih presisi daripada batas identifikasi sumber bunyi. Bentuk selubung bunyi, gema, pergeseran nada, otomasi volume atau posisi stereo, dan kenyaringan tiap jalur tidak dapat ditentukan dengan andal. Kolom kanal kanan dikurangi kiri, rasio S terhadap M dan korelasi L/R menggambarkan campuran pada rentang itu. LUFS, puncak sejati, dan LRA diperoleh dari pengukuran input loudnorm FFmpeg.

**Perbandingan.** Di tabel kecocokan, S adalah selisih stereo, H adalah S dengan frekuensi rendah dilemahkan di bawah 1,6 kHz dan M adalah tengah dengan frekuensi rendah dilemahkan di bawah 2,6 kHz. Kemiripan kosinus membandingkan bentuk sampel audio sejajar terlepas dari level. Nilai mendekati 1 menguatkan kemiripan. Nilai rendah tidak mengonfirmasi sumber yang sama. Rentang uji dipilih setelah mencari pengulangan dan dapat lebih pendek daripada keseluruhan kejadian. Indeks waktu pada tabel ini menandai awal potongan pembanding. Tidak ada identifikasi judul lagu atau pustaka efek berdasarkan skor ini.
