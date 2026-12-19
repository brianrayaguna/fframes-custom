# Cara lima video Geografi mengarahkan perhatian

**Ukuran elemen mengikuti tugasnya.** Pada video Falkland, bendera Inggris selebar sekitar 181 px ketika menunjukkan posisi di peta dan 371 px ketika menjawab lawan bicara. Pada video Belanda, tinggi huruf dalam balon naik dari 27 ke 50 px saat muncul koreksi. Di kedua contoh, perubahan peran menjelaskan mengapa elemen perlu membesar. Lihat [ukuran benda](rincian.csv) dan [ukuran huruf](huruf.csv).

Audit memakai lima lampiran asli. [Laporan per video](README.md) menjelaskan alur lengkap. [Panduan produksi](../../.agents/skills/geografi/references/panduan.md) menerjemahkan temuan menjadi keputusan untuk episode baru. Frame mulai dari nol. Waktu dalam detik sama dengan nomor frame dibagi 30. Di CSV, batas akhir frame dan koordinat kanan serta bawah bersifat eksklusif.

## Cakupan dan mutu bukti

- **Semua frame.** Data [Video Understanding](video-understanding.csv) terdahulu mencakup 12.488 gambar pada 72 × 128, 30 fps. Pemindaian baru mendekode lagi kelima MP4 di 1080 × 1920. [Piksel](piksel.csv) dan [pita caption](pita.csv) masing-masing memiliki 12.488 baris. Nomor video dan frame cocok satu per satu. Kedua pemindaian menyertakan gambar berulang.
- **Tinjauan visual pilihan.** Satu fokus per bagian cerita, 476 potongan kandidat teks, urutan di sekitar 42 perubahan besar, serta contoh huruf, benda dan warna. Pengukuran resolusi asli otomatis mencakup semua frame. Tafsir rinci pada ukuran asli memakai contoh terpilih. Galeri lokal berisi 221 PNG dengan penanda yang bisa dinyalakan. Cara membuat ulang ada di bawah.
- **Suara.** Analisis level dan pengenalan ucapan meliputi seluruh sumber. Pemeriksaan dengar tambahan menggunakan Video Understanding pada dua cuplikan tiap video. Tidak tersedia rekaman terpisah, data penonton atau berkas penyuntingan.
- **Cara membaca angka.** Hitungan aksi dan fungsi cerita berasal dari anotasi. Angka gerak menjelaskan perubahan gambar yang tampak. Kata per menit termasuk dialog dan jeda. Jumlah rentang teks dipengaruhi latar dan pemudaran huruf. Jangan mengubah angka tersebut menjadi kuota produksi.

| Video | Frame | Pasangan gerak valid | Rentang teks stabil | Perubahan besar | Median bagian (detik) | Median aksi (frame) | Kata ASR | Kata/menit |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| 1 · Nauru | 2.568 | 1.612 | 83 | 20 | 4,60 | 34 | 255 | 178,7 |
| 2 · Britania | 2.498 | 2.396 | 101 | 1 | 5,32 | 40,5 | 248 | 178,7 |
| 3 · Great Lakes | 2.374 | 2.211 | 96 | 7 | 4,75 | 43 | 236 | 178,9 |
| 4 · Belanda | 1.987 | 1.868 | 79 | 5 | 3,60 | 35,5 | 222 | 201,1 |
| 5 · Falkland | 3.061 | 2.816 | 117 | 9 | 4,55 | 36 | 347 | 204,1 |

## 1. Cerita dan perubahan emosi

