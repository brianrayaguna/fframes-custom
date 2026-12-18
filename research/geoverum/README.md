# Geoverum · studi empat referensi pada 30 fps

[Panduan produksi](../../.agents/skills/geoverum/references/panduan.md) · [Catatan pengukuran](../../.agents/skills/geoverum/references/pengukuran.md)

Tabel CSV dan laporan tersedia di Git. Pemutar `bedah-geoverum.html` dan subtitel SRT hanya tersedia di komputer asal. Jika pemutar tersedia, buka berkas HTML tersebut untuk mengikuti contoh di bawah.

**Mulai dari Nasgor F794.** Pilih “Pop koloni 1”, perbesar timeline, lalu dengarkan tiga aksen pada F794, F804 dan F815. Bandingkan dengan “Plup celah” Talenan F221. Untuk mendengar bunyi yang lebih panjang, pilih “Hembusan berat” Nasgor dan bandingkan dengan kemunculannya lagi 355 frame kemudian. Pilih “Selisih L−R” untuk mengurangi suara tengah. Kembalikan ke mix asli sebelum menilai keseimbangan.

## Temuan utama

Empat pembuka dan penutup tersambung secara verbal. Di tengah, aksi sering berlanjut melintasi beberapa caption. Dari 170 caption, 128 berisi dua atau tiga kata. Tiga rangkaian pendek sangat berguna untuk produksi ulang. Pada Kasir F516–526, objek berwarna kembali sebelum latarnya. Pada Permen F170–209, label pertama tetap terbaca ketika label kedua menyusul. Pada Talenan F851–918, jalur caption turun agar dua usia dan ekspresi bisa dibaca bersama.

| Catatan per video | Frame | Detik gambar | Caption | Aksi | Frasa musik | Anotasi efek |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| [Kasir Jepang](kasir.md) | 1.147 | 38,233 | 43 | 40 | 8 | 33 |
| [Talenan](talenan.md) | 1.157 | 38,567 | 45 | 36 | 8 | 41 |
| [Permen merah](permen.md) | 1.124 | 37,467 | 43 | 37 | 9 | 37 |
| [Nasi goreng](nasgor.md) | 973 | 32,433 | 39 | 31 | 9 | 38 |
| **Total** | **4.401** | **146,700** | **170** | **144** | **34** | **149** |

Keempat sumber adalah berkas yang diberikan pengguna. Nama lengkap dan SHA-256 ada di tiap laporan. Seluruh pembahasan berfokus pada penyuntingan. Isi ucapan dan label di video dikutip untuk mengidentifikasi momen, tanpa pemeriksaan terpisah terhadap klaim dalam narasi.

## Cara memeriksa

Pemutar menyimpan empat pratinjau H.264 720 × 1280 dan audio AAC di dalam HTML. Buka secara lokal di peramban modern yang mendukung H.264 dan AAC. Tidak diperlukan server atau koneksi internet. Gunakan tombol putar, spasi, panah kanan dan kiri, atau Shift + panah untuk 10 frame. Pilih blok atau baris daftar, gunakan + untuk memperbesar dan aktifkan Ulang pilihan. Pemutaran ulang memberi ruang 5 frame pada kedua sisi jika tersedia. Klik pada gelombang untuk berpindah. Pada kecepatan tinggi peramban dapat melewatkan tampilan sesaat. Gunakan langkah satu frame untuk pengecekan presisi.

- **Garis oranye** menandai posisi pemutar. Garis putus-putus menunjukkan interpretasi pulsa. Titik emas adalah puncak nada lokal dari selisih stereo. Posisi vertikalnya mewakili frekuensi.
- **Kontrol B/C** menampilkan atau menyembunyikan efek dengan bukti lebih lemah. Semua frasa musik tetap terlihat karena pembagiannya interpretatif.
- **A, 76 anotasi.** Bunyi dapat didengar cukup jelas, mempunyai pola berulang, atau mempunyai bukti audio yang menonjol. Identitas aset asli tetap tidak diketahui.
- **B, 68 anotasi.** Perkiraan berdasarkan pendengaran, konteks aksi dan energi suara yang tertutup sumber lain. Sebagian dapat berasal dari musik atau suara narator.
- **C, 5 anotasi.** Hipotesis lemah. Verifikasi dengan materi lain sebelum menjadikannya keputusan produksi.

