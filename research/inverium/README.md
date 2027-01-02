# Inverium, analisis tiga film

[Kajian produksi](produksi.md) menghubungkan pemeran, bahan, tata cahaya dan kamera dengan [12 pengukuran lokal](produksi.csv), percobaan Blender serta hasil uji Skia.

[Panduan produksi](../../.agents/skills/inverium/SKILL.md) dan [pengukuran 34 momen](momen.csv) memakai waktu sejak awal tiap berkas. Ketiganya memperlihatkan cara berbeda untuk mengubah makna dalam satu ruang. Ninja mempertahankan posisi tokoh sambil mengganti atributnya. Zero mempertahankan bentuk ketika gagasan berubah. Opium mengembalikan pandangan ke tangan yang sama ketika peran pemiliknya berubah.

## Sumber dan metode

| Kode | Berkas, ID | Durasi gambar | Laju dan frame | LUFS terintegrasi | LRA, LU | Puncak sejati, dBTP |
|---|---|---:|---:|---:|---:|---:|
| ninja | The Ninjas Didn't Exist, bVc_xY6TWiY | 963,440 dtk | 25 fps, 24.086 | −16,5 | 3,7 | −1,1 |
| zero | The Bloody Origins of the Number Zero, RSIsGomGZcc | 897,125 dtk | 24 fps, 21.531 | −16,1 | 3,5 | −2,1 |
| opium | The Crazy Story of the Opium Wars, mHeMzf-N7Rc | 976,500 dtk | 24 fps, 23.436 | −15,8 | 4,1 | −2,0 |

Ketiga sumber berupa H.264 1920 × 1080 dan AAC stereo. Durasi gambar berasal dari ffprobe. Durasi audio sedikit lebih panjang. Pengukuran EBU R128 mencakup berkas utuh, termasuk sponsor dan kredit. Pengamatan bunyi dan gerakan rinci terbatas pada cuplikan terpilih. Sampel tiap 15 detik membantu menemukan perubahan gaya di seluruh film.

- Waktu kata berasal dari `just transkrip BERKAS --lang en --pause-split 0.4 -o KATA.json`. Pengenalan otomatis kadang salah membaca nama dan angka. Waktu kata merupakan perkiraan. Analisis ini membahas cara film menyampaikan klaim, tanpa menguji kebenaran sejarahnya.
- [Ukur acuan](../../scripts/aset-bersama/inverium/kuas/ukur_acuan.py) membaca delapan sampel per detik pada 320 × 180. Tiap setengah detik menghasilkan median perpindahan titik yang dapat dilacak, perubahan skala radial dan rata-rata saturasi serta nilai HSV per gambar. Kecepatan memakai kanvas 1920 × 1080. Tanda positif berarti gambar bergeser ke kanan atau bawah. Gerak tokoh, benda, paralaks dan pergantian gambar ikut terukur. Nilai nol juga bisa terjadi karena kurang titik lacak.
- Kolom gambar di CSV memakai median seluruh baris setengah detik dengan waktu mulai di dalam rentang. Kolom M berasal dari `ffmpeg -nostats -i BERKAS -vn -af ebur128=peak=true -f null -`. Ambil jendela kenyaringan 400 ms tiap 100 ms yang seluruhnya berada dalam rentang. Gunakan nilai minimum, median dan maksimum campuran. Waktu akhir rentang tidak termasuk.
- Untuk batas penting, pembacaan berurutan dengan FFmpeg mempertahankan nomor frame asli, dimulai dari F0. Ukuran tulisan memakai gambar 480 × 270 lalu dikalikan empat dan dibulatkan. Garis tepi cat dan bayangan memberi ketidakpastian beberapa piksel. Nama fon, panjang fokus, bukaan lensa, posisi lampu fisik dan parameter kompresor asli tidak tersedia.

## Laju cerita dan gerak

Untuk ringkasan ini, rentang sponsor yang disisihkan dalam detik ialah 350 sampai 406, 219 sampai 293,5 dan 155,5 sampai 242 sesuai urutan tabel. Batas akhir isi utama masing-masing 901,5, 873 dan 951,5 detik. Rentang ini perkiraan editorial. Kata dihitung menurut awal kata, termasuk jeda dalam durasi. Angka bahasa Inggris tidak menentukan laju tuturan Indonesia.