| Sumber | Pembuka | Perubahan pertanyaan atau sudut pandang | Gambar yang menjawab |
|---|---|---|---|
| Nauru | F0–126, mencari lokasi yang sulit terlihat | F630 menghentikan adegan komedi. F1640 mengalihkan perhatian dari pemborosan ke sumber uang. F2080 memperlihatkan akibat fisik. | F2430–2567, transaksi kembali dengan paspor sebagai barang jualan. |
| Britania | F0–154, pengulangan satu | F155–431, empat cakupan melawan hitungan awal. Wales menyela sesudah syarat untuk Skotlandia. | F2447–2470, empat warna menjadi satu siluet dengan satuan yang jelas. |
| Great Lakes | F0–169, nama yang menjanjikan ukuran | F954–975, volume menjadi pengalaman tubuh. F1430–1542, cakrawala tenang berganti ancaman badai. | F2337–2373, judul kembali setelah bukti ukuran dan dampak. |
| Belanda | F0–90, dugaan dua nama sama | F141–155 mengubah tanda. F195 membuka persoalan lain tentang bahasa. | F1875–1986, nama yang dipakai penduduk menutup pembahasan. |
| Falkland | F0–196, jarak terasa janggal | F1398–1461 menyiapkan papan. F2175 mengembalikannya saat dua pihak berhadapan. | F2820–3050, hasil suara, status dan reaksi tampil berurutan. |

Kesamaan kelimanya ialah memberikan acuan awal yang bisa diuji lewat gambar berikutnya. Penonton bisa menghitung ulang, melihat batas, atau mengenali kembali benda. Rasa heran, geli, cemas dan lega merupakan pembacaan editorial. Efeknya pada retensi memerlukan data penonton.

## 2. Naskah dan beban informasi

Dari [89 bagian](ucapan.csv), median 14 kata, separuh tengah 11–18, rentang 2–28. Hitungan kata hanya menunjukkan beban verbal. Dalam antrean V1, tiga bagian berturut-turut memuat 11, 10 dan 12 kata. Tempat, penjual dan arah transaksi tetap. Perubahan kecil pada permintaan cukup untuk membangun eskalasi. Di V2, kata yang sama diulang sambil menambah lambang. Di V4, satu koreksi melahirkan pertanyaan berikutnya.

Untuk adaptasi Indonesia, tandai di naskah kata yang mengubah status, jumlah, arah atau satuan. Uji apakah satu gambar dapat mempertahankan konteks sampai kata itu selesai. Pisahkan klausa ketika jawabannya menuntut jenis gambar baru. Dalam V3, pembanding tinggi di kaki selesai sebelum pembahasan luas pada F1050.

## 3. Penyutradaraan dan arah pandang

- V1 F305–358. Kepala mengarahkan mata ke ucapan. Tangan dan kunci lalu mengambil alih. Pergantian pemohon mempertahankan tempat presiden sehingga arah pemberian tetap mudah diikuti.
- V2 F1307–1416. Ikon lenyap saat Wales berbicara. Tahan reaksi sebelum kembali ke persoalan batas wilayah.
- V5 F681–704. Benda masuk dari kanan, mengenai wajah, lalu kamera memperlihatkan pelaku di sisi asal. Menunda siapa pelakunya bekerja karena arah masuk sudah terbaca.

[Anotasi fokus](fokus.csv) menunjukkan apa yang hendak ditonjolkan pada tiap bagian. Batas perhatian penonton sesungguhnya tidak diukur.

## 4. Kamera, kedalaman dan gerak latar

Dari 12.483 pasangan berturutan dalam video yang sama, 10.903 memenuhi syarat pelacakan. Besar perpindahan pusat gambar per interval memiliki median 0,30 px, kuartil 0,06–2,41 px dan persentil ke-95 sebesar 18,27 px. Faktor skala median mendekati 1, kuartil 0,99752–1,00108. Rotasi tampak median 0°, kuartil −0,112° hingga +0,085°. Gabungan ini mencakup latar diam dan animasi. Terapkan angka sesuai bagian.

