# Panduan produksi Geoverum

[Aturan produksi bersama](../../../bersama/produksi.md) dibaca lebih dahulu. Berkas itu memuat prioritas, istilah, satuan, waktu bunyi, dan pemeriksaan umum. Panduan ini hanya memuat aturan khas Geoverum. Dasar nilai awal dijelaskan dalam [catatan pengukuran](../../../../research/geoverum/pengukuran.md).

## Cerita

### Pembuka, isi, dan penutup

| Kondisi | Tindakan penyunting |
| --- | --- |
| Penonton belum mengenal prosesnya | Membuka dengan kesulitan yang terlihat atau pertanyaan narator. |
| Penonton sudah mengenal prosesnya | Membuka langsung dengan bagian yang berubah. |
| Hubungan beberapa tokoh perlu dipahami | Membuka dengan seluruh kelompok. |
| Video dibuka dengan wajah narator | Beralih ke ilustrasi setelah 0,7 detik, paling lambat setelah 1,4 detik. Narasi tetap berlanjut. |
| Jawaban terlihat sebelum narator menyebutnya | Menampilkan gambar jawaban saat narator mengucapkan kata penentu. Caption tetap sesuai ucapan. |
| Narator sudah menyebut jawabannya | Menunjukkan cara kerjanya. |
| Narator menolak sebuah dugaan | Menampilkan dugaan itu dahulu, lalu [mencoretnya](#label-angka-dan-penunjuk). |
| Kalimat terakhir menyambung ke pembuka | Memutar bagian akhir langsung diikuti bagian awal untuk memeriksa keutuhan setiap kata. |
| Kalimat terakhir selesai di dalam video | Menahan gambar sampai kalimat dan reaksinya selesai. |

### Kemunculan narator

- Wajah narator tampil saat ia bertanya, membatasi klaim, menyimpulkan, atau menutup cerita.
- Gambar beralih ke bukti saat penonton perlu melihat objeknya.
- Jika narator menutup cerita dengan pertanyaan, ajakan, atau lelucon, wajahnya dapat tampil selama sekitar 2 detik.
- Jika wajah dan bukti perlu terlihat bersama, wajah ditempatkan di sepertiga bawah tanpa latar. Garis dasar caption berpindah ke atas kepala pada y = 1095 px.
- Jika wajah kembali di tengah kalimat, penyunting mencocokkan [gerak bibir dengan ucapan](../../../../skills/fframes-video/references/captions.md#speech-across-cuts).
- Jika rekaman wajah tidak ada, objek yang sedang dibahas tetap di layar.

### Durasi adegan

- Durasi awal satu adegan adalah 2 detik. Rentang umumnya 1,5–3,2 detik.
- Adegan yang lebih lama memuat perubahan yang terlihat, misalnya retakan melebar, lapisan terurai, atau jumlah bertambah.
- Batas adegan mengikuti pergantian gagasan dalam narasi, bukan ketukan musik.

## Gambar

### Pilihan bentuk gambar

| Tujuan | Bentuk gambar |
| --- | --- |
| Membandingkan hasil | Gerak yang sama diulang pada dua benda. Skala, sudut, dan cahaya disamakan. |
| Menjelaskan susunan atau gaya | Benda dipisahkan dari latar, lalu diurai di atas kisi tipis berlatar hitam. |
| Menjelaskan proses | Titik kontak tetap di tengah saat gambar membesar. Gambar bertahan sampai akibatnya terlihat. |
| Menunjukkan perubahan bertahap | Sudut kamera tetap. Hanya keadaan benda yang berubah. |
| Memperlihatkan benda yang terlalu kecil | Kamera masuk ke titik asal, lalu detailnya tampil dalam bingkai lingkaran. |
| Mengajak penonton melakukan sesuatu | Tangan masuk dari tepi bawah atau samping, dengan sudut pandang tokoh. |
| Menunjukkan jarak, jalur, atau tata letak | Kamera melihat tegak lurus dari atas. |
| Membandingkan jumlah | Angka pertama tetap terlihat saat angka kedua muncul. |
| Menunjukkan bukti foto atau artikel | Bukti tampil utuh di atas kisi hitam, lalu satu detail diperbesar. |
| Menunjukkan lokasi | Satu bentuk yang mudah dikenali dipilih. Tujuan ditandai sebelum kamera mendekat. |
| Mengulang kejadian | Latar, arah gerak, dan bunyi diulang. Hanya informasi baru yang berubah. |
| Menyampaikan lelucon | Informasi pertama tampil, diikuti jeda, lalu pembanding dan reaksi tokoh. |

- Jika materi memungkinkan, penyunting menggunakan sedikitnya tiga sudut pandang sepanjang video, misalnya sejajar mata, dari atas, dan dari posisi tokoh. Saat penonton perlu membandingkan perubahan pada objek yang sama, sudut kamera tetap sampai perbandingan selesai.
- Mata kartun hanya dipasang pada tokoh ilustrasi yang perlu bereaksi, tidak pada foto bukti atau korban.
- Jika narator tetap serius, lelucon disampaikan lewat tatapan atau reaksi tokoh. Jika narator tertawa, caption dikosongkan selama tawa.

### Cahaya dan warna

- Subjek dibuat lebih terang daripada latarnya. Untuk adegan gelap, nilai awal median luma seluruh gambar adalah 33 sampai 45 pada skala 0 sampai 255.
- Tempat yang memang terang, seperti toko, boleh lebih terang. Latar tetap diredupkan di sekitar subjek.
- Latar yang mengalihkan perhatian diredupkan atau dikaburkan.
- Merah murni dikhususkan untuk label, coretan, dan tanda bahaya.
- Setelah koreksi warna, penyunting memeriksa apakah noda, serat, dan goresan masih terlihat.

### Kolase dan dokumen

- Penyunting memilih satu contoh yang mendukung penjelasan narator. Beberapa contoh tampil sekaligus hanya untuk menunjukkan keragaman.
- Contoh yang angkanya perlu dibaca ditampilkan terpisah.
- Jika beberapa bukti berasal dari kejadian berbeda, keterangan di layar menyebutkannya.
- Rasio gambar dan tepi dokumen asli dipertahankan.
- Adegan yang dapat dikira rekaman kejadian diberi label "reka ulang".
- Potongan kertas mengikuti [gerak bertahap](../../../../skills/fframes-video/references/design.md#mixed-media). Geraknya dikurangi jika tulisan sulit dibaca.

## Gerak

### Waktu aksi

1. Penyunting menandai awal kata yang ditekankan, misalnya F90.
2. Kontak terjadi pada frame tersebut.
3. Waktu mulai gerakan sama dengan waktu kontak dikurangi durasi gerakan. Jika kontak terjadi pada F90 dan gerakan berlangsung 6 interval frame, gerakan dimulai pada F84.
4. Setelah kontak, akibat gerakan tetap terlihat hingga penonton dapat mengenalinya.

Jika sudut kamera berganti di tengah aksi, gerakan berlanjut dari posisi terakhir sebelum potongan. Ancang-ancang diulang hanya jika ada percobaan kedua. Proses yang durasinya sedang dijelaskan tidak dibekukan.

### Transisi dan kamera

Penyunting biasanya menggunakan potongan langsung. Transisi lain dipakai menurut kondisi berikut.

| Kondisi | Gerak |
| --- | --- |
| Bukti baru perlu segera terlihat | Potongan langsung. |
| Pertanyaan masih sama | Sudut dipertahankan. |
| Detail perlu dilihat dan letaknya jelas | Potongan langsung ke detail. |
| Detail perlu dilihat dan letaknya belum jelas | Kamera mengikuti tangan atau penunjuk, lalu memperbesar dalam 6 sampai 10 frame. |
| Cerita masuk ke skala mikroskopis | Kamera menembus benda dengan kabur radial selama sekitar 15 frame. Label ikut membesar bersama bendanya. |
| Dua tempat berdekatan dibandingkan | Kamera bergeser dari tempat pertama ke tempat kedua dengan kabur searah gerak. |
| Dua benda berbentuk serupa | Pusat dan ukurannya disejajarkan, lalu dipotong langsung. |
| Objek masuk | Objek membesar cepat, lalu melambat sampai berhenti. Pantulan kecil hanya untuk bahan lentur. |
| Waktu cerita berubah | Posisi objek dipertahankan. Latar berganti di tengah gangguan garis digital selama 1 detik. Ikon maju atau mundur ditambahkan jika arah waktunya belum jelas. |
| Dua tampilan tempat yang sama dibandingkan | Patokannya disejajarkan. Garis putih bergeser ke tengah, bertahan 0,7 detik, lalu keluar. |
| Bentuk berubah dalam dua tahap | Bentuk lama tertutup siluet putih, bentuknya berganti, lalu tekstur pulih. |

- Latar, tubuh, lengan, mata, benda, bayangan, penunjuk, dan caption dipisahkan sebagai lapisan dengan perspektif dan arah cahaya yang sama.
- Pupil tokoh mengarah ke benda berikutnya sebelum tangannya bergerak.
- Efek kabur berhenti sebelum bukti perlu dibaca. Caption tetap tajam.

## Caption dan label

### Gaya caption

Satu gaya dipakai sepanjang video. Pilihan utama adalah teks bergaris tepi. Teks berkotak dipakai jika pengguna memintanya atau jika episode melanjutkan seri yang memakainya.

| Pengaturan | Teks bergaris tepi | Teks berkotak |
| --- | --- | --- |
| Font | Inter 24pt Bold, bobot 700 | Arial Bold, bobot 700. Cadangan: Inter 24pt Bold |
| Ukuran | 66 px | Arial 53 px atau Inter 54 px |
| Warna huruf | `#FFFFFF` | `#FFFFFF` |
| Pusat horizontal | x = 540 | x = 540 |
| Garis dasar | y = 1396 | y = 1367 |
| Garis tepi | Hitam, 10 px, sudut membulat, digambar di belakang huruf | Tidak ada |
| Kotak | Tidak ada | Hitam, tinggi 84 px, ruang kiri dan kanan 18 px, sudut membulat |
| Bayangan | Hanya jika teks sulit dibaca: salinan hitam 6 px lebih rendah, garis tepi 15 px, opasitas 40% | Tidak ada |
| Posisi saat menutupi aksi | y = 1565 | y = 1467 atau y = 1550 |

"24pt" adalah bagian dari nama font Inter, bukan ukuran huruf. Jika wajah narator dan bukti tampil bersama, posisi di atas kepala berlaku untuk kedua gaya. Jika wajah tidak tampil bersama bukti dan caption menutupi aksi, penyunting memilih posisi alternatif pada tabel. Posisi itu bertahan selama satu kelompok frasa dan kembali ke posisi utama saat segmen berganti.

### Pergantian caption

- Caption berganti saat narator berganti frasa. Pergantian gambar tidak mengatur pergantian caption.
- Satu caption memuat dua atau tiga kata dalam satu baris sebagai nilai awal.
- Huruf kecil dipakai kecuali untuk nama dan singkatan.
- Jika gambar berganti sebelum frasa selesai, caption bertahan sampai kata terakhir.
- Jika balon ucapan atau label sudah memuat seluruh frasa, caption utama disembunyikan.
- Jika lebar caption melebihi 860 px, penyunting membaginya pada batas makna. Angka dan satuannya tetap bersama.
- Jika penanda waktu belum tersedia, tabel berikut hanya memberi perkiraan untuk versi kasar. Sebelum ekspor akhir, penyunting menyesuaikan waktu setiap caption dengan ucapan dalam rekaman.

| Jumlah kata | 1 | 2 | 3 | 4 | 5 |
| --- | ---: | ---: | ---: | ---: | ---: |
| Nilai awal dalam detik | 0,5 | 0,8 | 1,1 | 1,4 | 1,6 |

### Label, angka, dan penunjuk

- Label memakai Inter 18pt ExtraBold, bobot 800, huruf kapital putih, kotak merah `#FC0000`, dan jarak antarhuruf −1 px.
- Tinggi huruf kapital mencapai 40% sampai 46% tinggi kotak satu baris.
- Label berada dekat objeknya. Dua pilihan yang berdampingan memakai tinggi kotak yang sama.
- Jika objek menjauh, label mengecil bersama objek.
- Angka yang menyatakan besaran boleh berjalan naik. Nilai akhir dan satuannya bertahan 1 detik sejak keduanya lengkap, tanpa tertutup objek lain.

| Hubungan | Penunjuk |
| --- | --- |
| Satu detail | Panah melengkung, putih di latar gelap dan hitam di latar terang |
| Lintasan atau jarak | Garis putus-putus, dengan nilai jarak di sampingnya |
| Arah gaya atau gerak | Panah lurus merah yang searah gerak |
| Beberapa objek ke satu penjelasan | Garis tipis berujung lingkaran |
| Dugaan yang ditolak | Silang merah yang tergambar dalam 10 sampai 18 frame dan selesai pada kata penolakan. Gambar di belakangnya boleh menjadi kelabu. |

## Suara

Awal trek dihitung dengan [aturan suara bersama](../../../bersama/produksi.md#suara).

### Musik

1. Penyunting mendengarkan narasi dan bunyi tindakan sebelum memilih musik.
2. Tempo dipilih menurut ritme ucapan. Tabel di bawah berisi pilihan awal.
3. Bagian lagu yang mereda ditempatkan saat penonton perlu mendengar kontak atau reaksi.
4. Jika akhir video menyambung ke awal, aksen penutup yang keras dihindari.

| Tempo (ketukan per menit) | Susunan |
| ---: | --- |
| 85 | Nada pendek seperti tuts atau bilah kayu |
| 107 | Petikan jarang, lalu ketukan bernada tinggi pada paruh kedua |
| 120 | Dua frasa melodi bergantian, bas lebih kuat di pertengahan |

### Efek suara

| Aksi | Bunyi |
| --- | --- |
| Sapuan pendek | Aksen jatuh pada gerak tercepat. Kata pencarian: "short airy bass whoosh". |
| Perubahan skala besar | Embusan rendah mulai sebelum gambar berganti. Kata pencarian: "deep transition rumble". |
| Pergantian waktu | Bunyi putar balik dipakai hanya jika arah waktu belum jelas dari gambar. |
| Gesekan | Bunyi berlangsung selama alat menyentuh permukaan. Karakternya berganti saat bahan berubah. |
| Cairan | Satu bunyi tuangan dipakai meski sudut berubah. Ekornya dipendekkan jika menutupi ucapan. |
| Label | Bunyi klik hanya menyertai nama yang perlu ditekankan. |
| Beberapa objek muncul | Bunyi mengikuti kemunculan tiap kelompok, bukan ketukan musik. |

- Bunyi diulang untuk gerak yang fungsinya sama, kecuali jika pendengar akan mengira ada tindakan kedua.
- Jika bunyi membuktikan perbedaan bahan, kenyaringan kedua contoh disamakan dan diperiksa tanpa musik. Jika kenyaringan itu sendiri yang menjadi bukti, selisih asli rekaman dipertahankan.

## Pemeriksaan hasil

Setelah [pemeriksaan akhir bersama](../../../bersama/produksi.md#pemeriksaan-akhir), penyunting memeriksa hasil berdasarkan kriteria berikut.

1. Caption terpanjang dan setiap kata yang mengubah makna kalimat terbaca benar.
2. Adegan yang lebih lama dari 3,2 detik memuat perubahan yang terlihat.
3. Jika akhir menyambung ke awal, satu putaran penuh terdengar utuh.
4. Jika proyek dan platform tidak menentukan kenyaringan, hasilnya −14 LUFS terintegrasi sesuai [panduan audio](../../../../skills/fframes-video/references/audio.md#check-the-mix).
5. Gambar, model, dan efek suara muncul pada waktu yang direncanakan.
6. Waktu caption sesuai dengan rekaman, termasuk saat satu frasa melintasi potongan. Caption tidak menutupi wajah, titik kontak, atau angka penting.
7. Kontak dan aksen bunyi yang menyertainya bertepatan dengan kata yang ditekankan. Jika sudut kamera berganti di tengah aksi, gerakan dan bunyi berlanjut tanpa pengulangan.
8. Saat dua hasil dibandingkan, skala, sudut kamera, dan pencahayaan tetap sama. Jawaban tidak terlihat sebelum narator mengungkapkannya.