| Film | Kata dan laju per menit | Sampel 0,5 dtk | Sampel tersaring | Sampel bergerak | Kuartil laju gambar, px/dtk | Dominan mendatar |
|---|---:|---:|---:|---:|---:|---:|
| Ninja | 2.005 dan 142,3 | 1.691 | 1.344 | 985 | 40, 94, 171 | 62% |
| Zero | 1.883 dan 141,5 | 1.597 | 1.407 | 866 | 37, 88, 154 | 70% |
| Opium | 2.053 dan 142,4 | 1.730 | 1.478 | 958 | 32, 73, 157 | 51% |

Penyaringan mempertahankan `beda_maks < 24` dan `bagian_bergerak > 0` untuk mengurangi pengaruh potongan dan pelacakan kosong. Sampel bergerak memiliki panjang vektor median sedikitnya 15 px/dtk. Kuartil dan persentase mendatar memakai kelompok bergerak. Gerak mendatar berarti nilai mutlak dx lebih besar daripada dy. Penyaringan juga membuang gambar yang sepenuhnya diam. Data ini tidak mengukur persentase waktu kamera diam.

Laju gerak sangat bergantung pada tugas. Gambar tinta Ninja pada 07:36 sampai 07:45 bergeser ke kiri sekitar 212 px/dtk. Roda Zero pada 01:08 sampai 01:12 hanya bergeser beberapa piksel per detik. Gerakan di dalam roda sudah cukup untuk memindahkan perhatian. Rentang awal 75 sampai 95 px/dtk di panduan membulatkan median ketiga kelompok. Tujuan dan waktu baca menentukan lintasan akhir.

## Ninja

- **00:21 sampai 00:30.** Asap terang menyembunyikan perpindahan siluet. Sapuan diagonal merah muda dan bunyi singkat menandai serangan. Garis horizontal asap terus bergerak melewati pintu. Bunyi geser mendahului terbukanya bidang jingga. Kepala di bawah bingkai memperlihatkan bahwa kita kini memandang dari belakang penyusup. Penjaga menghadap penonton. Saat keunggulan berpindah, gambar memotong ke penyusup yang jauh lebih rendah dari lawannya.
- **00:41 sampai 00:55.** Bunyi malam dan jeda singkat memisahkan legenda dari komentar. Latar kuning pucat mengisolasi mata, ikat kepala dan gagang senjata. Bingkai melebar perlahan. Sekitar F1281 sampai F1302, pakaian hijau, wajah dan mangkuk menggantikan atribut gelap sementara posisi mata relatif tetap. Narator menyebut dokter sekitar 52,16 detik. Perubahan sudah dimulai sebelum kata itu. Untuk cerita yang merahasiakan jawaban, pertahankan antisipasi tetapi tahan ciri penentu sampai waktunya.
- **01:09 sampai 01:19.** Siluet menghilang dari gerbang. Rangkaian pukulan pendek disusul desis dan gema. Tulisan mengambil tempat yang kosong sekitar F1794, detik 71,76. Judul baru dibaca sekitar 73,8 detik. Gerak kembali pada sekitar F1896. Petikan membuka uraian pemerintahan. Perubahan warna ke ungu dan hijau membedakan ruang penjelasan.
- **07:36 sampai 07:50 dan 14:11 sampai 14:27.** Pan di kertas menautkan orang yang dijaga, pelayan dan gambaran penyamaran. Pada contoh kedua, ujung kuas, pedang dan papan film menjadi bukti bergiliran. Warna selektif memisahkan detail dari tinta hitam. Musik tetap berjalan melalui beberapa objek. Aksen jatuh pada sebagian tindakan.
- **13:06 sampai 13:17.** Bunyi penanda bab kembali. Judul tinggi condong di kiri dan pedang di kanan menyeimbangkan ruang. Pandangan turun mengikuti bilah sampai ujungnya menyentuh gambar tinta. Kontinuitas garis membuat pergantian medium terbaca sebagai satu gerakan.

## Zero