| Rentang inklusif | Pasangan valid | Yang terlihat |
|---|---:|---|
| V1 F272–329 | 58/58 | Median pusat 0, 0 px. Gerak tangan tetap terlihat di ruangan diam. |
| V1 F559–564 | 0/6 | Sapuan cepat mengaburkan latar. Data kosong menandakan pelacakan gagal. |
| V2 F250–265 | 16/16 | Median langkah +3,20 px ke kanan dan 2,01 px ke atas, putaran +0,107° per interval. Nama berada di atas relief. |
| V3 F1490–1509 | 19/20 | Median +0,01 dan −0,12 px. Bingkai lensa hitam memisahkan cakrawala dari bidang layar. |
| V5 F2137–2153 | 17/17 | Median 0, 0 px selama reaksi. Pertanyaan berikutnya mendahului pembesaran. |

V1 memakai awan sebagai lapisan depan saat daratan mendekat. V4 F31–48 memperlihatkan dua bidang peta yang dibatasi garis bergerak. Satu transformasi global tidak bisa memisahkan gerak kedua sisi. Untuk produksi, pisahkan transformasi lapisan yang betul-betul berbeda dan ikat batas, pantai serta lokasi pada transformasi yang sama.

## 5. Warna, cahaya dan tekstur

[26 sampel warna](warna.csv) mengukur hasil komposit. Di V2 F265, Inggris merah `#A8221C`, Skotlandia biru `#1E54A0`, Wales hijau `#4A9618`, laut `#1E5A6C`. Permukaan wilayah masih memperlihatkan variasi terang-gelap. Di V1 F180, simpangan abu-abu petak darat 35,9 dan petak laut dalam 0,0. Di V3 F420, kisi biru `#194D85` memiliki simpangan 0,7 pada petak yang dipilih. Bidang tenang memberi ruang untuk angka kuning.

Perbedaan bahan juga memisahkan waktu. Kertas terang V4 F410 `#E5D6B9` dan peta lama V5 F1010 `#A09470` memiliki fungsi serupa dengan warna berbeda. Pertahankan siluet jelas saat berpindah antara laut gelap, relief, kertas dan ruang kartun. Sampel yang melintasi horizon atau tulisan mencampur beberapa warna. Kode HEX ini tidak mengungkap warna layer sebelum pencahayaan.

## 6. Kartografi

V5 F24–197 memperluas cakupan dari pulau, benua, lalu globe. Jalur mulai F96 setelah letak pulau bisa dihubungkan ke benua. V2 F158–350 memperkenalkan wilayah berwarna, nama, kemudian titik ibu kota. V4 F875 mempertahankan bentuk negara ketika hanya dua provinsi yang dibahas. Perbedaan itu menentukan kapan batas lain boleh diredupkan.

Di episode baru, tentukan tahun batas, cakupan dan tujuan perbandingan sebelum menggambar. Untuk luas, hitung dengan geometri dan skala yang konsisten. Untuk jarak, bedakan garis penghubung skematis dengan lintasan yang benar-benar ditempuh. Uji apakah ujung rute dan penunjuk tetap melekat saat kamera berubah. Proyeksi, sumber ubin dan elevasi asli tidak dapat dipastikan dari gambar jadi.

## 7. Tipografi dan latar teks

[22 contoh tinta](huruf.csv) mengukur bagian huruf yang terlihat setelah pemisahan warna. Komponen yang dihitung mencakup titik huruf dan tanda baca dengan luas di atas 20 piksel dan tinggi minimal 5 piksel. Ambang tiap kanal untuk huruf putih pada balon merah muda dinaikkan dari 182 ke 225 agar latar terang terpisah. Angka berikut memakai piksel sumber pada lebar layar 1080. Lebar kata turut dipengaruhi panjang kata.

