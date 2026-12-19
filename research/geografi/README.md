# Riset penyuntingan Geografi

[Audit Jungholz](penyutradaraan/README.md) membandingkan penyutradaraan dan perspektif kamera pada empat referensi tambahan (V6 sampai V9) dengan hasil produksi Jungholz v01 (V10). Laporan di bawah membahas lima referensi awal (V1 sampai V5).

## Lima referensi awal

Kelima video memakai peta untuk menjawab pertanyaan. Bentuk jawaban menentukan gerak. Saat penonton harus membedakan dua wilayah, kamera menahan garis pantai. Saat jarak menjadi persoalan, kamera mundur sampai asal dan tujuan terlihat. Saat ukuran sulit dipahami, gambar beralih ke benda atau tubuh manusia.

Buka [profil Geografi](../../.agents/skills/geografi/SKILL.md) untuk membuat video baru. [Panduan produksi](../../.agents/skills/geografi/references/panduan.md) menerapkan temuan ini. [Catatan pengukuran](../../.agents/skills/geografi/references/pengukuran.md) memuat posisi, selisih waktu, tingkat kenyaringan suara, dan perintah untuk mengulang pemeriksaan.

Buka [audit 15 aspek pada resolusi asli](audit.md) untuk ukuran elemen dan teks, gerak kamera, akting, tempo, suara, serta bukti pada tiap frame. [Cara membuat galeri lokal](../../.agents/skills/geografi/references/pengukuran.md#ulangi-audit-resolusi-asli) tersedia bersama skrip pengukuran.

## Cakupan

| Video | Fokus | Frame | Durasi gambar dalam detik | Bagian cerita |
|---|---|---:|---:|---:|
| 1 | Nauru dan kekayaan fosfat | 2.568 | 85,600 | 19 |
| 2 | Empat bagian Britania Raya dan Irlandia Utara | 2.498 | 83,267 | 16 |
| 3 | Besaran dan dampak Great Lakes | 2.374 | 79,133 | 16 |
| 4 | Holland, Netherlands dan Dutch | 1.987 | 66,233 | 16 |
| 5 | Jarak dan perebutan Falkland | 3.061 | 102,033 | 22 |
| **Total** | | **12.488** | **416,267** | **89** |

[Indeks adegan](adegan.csv) memetakan setiap frame ke satu bagian cerita. Rentang menyertakan frame awal dan mengecualikan frame akhir. Batas ini merupakan pilihan analitis untuk menandai perubahan fungsi cerita. Satu bagian dapat memuat beberapa potongan gambar. Contohnya, frame 2137 di video 5 masuk bagian 16, saat lelucon papan kembali.

## Pemeriksaan lengkap dengan Video Understanding

Video Understanding mengembalikan **12.488 gambar pada 30 fps** melalui 1.043 halaman. Pemeriksaan mencakup frame pertama sampai terakhir di setiap video. Waktu tayang cocok dengan data sumber. Hasil pembandingan piksel RGB pada resolusi pemeriksaan 72 × 128 identik untuk setiap pasangan gambar.

| Video | Frame awal | Frame akhir termasuk | Aksi yang dicatat | Frame berbeda dari sumber pada ukuran uji |
|---|---:|---:|---:|---:|
| Nauru | 0 | 2.567 | 70 | 0 |
| Britania | 0 | 2.497 | 60 | 0 |
| Great Lakes | 0 | 2.373 | 56 | 0 |
| Belanda | 0 | 1.986 | 54 | 0 |
| Falkland | 0 | 3.060 | 84 | 0 |

Buka [data Video Understanding](video-understanding.csv) untuk memilih satu frame. Cari pasangan `video` dan `aksi` di [indeks 324 aksi](gerak.csv). Gunakan `video` dan `bagian` untuk mencari fungsi ceritanya di [indeks adegan](adegan.csv). Misalnya, video 5 pada F3047 memperlihatkan awal percikan telur. Peristiwa itu termasuk aksi 83 dan bagian 22.

Nomor frame dan waktu berasal dari alat. Uraian gerak merangkum rentang gambar berurutan. Batas aksi menunjukkan pembagian editorial dan bisa bergeser beberapa frame ketika beberapa gerak berlangsung bersamaan. Rentang berakhir tepat sebelum `akhir_eksklusif`. Kolom `durasi_frame` menghitung panjang rentang, termasuk waktu tunggu sampai aksi berikutnya.

## 1. Nauru

**Mengapa negara kecil membelanjakan begitu banyak uang?** Kamera mengawali perjalanan di atas benua. Panah mendahului nama agar mata menemukan titik di laut. Begitu pulau memenuhi layar, adegan pindah ke antrean. Ukuran tempat tadi menjadi pembanding bagi besarnya permintaan.

Pada 7,23 sampai 21,00 detik, posisi presiden tetap di kiri. Pergantian pemohon mengubah isi transaksi. Rumah mendapat kunci, mobil mendapat uang, lalu satu pesawat dianggap kurang. Narator mengubah suara tiap tokoh. Jeda sebelum jawaban terakhir membuat penolakan terdengar masuk akal. Simbol jeda muncul pada F630. Musik kembali saat narator menguji apakah adegan tadi sekadar lelucon.

Mulai 23,33 detik, daftar peringkat dan layar terbagi memberi konteks. Sekitar detik 46 sampai 50, pesawat muncul lagi di landasan. Kerumunan mengganti satuan pembanding menjadi penduduk. Sekitar detik 55, tumpukan uang menghilang dan burung muncul. Jeda dan bunyi pendek memisahkan jawaban lucu dari penjelasan fosfat.

Sekitar detik 69, citra tambang mengambil alih. Penutup kembali ke sebuah transaksi, kali ini paspor. Benda itu menghubungkan kondisi akhir dengan adegan pemberian hadiah. Pertahankan atribusi anekdot dan periksa angka ekonomi sebelum mengadaptasi naskah.

## 2. United Kingdom

**Bagaimana satu negara berdaulat bisa memuat empat negara penyusunnya?** Kata satu berulang bersama ikon pemerintahan. Peta berganti warna ketika narator menyebut empat bagian. Pada 11,8 detik, warna memucat menjadi satu siluet. Sekitar detik 13, hitungan empat kembali. Kedua jawaban sudah terlihat sebelum penjelasan sejarah.

Narator meralat cara Wales bergabung sekitar detik 19. Bendera bertumpuk dan kastel berbaris di perbatasan. Kamera lalu bergerak ke utara. Pedang mendekat dan terdengar dentang sekitar detik 30,6. Mahkota kemudian menggantikan pedang sehingga tindakan pewarisan dapat dibedakan dari pertempuran.

Sekitar detik 44, Wales menyela setelah Skotlandia mendapat syarat tersendiri. Perubahan suara dan turunnya musik menandai komentar tokoh. Kamera kembali ke warna wilayah. Saat Irlandia terpecah, bagian utara mempertahankan warna sebelumnya. Pada detik 71 sampai akhir, nama resmi muncul bertahap. Gambar terakhir menunjukkan satu siluet dan angka satu sesudah hitungan empat. Untuk topik baru, tulis dahulu apa yang dihitung oleh tiap angka.

## 3. Great Lakes

**Apa arti kata besar jika penonton tidak bisa membayangkan volumenya?** Sesudah inventaris lima danau, peta melebar untuk memperkenalkan porsi global. Angka panjang dan tanda tanya sekitar detik 16 sampai 20 mengakui masalah skala. Warna air lalu menjalar di atas daratan. Bunyi air berlanjut melintasi beberapa nama benua.

Sekitar detik 32, gambar berpindah ke kaki manusia dalam lingkaran. Tinggi air memberi satuan yang bisa dirasakan. Pada detik 35, pembahasan beralih ke luas satu danau. Siluet negara yang bertambah di sekitar danau memakai cara membandingkan yang berbeda. Nyatakan pergantian satuan sebelum menampilkan siluet.

Pada 47,7 detik, lensa naik dan hanya cakrawala yang tampak. Sekitar 51,3 detik, lensa turun. Angin, badai dan penanda kapal karam mengubah makna kemiripan dengan laut. Garis air kemudian menyambungkan danau ke samudra. Manusia mengitari satwa menjelang akhir. Kata Great kembali setelah penonton melihat skala, risiko dan manfaatnya.

## 4. Belanda

**Mengapa ada tiga sebutan?** Garis putih masuk pada F31 dan berhenti di tengah pada F48. Dua cakupan menempati sudut pandang sebanding. Pada detik 5, penyangkalan merah mengoreksi anggapan awal. Tanda tanya di atas orang menyisakan persoalan bahasa untuk nanti.

Kertas pada detik 12 sampai 15 memisahkan asal kata dari tampilan relief. Sorotan ketinggian lalu berganti menjadi simulasi genangan. Saat mengadaptasi teknik ini, jelaskan asumsi simulasi dan berikan legenda terpisah untuk ketinggian dan risiko.

Pertanyaan Holland kembali pada detik 24. Lingkaran memilih dua provinsi sebelum warna oranye menyatukannya. Kota dan perdagangan menjelaskan mengapa nama bagian bisa dikenal luas. Sekitar detik 44 sampai 52, kamera mengikuti kapal ke orang yang memberi sebutan. Balon percakapan memindahkan pembahasan ke Dutch. Peta berwarna pudar memperlihatkan daerah bahasa. Frame terakhir menyajikan sebutan penduduk sendiri.

## 5. Falkland

**Mengapa pihak yang jauh mempertahankan kepulauan ini?** Pulau memenuhi layar sebelum kamera membuka globe. Garis panjang memberi alasan untuk mempertanyakan jarak. Bendera bersarung tinju memperkenalkan para pengklaim. Pemenang terlihat lebih awal sehingga pertanyaan beralih ke prosesnya.

Setelah lelucon cuaca pada detik 17 sampai 19, titik permukiman kedua mengubah pembacaan urutan tahun. Tangan menarik peta dan menggambar garis sekitar detik 29 sampai 34. Kamera mundur sekitar 36,57 detik dan mengungkap ruang kelas. Suasana pelan sebelum bantahan memisahkan klaim seorang tokoh dari reaksi pihak lain.

Pada 46,6 detik kamera mendekati papan klaim. Ketika kapal kembali, teks reaksi muncul di F2137 pada 71,23 detik. Penonton punya alasan untuk mengenali papan sekitar 25 detik kemudian. Jalur pelayaran menjelaskan nilai lokasinya. Jarak pembuka kembali menjadi persoalan ketika armada bergerak. Penutup membedakan pemungutan suara dan label status. Untuk wilayah sengketa, atribusikan klaim masing-masing pihak dan periksa status terkini secara terpisah.

## Hasil pemeriksaan berurutan pada 30 fps

Satu detik pada lembar pemeriksaan berisi 30 gambar berurutan. Gambar kecil membantu mengikuti urutan dan arah gerak. Potongan dari video asli memperjelas benda kecil, tulisan dan titik kontak. Semua nomor frame di bawah ini mulai dari nol.

### Nauru, pisahkan janji dari serah terima

Pada F324, teks jawaban presiden sudah lengkap. Kunci biru baru terlihat di antara kedua tangan pada F330, tepat di detik 11. Kunci terlihat sampai F358. Posisi tangan dan wajah berubah selama kamera tetap menghadap meja. Uang dalam transaksi kedua bergerak lebih jauh. Presiden mengangkatnya hampir setinggi wajah lalu menurunkannya ke meja. Ketika permintaan ketiga datang, kamera justru meninggalkan meja pada F495 dan berbalik sekitar F558.

**Arahan.** Untuk urutan permintaan, pertahankan arah serah terima selama dua giliran pertama. Variasikan lintasan bendanya. Ubah sudut pandang ketika giliran berikutnya mengubah aturan percakapan.

### Britania, ulangi gerakan pembuka dengan hasil berbeda

Sekitar F354 dan F391, siluet memucat dua kali untuk menunjukkan dua cara menghitung. Di tengah cerita, Irlandia melempar telur ke Inggris. Telur melintas di depan wajah pada F1912 dan percikan mulai terlihat pada F1917. Pola ini muncul lagi pada penutup Falkland.

Pada akhir video, F2447 masih memperlihatkan empat angka. F2451 sampai F2453 didominasi putih. Angka satu muncul miring saat warna mulai kembali dan tegak pada F2459. Baru sesudah itu label negara berdaulat masuk ke ruang laut di kanan. Lihat F2464 dan F2470.

**Arahan.** Pertahankan garis pantai saat unit berubah. Ulangi isyarat visual ketika menjawab pertanyaan pembuka. Tampilkan nama unit sesudah angka baru terbaca.

### Great Lakes, berikan ukuran setelah pembanding terlihat

Di F953, peta dunia masih tampak sendiri. Di F954, lingkaran kecil masuk di bagian atas peta. Pada F962, orang di dalam lingkaran sudah terlihat penuh. Pada F975, garis air dan ukuran tampak di dekat kakinya. Peta dunia tetap terlihat di belakang. Setelah satuan tinggi selesai, F1050 memulai pembahasan luas pada tampilan danau yang berbeda.

**Arahan.** Perkenalkan pembanding lebih dulu. Tunjukkan ukuran pada bagian tubuh yang langsung menjelaskan nilainya. Gunakan perpindahan gambar yang jelas saat berpindah satuan.

### Belanda, bedakan kedipan dari perubahan tanda

Pada F140, dua istilah masih dihubungkan tanda sama dengan. Cahaya merah menyala selama empat frame pada F141 sampai F144. Dua warna awal kembali selama empat frame. Cahaya muncul lagi selama tiga frame pada F149 sampai F151. Sesudah tiga frame dengan dua warna, merah menetap pada F155. Guratan yang mengubah tanda sudah bergerak selama sela kedipan. Panah di bawah tulisan memendek dan menghilang menyusul.

**Arahan.** Utamakan perubahan simbol yang tetap terbaca saat warna hilang. Jika perlu mengurangi kedipan, pertahankan gerak guratan dan pakai satu perubahan warna yang bertahan.

### Falkland, beri petunjuk sebelum membuka sudut pandang

Pada F681, roti panjang mulai memasuki gambar dari kanan. Di F686, roti melintasi wajah bendera Inggris. Di F692, arahnya sudah berubah. Di F697, roti jatuh ke kanan bawah. Bendera Prancis baru mulai terlihat di tepi kanan sekitar F704. Penonton mendapat sekitar 0,6 detik antara benturan dan kemunculan pihak kedua.

Di penutup, wajah dan lengan Argentina mulai terlihat di F3024. Tangan yang memegang telur terangkat melewati kepala, lalu telur terlepas. Pada F3047, percikan mulai muncul. Telur utuh dan percikan terlihat bersama sampai F3049. Di F3050 hanya pecahannya yang tersisa di atas pulau. Panah status politik tetap menunjuk ke sasaran.

**Arahan.** Jika benda masuk dari luar layar, pertahankan arah asalnya saat kamera membuka lokasi pelempar. Untuk kontak yang sangat singkat, periksa bingkai sebelum dan sesudah benturan agar efek tidak mendahului kontak tanpa sengaja.

## Cara membaca bukti

- [Sumber](sumber.csv) mencatat jumlah frame, satuan waktu dan sisa audio. Semua gambar berukuran 1080 × 1920 pada 30 fps. Audio AAC 44.100 Hz berlanjut sekitar 58 sampai 70 milidetik sesudah gambar. Sisa ini diukur terpisah.
- [Data frame](frames.csv) berisi satu baris untuk setiap gambar yang didekode PyAV. Waktu tayang asli bertambah 512 satuan per frame pada basis 1/15360 detik. Kolom selisih kosong pada frame pertama karena belum ada pembanding.
- Luma memakai nilai Y sumber dengan kisi 180 × 320, satu sampel tiap enam piksel di kedua sumbu. `delta_luma` adalah rerata selisih absolut terhadap frame sebelumnya. `berubah_pct` menghitung persentase titik dengan selisih minimal 20. Gerak kamera, kilatan dan potongan dapat menghasilkan lonjakan serupa.
- `putih_pita_px` menghitung piksel Y minimal 210 di x 54 sampai 1025 dan y 1344 sampai 1397. `delta_pita_px` menghitung perubahan keanggotaan piksel itu. Awan dan garis peta ikut terhitung. [Sampel caption](caption.csv) berasal dari pemeriksaan visual 90 frame pembuka tiap video, tanpa menganggap semua lonjakan sebagai pergantian teks.
- `rms_dbfs` dan `peak_dbfs` memakai 1.470 sampel per kanal tiap interval gambar, dengan batas bawah -120 dBFS. Puncak sampel dapat berbeda dari puncak sejati. [Pelacakan detail](detail.csv) memakai lima area yang dipilih setelah melihat adegan.
- Video Understanding menyediakan audio penuh pada pemeriksaan pertama. Untuk pemeriksaan visual lengkap, setiap permintaan menggunakan 30 fps dan gambar 72 × 128. Pengambilan dibagi menjadi jendela paling lama sepuluh detik. Setiap halaman memuat hingga 12 gambar. Setelah jeda akibat batas permintaan, pengambilan dilanjutkan menggunakan kursor halaman sebelumnya.
- Setiap gambar diperiksa dalam urutan waktu melalui lembar kontak. Rangkaian reguler memuat 30 gambar per baris. Beberapa rangkaian detail memuat 15 gambar per baris. Untuk teks, properti kecil dan kontak cepat, pemeriksaan dilanjutkan dengan potongan sumber 1080 × 1920. Tinjauan semua frame berlangsung pada resolusi kecil.
- Waktu `waktu_vu_s` mengikuti kisi 30 fps Video Understanding. Setiap waktu dicocokkan dengan nomor frame dan PTS sumber. FFmpeg 7.1.6 mendekode salinan pembanding dengan `scale=72:128:flags=bicubic`, `-fps_mode passthrough` dan `rgb24`. Kolom `beda_sumber_px` menghitung piksel dengan setidaknya satu kanal berbeda dari pembanding. Ada 36 gambar yang sama persis dengan gambar sebelumnya pada ukuran ini. Semuanya dipertahankan karena memiliki waktu tayang sendiri.
- Di [data Video Understanding](video-understanding.csv), `delta_rgb` adalah rerata selisih absolut seluruh kanal terhadap frame sebelumnya. `berubah_px` menghitung piksel dengan perubahan minimal 24 pada salah satu kanal. Kolom `zona` memilih satu dari empat pita horizontal dengan jumlah selisih terbesar. Nomor 1 paling atas dan 4 paling bawah. Kolom ini kosong pada frame pertama dan ketika semua piksel sama. Zona menunjukkan perubahan gambar, bukan lokasi perhatian penonton.
- Lima sumber ini berbahasa Inggris. Aturan bahasa Indonesia merupakan adaptasi. Penjelasan tentang perhatian, humor dan tujuan penyutradaraan merupakan interpretasi. Tidak tersedia data retensi, proyek penyuntingan atau trek terpisah. Isi sejarah dan angka narator dicatat sebagai materi video tanpa verifikasi fakta eksternal.