- **00:00 sampai 00:12.** Gemuruh terdengar sebelum kalimat pembuka. Penunggang tengah, simetri gajah, debu dan garis tombak memperbesar ancaman. Pembingkaian melebar sehingga jumlah pasukan terbaca. Pusat gambar tetap jelas saat debu membuka tempat bagi penguasa dan tahun. Warna hangat di tepi membantu memisahkan massa gelap.
- **00:59 sampai 01:21.** Arah arus diagonal membawa mata ke pusaran merah di air ungu. Sekitar 68 detik lingkaran menjadi roda emas. Cahaya tumbuh dari poros lalu memenuhi layar saat narator membahas penyebaran gagasan. Median nilai HSV berubah dari 0,599 pada 63 sampai 67 detik menjadi 0,772 pada 72 sampai 74 detik. Nada panjang dan kilau bernada tinggi mengantar peta. Awan menutup sebagian geografi selama judul dibaca lalu menyingkir. Untuk pembahasan korban, panduan bersama membatasi visual pada benda, jejak atau ruang kosong.
- **08:06 sampai 08:24.** Bangunan bermandi cahaya beralih ke rak gelap dengan bukaan terang di kiri. Bidikan berikutnya memperbesar papan miring, pena dan dua sistem tanda. Satu baris tetap menjadi pembanding saat angka baru ditulis di bawah. Bunyi pendek berulang memperjelas pekerjaan tangan. Musik menjaga kelanjutan lewat perubahan jarak.
- **08:28 sampai 08:43.** Pandangan mundur dari tulisan ke penulis. Nama melekat di samping tubuh dan hilang setelah identitas terbaca. Ruang kosong di atas kepala kemudian diisi lingkaran putih. Gerakan mundur menyiapkan tempat bagi konsep berikutnya.
- **14:14 sampai 14:33.** Pensil dan hitungan anak membuka penutup. Gambar mundur, naik ke papan peneliti dan bergeser ke teropong di depan jendela. Perubahan jarak menjelaskan skala penggunaan angka. Warna aksen berpindah dari benda kecil ke permukaan terang. Musik menyambung pandangan dan mereda setelah rangkaian kata terakhir.

## Opium

- **00:17 sampai 00:35.** Pandangan subjektif turun dari wajah ke baki. Gambar bergeser ke atas sekitar 249 px/dtk. Bunyi kecil peralatan, isapan dan napas mendekatkan pendengar ke tokoh. Di sekitar kata tentang penglihatan yang melunak pada 24,76 detik, asap berkembang menjadi tepi rangkap dan sapuan warna. Kamera berbalik ke tangan. Warna berubah dari biru lembut ke merah muda dan jingga. Setelah narasi menyebut suap sekitar 32,24 detik, uang muncul di telapak. Tangan yang menawarkan benda kini menerima uang.
- **00:52 sampai 01:08.** Peti gelap di depan membatasi pandangan. Cahaya mengangkat wajah dan label merah di kanan. Kamera menahan hubungan penguasa dengan barang dagangan. Pada F1422, detik 59,25, bidang gelap berganti ke kertas terang. Petikan terdengar di sela pertanyaan dan pembacaan judul sekitar 62,6 detik. Bercak hijau bertahan saat ruang negatif membentuk peta.
- **06:05 sampai 06:21.** Huruf menggantung pada tali melengkung. Pandangan turun melewati atap dan masuk ke lorong. Bangunan gelap di sisi dekat menyingkir lebih cepat daripada pintu yang diterangi matahari. Garis atap, tepi jalan dan cahaya diagonal bertemu di tujuan. Suara keramaian dan langkah memberi jarak sesudah penanda musik bab. Label yang melayang di tengah akan menutupi jalur ini.
- **07:43 sampai 07:56.** Wajah besar dan siluet kecil bertepi kuning menunjukkan ketimpangan kekuasaan. Latar nyaris hitam, median nilai HSV 0,148. Wajah menghilang ketika ucapan beralih ke ancaman. Aksen tajam diikuti ruang yang lebih terbuka, langit ungu muda, kapal dan bunyi air. Perubahan ruang memisahkan ancaman dari akibat politiknya.
- **09:01 sampai 09:14.** Tangan menyerahkan dokumen. Gambar bergerak ke tumpukan peti. Angka berada di atas barang. Peti menghilang bertahap sejak sekitar 545 detik dan hampir habis saat kata tentang penjualan berakhir sekitar 546,68 detik. Bidang ungu yang kosong berubah menjadi bola dunia di belakang wajah yang pernah muncul. Aksen pendek memberi akhir pada transaksi. Rangkaian ini menghubungkan benda, jumlah dan tanggung jawab.

## Huruf dan ruang

| Sampel | Perkiraan bidang tinta pada 1920 × 1080 | Susunan dan kontras |
|---|---|---|
| Ninja, 01:13,75 | 1.150 × 456 px, lebar 60% | Dua baris kapital tidak seragam. Jingga dan kuning, bayangan gelap ke kiri, bulan di kiri dan gerbang di bawah. |
| Zero, 01:18,20 | 1.420 × 852 px, lebar 74% | Tiga baris biru tua di atas awan. Kata penghubung tengah lebih kecil. Awan memberi ruang putih di sekitar huruf yang tinggi dan sempit. |
| Opium, 01:02,85 | 980 × 592 px, lebar 51% | Dua baris putih bertepi kering di pusat sapuan hijau. Baris kedua lebih pendek. Ruang putih tepi terpisah dari putih huruf oleh pigmen hijau. |
| Opium, 00:54,10 | Sekitar 536 × 116 px termasuk sapuan | Nama putih pada bidang merah bergerigi, dengan jarak horizontal sekitar 50 px dari batas cat ke huruf di setiap sisi. |