| Fungsi | Contoh | Ukuran tinta | Perlakuan |
|---|---|---|---|
| Nama daerah | V2 F265 | England 156 × 39, Wales 120 × 30, Scotland 177 × 32 | Huruf terang langsung pada warna wilayah. Sesuaikan ukuran dengan ruang. |
| Judul | V1 F180, V3 F1405 dan F2355 | 416 × 119, 433 × 72, 678 × 121 | Judul penutup dapat mencakup beberapa wilayah ketika lokasinya sudah dipahami. |
| Tahun | V5 F725 dan V1 F2190 | 67 × 22 dan 632 × 152 | Tahun kecil mengikuti lokasi. Dekade besar memulai babak. |
| Nilai | V3 F420 dan V5 F2900 | 20% 307 × 111, angka 99.8 220 × 80, tanda persen 90 × 79 | Inti kuning mendekati `#FCF200` dan `#FBEE01`. Tanda persen kedua putih. |
| Ucapan | V1 F305 dan V5 F2180 | 263 × 41, lalu dua baris 493 × 60 dan 262 × 60 | Kedua baris di x 337, puncak y 474 dan 546. Ada 12 px kosong. Garis tipis menuju penutur. |
| Balon | V4 F1540 | 143 × 27 untuk Holland, 251 × 50 untuk Dutch beserta elipsis | Huruf gelap `#2A2729` di balon terang. Koreksi memakai huruf putih dan pendar merah. |

Pada lima contoh caption di [catatan pengukuran](../../.agents/skills/geografi/references/pengukuran.md), huruf terang berada langsung di atas gambar dengan pemisah gelap lembut. Tidak tampak panel permanen di belakang kalimat. Pada V1 F305, satu irisan huruf O memperlihatkan 2 px tepi gelap dan 8 px batang putih. Lebar tepi itu hanya berlaku pada titik yang diukur.

| Ukuran per [rentang stabil](kandidat.csv) | Minimum | Kuartil bawah | Median | Kuartil atas | Maksimum |
|---|---:|---:|---:|---:|---:|
| Lebar kandidat (px) | 73 | 245 | 320,5 | 416,25 | 657 |
| Tinggi kandidat (px) | 28 | 39 | 40,5 | 50 | 53 |
| Tepi atas y (px) | 1344 | 1347 | 1347 | 1347 | 1358 |
| Durasi stabil (frame) | 5 | 14 | 19 | 27 | 66 |

Median selisih intensitas inti dengan tepi terdekat 156,9 pada skala abu-abu 0–255. Median selisih area luar dengan tepi 13,6. Tepi cenderung lebih gelap dari sekitar, tetapi tekstur terang bisa menipu detektor. Uji juga di atas es dan awan. Lebar dan tinggi dapat melewatkan titik, tanda baca atau huruf yang memudar. Nama font, ukuran nominal, tracking, opasitas dan radius bayangan asli tetap tidak diketahui.

## 8. Komposisi, ukuran dan jumlah elemen

Dalam [89 kotak fokus](fokus.csv), lebar relatif minimum, median dan maksimum untuk bendera (10 contoh) adalah 7,2 / 17,0 / 35,0 persen. Untuk properti (9) 9,4 / 32,2 / 64,4 persen, untuk tokoh (4) 24,4 / 41,7 / 58,9 persen, dan untuk kelompok ikon (11) 15,0 / 46,7 / 96,7 persen. Sebuah kelompok bisa mencakup banyak ikon. Kotak ini menunjukkan perkiraan ruang komposisi yang dipakai.

| Frame | Elemen yang dihitung | Urutan dan ruang |
|---|---|---|
| V1 F1015 | Empat lencana layanan dan satu caption | Lencana rumah sekitar 213 × 210, gambar di dalam 116 × 101. Gugus terbentuk sebelum stempel datang. |
| V2 F265 | Empat nama wilayah pada empat bidang | Nama menempati bidang masing-masing. Titik ibu kota menyusul mulai F285. |
| V3 F1495 | Satu lensa, satu horizon, satu caption | Horizon membentang sekitar 963 px dekat y 804. Caption berada di bawah cakrawala. |
| V4 F48 dan F1540 | Dua bidang dengan satu pembagi, kemudian tiga balon dan kapal | Pembagi terang 14 px. Badan balon kira-kira 242 × 161, 292 × 195 dan 374 × 247. Kapal masih terlihat. |
| V5 F2180 | Dua wajah, satu papan, satu ucapan dua baris | Lebar badan sekitar 360 dan 371 px. Papan 218 × 78 mengisi sela di atas pulau. |