Angka 149 menghitung anotasi yang juga mencakup satu sisipan suara. Beberapa membahas komponen bawah dan atas dari satu transisi. Jumlah sampel rekaman, jumlah track DAW dan jumlah plug-in tidak diketahui. Satu area dengan bunyi berulang dapat dirangkum sebagai satu rentang. Pilih satu gestur audio yang paling membantu penonton pada tiap tahap.

## Dasar waktu

Video Understanding dipakai untuk membaca metadata, melihat urutan gambar dan mendengarkan audio sampai akhir. Metadata awal memberi durasi 76,467, 77,133, 74,933 dan 64,867 detik. Pada berkas ini durasi tersebut dua kali isi gambar. FFprobe memeriksa setiap presentation timestamp dari sumber. Semua 4.401 frame mengikuti urutan F/30 dari F0 dengan galat pembulatan di bawah satu mikrodetik. Audio 44.100 Hz stereo memiliki 1.470 sampel per kanal per frame. Selisih ujung audio dan gambar di setiap video kurang dari 9 ms. Campuran diukur dari sumber asli. Analisis per frame berhenti di akhir gambar.

Setiap frame didekode tanpa interpolasi, dihitung metriknya dan diperiksa berurutan pada lembar kontak. Perubahan teks ditinjau melalui potongan beresolusi asli, termasuk dua bagian dengan posisi caption rendah. Beberapa frame penting diperiksa pada skala lebih besar. Angka di layar pemutar memakai menit, detik dan frame. Dalam CSV rentang mencakup frame awal dan mengecualikan frame akhir. Dalam laporan naratif rentang frame mencakup kedua ujung. SRT membulatkan waktu ke milidetik. Subtitle mengikuti teks layar termasuk ejaan rujukan. Ini bukan transkripsi fonetik.

## Kamus pengukuran

Di [folder data](data/) tersedia enam berkas untuk setiap video dan satu tabel perbandingan.

| Akhiran | Isi dan batas pembacaan |
| --- | --- |
| -frame.csv | Satu baris setiap frame berikut posisi waktu, gerak, caption, warna, pita audio dan ID kejadian aktif. MAD mengukur rata-rata beda absolut RGB dengan frame sebelumnya. Nilai besar dapat muncul saat zoom atau lampu berkedip. |
| -aksi.csv | Pembagian aksi secara editorial. Satu bagian dapat berisi beberapa pose atau satu fase transisi. |
| -caption.csv dan .srt | Interval teks, perkiraan kotak inti huruf putih di sumber 1080 × 1920, warna inti dan subtitel siap baca. Posisi x dan y adalah sudut kiri atas, berbeda dari baseline tipografi. |
| -audio.csv | Awal dan akhir perkiraan, durasi, frame acuan, selisih, caption, fungsi, saran pencarian, level, frekuensi, envelope dan stereo. Nilai acuan adalah aksi atau penanda sinkronisasi yang dipilih. Nilai negatif berarti bunyi mulai lebih dulu. |
| -nada.csv | Puncak lokal kanal samping 150–950 Hz per jendela 100 ms. Resolusi 10 Hz, ambang sekitar −50 dBFS. 275 kandidat, beberapa adalah harmonik atau efek. |
| [kecocokan.csv](data/kecocokan.csv) | 32 perbandingan gelombang dalam rentang yang disejajarkan, termasuk beberapa kecocokan lemah untuk menunjukkan batas pembacaan. |