Ukuran tiga judul menjelaskan rentang percobaan pertama. Bentuk huruf berbeda bahkan di dalam satu film. Jarak baris, fon lokal, parameter lensa, benih, ambang audit dan peredaman musik dalam panduan adalah pilihan produksi. Pengukuran ini tidak mengidentifikasi berkas fon asli. Label angka dan nama terikat pada benda. Tidak ada teks ucapan terus-menerus pada rentang yang dianalisis.

## Suara dan keputusan produksi

Kenyaringan sesaat Ninja pada 72,0 detik sekitar −17,7 LUFS. Pada 73,5 detik nilainya turun ke −51,3 lalu naik ke −13,2 pada 74,5 detik. Sebaliknya, di Zero pada 75 sampai 76,5 detik, empat pengamatan berselang setengah detik berada antara −29,5 dan −26,9 LUFS. Di Opium pada 60,5 sampai 62 detik, rentangnya −23,2 sampai −19,3 LUFS. Jeda suara manusia dapat berisi gema yang hampir hilang, nada panjang atau petikan yang jelas. Durasi jeda saja tidak menentukan tingkat musik.

Median kenyaringan terpadu tiga berkas ialah −16,1 LUFS. Sasaran kerja −16 LUFS membulatkan nilai itu. Narasi awal −16,5 LUFS memberi ruang untuk musik dan suasana. Peredaman 4 dB dan waktu pulih 650 ms adalah setelan awal modul bersama. Setelan tersebut perlu diuji dengan suara narator sebenarnya. Ketiga master tidak memisahkan trek.

Pilihan 24 fps mengikuti dua dari tiga berkas. Profil mempertahankan durasi rekaman dan mengekspor SRT terpisah. [Catatan bidikan acuan 17 menit](bidikan.csv) dan [uji goresan pada 720p](../gouache/README.md) berasal dari kajian terpisah. Keduanya tidak masuk perhitungan tiga film ini.

## Uji dari transkrip ke render

[Aturan penyutradaraan](../../.agents/skills/inverium/references/visual.md#jalankan-daftar-adegan) menghubungkan fungsi kalimat dengan jenis sambungan. [Rangkaian](../../scripts/aset-bersama/inverium/src/adegan.rs) menjalankan pilihan tersebut. Uji ini memakai transkrip utuh, satu kata unik per film dan awal narasi F0. Nomor frame di bawah memakai **timeline produksi 24 fps**. Waktu kata dibulatkan ke atas supaya bukti tidak muncul lebih awal.

| Transkrip | Jumlah kata | Kata uji | Awal kata, detik | Frame gambar dan awal trek uji |
|---|---:|---|---:|---:|
| Ninja | 2.160 | doctor | 52,16 | 1.252 |
| Zero | 2.093 | ripples | 72,40 | 1.738 |
| Opium | 2.301 | sold | 546,00 | 13.104 |

Pada ketiga percobaan, frame sebelumnya masih memuat keadaan awal. Trek uji memakai aksen tanpa antisipasi. Angka ini menguji penempatan di Inverium. Waktu potongan dan efek asli dapat berbeda.

Pada [contoh reaksi](../../scripts/aset-bersama/inverium/examples/reaksi.rs), dua render Skia CPU sepanjang 144 frame memakai lukisan sama dan transkrip simulasi. Menggeser "api" dari 2 ke 2,5 detik dan "takut" dari 4,5 ke 5 detik memindahkan awal sapuan dari F48 ke F60 dan potongan wajah dari F108 ke F120. Berkas PNG pada F48, F55, F60, F65, F71, F72, F107 dan F108 identik dengan pasangan masing-masing 12 frame kemudian. Uji ini tanpa suara.

[Uji mixer](../../scripts/aset-bersama/inverium/tests/adegan.rs) memakai impuls sintetis pada 80 ms dalam efek 48 kHz. Memotong sumber tepat di puncak membuat impuls hilang karena peredam klik. Menyisakan hingga 5 ms sebelum puncak menjaga impuls tetap terdengar dalam frame bukti. Uji ini memeriksa sinkronisasi. Keterbacaan cerita, kecocokan musik dengan emosi dan keseimbangan narasi tetap memerlukan peninjauan episode.