Hitungan ini menyebut unsur yang menjalankan fungsi utama. Data [rincian](rincian.csv) membedakan perkiraan visual, kotak hasil masker dan irisan piksel.

## 9. Desain gerak

Tepi pembagi V4 berpindah dari x 1078 ke 533 dalam 17 interval. Perpindahan terlebar 92 px terjadi di F37–38. Sebaliknya, lensa V3 bergerak 289 px pada langkah F1431–1432, mereda ke y 294, lalu kembali sedikit ke y 306 di F1443. [Lintasan lengkap](detail.csv) berguna untuk menentukan keyframe. Pembagi perlu tiba tepat di tengah. Lensa boleh sedikit melewati posisi akhirnya. Keduanya menunjukkan profil kecepatan berbeda.

V1 F1022–1054 memperbesar dampak stempel dengan memulai di luar lebar layar lalu menyusut. Biarkan lencana selesai terkumpul sebelum datangnya kesimpulan. Periksa posisi tiba setelah interpolasi dan hindari pantulan pada setiap label.

## 10. Akting

V5 F725 menempatkan bendera selebar sekitar 181 px di dekat penunjuk 3 px dan titik 16 px. Di F2180, badan Inggris menjadi sekitar dua kali selebar itu. Pada lawannya, mata kanan kira-kira 88 × 81 dengan pupil 44 × 44 dan dua titik terang. Lengan berukuran sekitar 7 px pada y 888. Arah pupil menghubungkan wajah dengan papan. Pertahankan sisi masing-masing tokoh ketika membesar. Gerakkan mata atau tangan menuju benda sebelum benda melakukan aksi.

## 11. Komedi

Ada tiga cara yang dapat dipilih. Nauru memperbesar tuntutan sampai jawaban presiden mematahkan dugaan. Britania membiarkan wilayah yang dirugikan menyela. Falkland mengembalikan papan dari F1403 ke F2175 setelah 772 frame atau sekitar 25,73 detik. Saat papan kembali, bentuk dan letaknya membantu mengingat adegan awal. Benturan telur muncul di V2 dan V5. Yang berguna untuk episode baru ialah persiapan, arah lempar dan waktu membaca akibatnya. Benda dan lelucon dapat diganti sesuai konteks.

## 12. Ritme dan transisi

[Tempo](tempo.csv) menunjukkan median 4,60 detik per bagian, kuartil 3,33–5,87 dan rentang 1,40–9,57. [324 aksi](gerak.csv) memiliki median 36 frame, kuartil 25–52 dan rentang 2–109. Satu bagian dapat memiliki beberapa aksi dan beberapa potongan.

Pada [42 perubahan besar](perubahan.csv) ada 14 gerak kamera atau skala, 2 sapuan, 8 potongan langsung, 7 pergantian adegan dengan peralihan, 6 perubahan lapisan dan 5 pergerakan bingkai. V1 F630 mengubah 42,52% bidang saat simbol jeda muncul. V1 F1233 mengubah 88,02% saat berganti ke polisi. V5 F501 mengubah 95,64% ketika muncul foto. Ambang ini melewatkan perubahan lokal seperti mata dan tulisan. V2 hanya memicu satu kelompok meski memiliki 60 aksi. Hindari menghitung durasi rata-rata shot dari detektor ini.

## 13. Narasi dan sinkronisasi