**Gambar.** Ukuran dan warna caption diukur pada strip sumber 1080 piksel menggunakan inti terang dekat outline gelap. Bagian yang tumpang tindih dengan objek putih dikoreksi secara visual. Warna label diambil dari median piksel merah dalam wilayah label pada frame contoh. Sumber BT.709 terkompresi dapat menggeser warna beberapa nilai. Metrik global memakai versi 180 × 320. Y05, Y50 dan Y95 adalah persentil luma berbobot 0,2126 R + 0,7152 G + 0,0722 B. S adalah saturasi HSV. Kroma90 adalah persentase piksel dengan rentang antarkanal minimal 90. Warna dominan adalah median kelompok RGB terpadat setelah kuantisasi 3 bit per kanal pada sampel spasial. Detail mengukur respons Laplacian kasar. Angka luma dan warna menggambarkan hasil komposit, termasuk objek dan teks.

**Gerak.** Estimasi perpindahan antargambar menggunakan 28 bidang bertekstur pada 90 × 160, korelasi silang dan penyesuaian transformasi keserupaan. dx dan dy menunjukkan pergeseran pusat pada skala 1080 × 1920, positif ke kanan dan bawah. Rasio skala 1 berarti tetap. Rotasi positif searah jarum jam. Inlier adalah jumlah blok yang konsisten. Kolom kosong berarti dukungan tidak cukup. Perpindahan ini kasar dan bisa mengikuti objek besar atau caption. Jangan menyalinnya langsung sebagai keyframe kamera. Kurva benda di profil diukur secara terpisah memakai lebar siluet dan posisi garis.

**Audio.** M = (L+R)/2 dan S = (L−R)/2. Dalam tabel audio pita 0 adalah M penuh, 1 adalah S penuh, 2 adalah S 12–105 Hz, 3 adalah S 145–950 Hz, 4 adalah S 1,6–12,5 kHz, 5 adalah M 2,3–13,5 kHz, 6 adalah M 45–1.100 Hz dan 7 adalah M 160–6.100 Hz. Batas nominal mempunyai lereng halus. Garis gelombang adalah puncak absolut per 147 sampel pada skala logaritmik sekitar −72 sampai 0 dBFS. Filter dengar berlaku untuk seluruh video. Selisih stereo diperkuat dan dikompresi hanya untuk pemantauan. Mode bas dan atas memakai filter 120 Hz dan 2 kHz pada stereo. Ketiganya berbeda dari pita analisis numerik.

Puncak pita memakai RMS maksimum jendela 3,33 ms. Frekuensi dominan dan centroid berasal dari spektrum daya berjendela Hann sampai 100 ms di sekitar puncak, dengan jarak bin interpolasi 5 Hz. Centroid adalah pusat energi spektrum. Tiga nilai RMS merangkum bagian awal, tengah dan akhir. t05 dan t95 dalam milidetik absolut membatasi 90% energi pita. Waktu angka lebih presisi daripada batas identifikasi sumber bunyi. Parameter ADSR, reverb, pitch shift, otomasi gain atau pan dan loudness tiap stem tidak dapat ditentukan dengan andal. Kolom kanal kanan dikurangi kiri, rasio S terhadap M dan korelasi L/R menggambarkan campuran pada rentang itu. LUFS, true peak dan LRA diperoleh dari pengukuran input loudnorm FFmpeg.

**Perbandingan.** Di tabel kecocokan, S adalah selisih stereo, H adalah S dengan frekuensi rendah dilemahkan di bawah 1,6 kHz dan M adalah tengah dengan frekuensi rendah dilemahkan di bawah 2,6 kHz. Kemiripan kosinus membandingkan bentuk sampel audio sejajar terlepas dari level. Nilai mendekati 1 menguatkan kemiripan. Nilai rendah tidak mengonfirmasi sumber yang sama. Rentang uji dipilih setelah mencari pengulangan dan dapat lebih pendek daripada keseluruhan kejadian. Indeks waktu pada tabel ini menandai awal potongan pembanding. Tidak ada identifikasi judul lagu atau pustaka efek berdasarkan skor ini.