Pengenal ucapan mendeteksi 1.308 kata bahasa Inggris. Sebanyak 18 memiliki probabilitas di bawah 0,5. Kesalahan juga mungkin terjadi pada nama, angka dan singkatan lain. [15 frasa pembuka](sinkron.csv) memperlihatkan selisih awal gambar teks dikurangi awal ASR dari −4,2 sampai +5,6 frame, median +1. Awal kata pertama setiap berkas diperkirakan pada nol. Gunakan rekaman untuk mengunci suku kata penting. Angka ASR hanya membantu menemukan titik periksa.

Pada V1 bagian ketiga, 36 dari 148 frame berada di bawah −45 dBFS. Pada bagian ketujuh, hanya 2 dari 115 frame. Jeda memberi ruang untuk jawaban dan pertukaran benda. V3 menahan cakrawala meski narasi terus berjalan. Kecepatan bicara dan jumlah perubahan visual dapat bergerak terpisah.

## 14. Musik dan efek

| Cuplikan Video Understanding dalam detik | Yang terdengar dan terlihat | Pemeriksaan campuran |
|---|---|---|
| V1 20,5–22,5 dan 41,7–43,1 | Jawaban keras, bunyi gesek dan komentar narator. Di adegan lain kamera membuka mobil di belakang polisi. | F630 ke F631 naik dari −56,92 ke −30,17 dBFS. |
| V2 43,3–44,7 dan 63,4–65,4 | Wales menyela. Pada cuplikan kedua terdengar benturan basah sebelum narasi berlanjut. | F1916, F1917 dan F1919 berturut-turut −38,23, −26,01 dan −19,33 dBFS. |
| V3 47,3–49,3 dan 50,45–51,85 | Narasi melintasi gerak lensa. Suasana badai muncul saat peta terbuka. | F1540 ke F1541 naik dari −35,60 ke −22,90 dBFS. |
| V4 0,9–2,9 dan 49,7–51,1 | Penyebutan nama mengikuti pembagi. Musik merendah sebelum pertanyaan etimologi. | Jendela campuran pelan sekitar 49,60–49,97 detik. |
| V5 70,8–72,8 dan 100,6–102,0 | Bunyi pendek mengantar reaksi datar. Di akhir ada bunyi naik, desir dan benturan basah. | F3044, F3046 dan F3047 masing-masing −43,68, −15,55 dan −19,65 dBFS. Percikan mulai F3047. |

RMS berasal dari [campuran per frame](frames.csv). Pada lemparan terakhir, level meningkat sebelum percikan. Tempatkan bunyi ayunan dan benturan secara terpisah saat mendesain efek baru. Tanpa trek asli, kenaikan level tidak mengidentifikasi satu efek tertentu. [Pengukuran audio](../../.agents/skills/geografi/references/pengukuran.md) memuat LUFS dan puncak sejati.

## 15. Pemeriksaan render

Untuk episode baru, periksa gambar hasil enkode di ukuran asli dan ukuran ponsel. Bandingkan frame sebelum, tepat saat dan sesudah setiap perubahan penting. Periksa keterbacaan pada latar paling terang, kebersihan tepi saat bergerak, jangkar rute ketika zoom, identitas penutur, kemunculan satuan dan akhir efek. Putar lagi tanpa suara, lalu dengarkan tanpa gambar. Pada V5 F3047–3049 telur dan percikan terlihat bersama selama tiga frame. Putuskan apakah tumpang tindih itu pantas pada aksi yang sedang dibuat.

Kelima sumber memiliki sisa audio sekitar 58–70 milidetik sesudah gambar. Uji durasi suara serta puncak setelah enkode. Hindari menghilangkan akhir ucapan hanya untuk menyamakan panjang berkas. Audit ini menilai referensi. Hasil episode baru perlu pemeriksaan tersendiri.

## Apa yang dibawa ke profil

- **Terlihat pada kelimanya.** Lokasi atau hubungan sudah bekerja di pembuka. Gambar berubah mengikuti pertanyaan. Caption narator berulang di pita yang sama. Penutup menjawab dengan gambar.
- **Bergantung pada tugas.** Pilih globe untuk jarak, kertas untuk dokumen, bidang bersih untuk perbandingan, wajah untuk reaksi dan balon untuk beberapa penutur. Tambah objek saat penonton perlu menghitung. Ganti objek bila perannya sama dan isi permintaan berubah.
- **Khas contoh.** Kantor presiden, Wales yang menyela, lensa danau, koreksi tiga balon serta papan lama merupakan solusi adegan tertentu. Pakai struktur sebab dan akibatnya bila cocok dengan naskah baru.

## Cara mengulang dan membaca data

Lihat [perintah pengukuran dan galeri](../../.agents/skills/geografi/references/pengukuran.md#ulangi-audit-resolusi-asli). Angka di atas dibulatkan. Setiap video memiliki F0 sendiri.

- [Piksel](piksel.csv) memakai abu-abu 8 bit dari BGR hasil dekode. `y8` adalah rerata seluruh gambar, `delta_y8` rerata beda absolut berurutan, `ubah20_pct` persentase beda minimal 20 dan `tepi_pct` persentase gradien morfologi 3 × 3 minimal 40. `putih_pita` menghitung piksel dengan setiap kanal minimal 225 dalam x 40–1039, y 1320–1409. `delta_mask` menghitung perubahan keanggotaan. Metodenya berbeda dari kisi Y pada [pemeriksaan awal](frames.csv).
- Aliran optik Lucas–Kanade memakai 135 titik berjarak 120 px, melewati baris y 1380. Transformasi kesebangunan RANSAC perlu setidaknya 12 titik pendukung, minimal separuh kandidat lolos dan bentang minimal 480 × 600. `dx` dan `dy` mengukur perpindahan pusat menuju kanan dan bawah, `skala` berupa faktor, `putar_deg` positif searah jarum jam. Gerak kosong berarti tidak ada pasangan atau dukungan kurang. [Tempo](tempo.csv) merangkum besar pergeseran dan perubahan skala hanya pada pasangan valid. Selisih pertama tanpa pembanding dihitung nol untuk median perubahan bidang. RMS dihitung dari rerata daya. Aksi dihitung di bagian tempat aksi dimulai.
- [Pita](pita.csv) memakai x 20–1059, y 1316–1419. Komponen minimal 158 abu-abu dan selisih morfologi top-hat minimal 52 pada elips 17 px disaring menurut bentuk dan posisi. Koordinat nol berarti tidak lolos. `iou` ialah luas irisan masker komponen dibagi luas gabungan dengan frame sebelumnya. [Kandidat](kandidat.csv) memerlukan minimal 5 frame dengan IoU antartetangga setidaknya 0,52 dan selisih antarkuartil lebar maksimal 20 px. Inti memakai erosi 1 px, tepi cincin hingga 3 px, luar cincin antara dilatasi 7 dan 10 px. Satu frasa dapat terpecah menjadi beberapa rentang. Kandidat dapat memuat bagian gambar lain.
- [Fokus](fokus.csv) memakai titik sekitar 58% durasi bagian, dibulatkan ke kelipatan lima frame. Kotak digambar dari tampilan 180 × 320 lalu dikalikan enam. Beri toleransi beberapa piksel pratinjau, lebih besar untuk kelompok menyebar. [Huruf](huruf.csv) memakai komponen terpilih dalam potongan asli. [Warna](warna.csv) memakai median RGB petak 21 × 21 beserta simpangan baku abu-abunya. Titik tengah tercatat di x dan y.
- [Perubahan](perubahan.csv) mengelompokkan frame dengan `ubah20_pct` minimal 35 dan jarak antar pemicu maksimal empat frame. Jenis peristiwa ditetapkan lewat peninjauan visual. [Ucapan](ucapan.csv) mengaitkan awal setiap kata dengan interval bagian. Perbandingan ini hanya berlaku untuk sumber dalam urutan yang sama.
