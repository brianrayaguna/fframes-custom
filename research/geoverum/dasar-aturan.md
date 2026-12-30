# Asal aturan Geoverum

Kolom "Dasar" menunjukkan sumber keputusan dalam [panduan produksi](../../.agents/skills/geoverum/references/panduan.md). Kode video merujuk ke [daftar adegan pembanding](README.md#video-standar).

| Kode | Arti |
|---|---|
| W, S, B, G, V | Hawaii, salju, Belanda, Great Lakes, Virginia |
| F, D, H | Florida, Dingo Fence, Halifax |
| T | Syarat teknis, ketepatan data, keterbacaan, izin, atau pemeriksaan hasil |
| P | Pilihan produksi Geoverum |

Semua video memakai 30 frame per detik. G184 berarti frame 184 di Great Lakes. Di kolom `urutan` pada [data teknik](data/teknik.csv), F menandai nomor frame untuk video pada baris itu.

Teknik yang hanya terlihat dalam satu video menjadi pilihan. [Metode analisis](../../.agents/skills/geoverum/references/analisis.md#kapan-temuan-menjadi-aturan) menetapkan jumlah contoh untuk menentukan nilai awal dan rentang. [Aturan bersama](../../.agents/bersama/produksi.md) mengatur waktu jawaban, caption, suara, dan ekspor.

## Susun cerita dan pilih gambar

| Keputusan | Dasar | Bukti atau alasan |
|---|---|---|
| Memilih pembuka dan penutup sesuai narasi | Semua video, P | Dalam [susunan cerita](README.md#susunan-cerita), video salju membuka dengan akibat, Belanda dengan dua nama, dan Virginia dengan tiga pasang wilayah. Great Lakes dan video salju menampilkan kembali kata kunci pembuka. Hawaii berakhir dengan pendaratan pesawat. Jika cerita berakhir pada masa lampau, Geoverum mempertahankan peta pada masa itu. |
| Membandingkan ukuran dengan bentuk yang dikenal | W, G, D | Contohnya tampak pada W59 hingga W722, G184 hingga G1363, dan D289 hingga D534. |
| Menguji dugaan | S, B, V, T | Calon di kutub dicoret. Tanda sama dengan berubah pada B141 hingga B153. Tanda silang muncul pada V1456. Panah, tujuan kamera, dan nomor terakhir bisa mengungkap jawaban sebelum waktunya. |
| Membandingkan dua nama atau memilih satu wilayah | B, V, G | B31 hingga B153 membandingkan dua nama. B851 hingga B987 menunjukkan dua provinsi. Satu pasangan menonjol pada V78 hingga V304, satu danau pada G1050. |
| Menandai perubahan zaman atau kekuasaan | V, F, B, H | Batas berubah pada V388 hingga V2118. Florida memakai peta kertas dan perubahan warna. Satu istilah tetap terlihat pada B1573. Halifax menampilkan tahun yang berganti. |
| Mengikuti perjalanan hingga akibatnya terlihat | W, S, G, B, H | Lempeng bergerak pada W841 hingga W1337, tetes air berubah pada S1916 hingga S1935, dan jalur air menyala pada G1980 hingga G2100. Kamera juga mengikuti kapal, pohon, atau kereta. Hawaii dan Halifax berakhir dengan tindakan di lokasi. |
| Menjelaskan nama atau syarat yang kurang | B, S | Arti nama tertulis pada lembar peta di B365 hingga B444. Ikon melengkapi persamaan di S621 hingga S719. Masing-masing teknik terlihat di satu video. |
| Menyesuaikan gambar dengan jenis angka | F, D, H, T | Florida menampilkan tiga harga lalu mencoret utang. Dingo Fence membandingkan kecepatan. Halifax menampilkan angka korban pada latar gelap tanpa lelucon. |
| Mendekati kota untuk memperlihatkan kejadian | S, H | Kamera mendekati Aomori. Pada H557 hingga H798, pelabuhan terlihat sebelum ledakan. |
| Membedakan petunjuk, jawaban, dan waktu baca | S, W, T, P | [Jepang mulai memutih pada S866](README.md#waktu-gambar-dan-ucapan), sebelum kata jawaban pada S875. Di W461 angka mulai muncul, tetapi nilai akhir baru terbaca di W494. Geoverum memeriksa kapan penonton bisa mengenali jawaban, termasuk dari arah kamera dan caption. |
| Mengatur gerak tiap lapisan | W, S, G, P | Sumber magma menyala pada W993 saat kamera masih bergerak sampai W1009. Pada irisan berikutnya, sumber tetap saat lempeng bergerak. Tetes berubah di lereng pada S1916. Di G1189, angka mulai muncul sebelum sapuan selesai pada G1192. [Latihan lima pulau](../../.agents/skills/geoverum/references/contoh.md#lima-pulau-dalam-satu-bidikan) memakai waktu rekaan untuk menguji gerak terpisah. |

## Kepadatan, daftar dan angka

| Keputusan | Dasar | Bukti atau alasan |
|---|---|---|
| Melanjutkan bidikan sambil memperbarui penanda | Semua video | [383 kejadian](data/kejadian.csv) menghasilkan 375 selang dengan median 1,5 detik dan kuartil 1 dan 2 detik. Pada G184 hingga G337, nomor, nama, dan sorotan bergantian di peta yang sama. |
| Memeriksa jeda panjang dan pergantian caption | T | Sepuluh selang melebihi 3 detik. [Detektor potongan](README.md#pemeriksaan-potongan) bisa melewatkan perubahan informasi dalam satu bidikan. |
| Memulai gerak petunjuk sebelum kata pemicu | Semua video, T | Median selisih [55 pasangan](README.md#waktu-gambar-dan-ucapan) adalah 5 frame sebelum kata, dengan kuartil 3 dan 8 frame. Jawaban tetap mengikuti waktu ucapan. |
| Menomori kelompok dengan cepat | W, G | Pada W59 hingga W90 dan G184 hingga G221, median 11 selang antarnomor adalah 2 frame. Rentangnya 1 sampai 3 frame. |
| Menyesuaikan penanda dengan nama yang diucapkan | G, B | Pada G221 hingga G297 dan B1098 hingga B1149, median 6 selang adalah 21 frame. Rentangnya 15 sampai 26 frame. G263 memakai garis penunjuk. |
| Mengikuti kalimat setelah daftar | G, V, B, T | Di G337 kelima danau menyala bersama. Di V304 hanya Virginia yang menonjol. Di B987 satu nama menggantikan dua label provinsi. Pada G221 hingga G297, nama yang sudah disebut tetap terlihat. Satu nama bersama tidak membuktikan bahwa batas administratif hilang. |
| Menandai panjang dan luas | W, D, G, T | Hawaii dan Dingo Fence memakai garis ukur. Di Hawaii garis mulai terlihat pada W458. Salinan kepulauan berpindah pada W631 hingga W722. Kontur negara mengelilingi danau pada G1219 hingga G1363. Salinan perlu tanda dan skala yang jelas. |
| Membandingkan tinggi dengan orang atau bangunan | S, G | S1348 hingga S1490 membandingkan tinggi salju. G615 hingga G954 menunjukkan area yang tertutup air. Kedalaman air terlihat di kaki seseorang pada G954 hingga G1049. |
| Menyisakan waktu baca setelah angka berhenti | W, S, G, D, H | Tiga penghitung di W461 hingga W494, S549 hingga S583, dan G1189 hingga G1237 memiliki median durasi 34 frame dan rentang 33 sampai 48 frame. [Waktu baca](README.md#angka-dan-pembanding) dihitung terpisah. Angka juga bertambah bertahap di Dingo Fence dan Halifax. |
| Menampilkan nilai dan satuan di lokasi | S, G, T | Ukuran terlihat di beberapa prefektur dan di samping gelombang pada G1641. Pembulatan bisa menampilkan angka akhir terlalu cepat. |
| Memeriksa batas, proyeksi, status, konversi, rute, dan skala | T | S1375 dan S1490 menunjukkan tinggi yang sama dalam meter dengan dua nilai berbeda dalam satuan kaki. |

## Latar, peralihan dan kamera

| Keputusan | Dasar | Bukti atau alasan |
|---|---|---|
| Memilih latar untuk kilas balik | V, F, D, H, B | Virginia mempertahankan citra saat tahun berubah. Empat video lainnya memakai peta kertas atau peta berwarna redup. Semua video memakai citra satelit untuk menunjukkan lokasi. |
| Memperlihatkan lokasi atau memisahkan bentuk dari latar | D, H, W, S, G | Citra kota dan lahan menunjukkan kejadian setempat. Kisi biru memperjelas bentuk dingo dan kontur danau pada G1094 hingga G1192. |
| Memilih sudut yang menjelaskan letak atau ukuran | S, W, T | Bola Bumi memperlihatkan kedua kutub pada S149 hingga S451. Irisan dasar laut menunjukkan sumber magma pada W841 hingga W1337. Tiga cuplikan jalan pada S1178 hingga S1276 memperlihatkan ketebalan salju. |
| Menjaga hubungan dengan peta saat sudut berubah | W, S, G | Nama pulau dan arah lempeng tetap terlihat. Ukuran salju bertahan saat cuplikan berganti. G954 dan G1430 memakai lingkaran untuk memperlihatkan sudut lain. |
| Menahan garis pembagi agar dua sisi bisa dibandingkan | B, D, H | Contohnya terlihat pada B31 hingga B86, D534, serta H891 hingga H903. Di video Belanda, kedua nama tetap terlihat ketika panel menyatu. |
| Mengganti latar sambil mempertahankan posisi subjek | G, V, T, P | Dua sapuan berlangsung 8 frame, masing-masing dari G1184 hingga G1192 dan V2110 hingga V2118. G1192 dan V2118 adalah frame pertama tanpa garis. Durasi ini hanya berlaku sebagai nilai awal jika penyunting memilih sapuan. `clipPath` membatasi latar baru. Caption berada di lapisan terpisah. |
| Memilih potongan langsung atau perpindahan kamera | P, T | Geoverum mempertahankan lintasan jika jarak atau hambatan membantu menjelaskan kejadian. Jika letak tujuan sudah jelas, penyunting boleh memotong langsung. Saat memilih foto atau rekaman, penyunting memeriksa lokasi dan waktu agar angka merujuk pada gambar yang benar. |
| Memotong di tengah gerak cepat | F, D, H, S, V | Potongan terlihat pada F1681, D1559, H262, S149, dan V400. Dua contoh di Florida dan Dingo Fence memberi nilai awal 10 frame sebelum potongan dan 18 frame sesudahnya. |
| Mengubah jarak kamera sesuai kebutuhan | Semua video, T | Median [277 gerak](data/gerak.csv) adalah 34 frame dengan kuartil 22 dan 51 frame. Dingo Fence dan Great Lakes memperbesar detail di dalam lingkaran. Skala relatif perlu dijaga selama perbandingan. |
| Mengganti resolusi saat kamera bergerak | H, D | Kamera mendekati kota selama 92 frame pada H557 hingga H649. Gerak menjauhi lahan berlangsung 91 frame pada D289 hingga D380. Citra berganti pada D331. Tiap arah punya satu contoh. |
| Menahan kamera selama dialog | F, T | Tokoh berbicara di darat. Kamera mendekati wajah penutur saat ia bereaksi. |
| Mengaburkan lapisan yang bergerak cepat atau latar diagram | F, D, H, S, T | Gambar menjadi kabur saat kamera bergerak cepat. Pada S621 hingga S780, peta di belakang diagram juga kabur. Patokan, tepi citra, dan pencahayaan medan 3D perlu diperiksa sepanjang gerak. |

## Peta, benda dan tokoh

| Keputusan | Dasar | Bukti atau alasan |
|---|---|---|
| Memenuhi bingkai dengan citra dan menyisakan ruang untuk teks | W, S, B, G, V, T | W33, S1053, B939, G271, dan V149 memperlihatkan latar satelit. Pada W512, angka mengikuti kemiringan garis ukur. Caption tetap mendatar di bawahnya. |
| Menyorot wilayah lalu memudarkan sorotan | W, S, G, F, H | Dalam [10 sorotan](README.md#bingkai-tegak-dan-sorotan-wilayah), median waktu menuju puncak adalah 2,5 frame dengan rentang 2 sampai 4 frame. Median waktu memudar adalah 17,5 frame dengan rentang 11 sampai 26 frame. Pembulatan menghasilkan 3 dan 18 frame. |
| Mempertahankan relief dan batas terang | F, D, H, G, V, W, B, T | Nama dan bendera membantu membedakan pihak yang terlibat. Di Hawaii dan Belanda, lingkaran atau garis penunjuk menandai daerah kecil. |
| Memilih warna awal | H, F | Sampel Halifax mencakup laut dalam `#195465`, laut dangkal `#2C717E`, dan merah `#923520`. Sampel Florida mencakup biru `#109ABC`, oranye `#DB7E11`, serta hijau `#3EC38B` atau `#29A027`. |
| Memisahkan peta, benda, label tegak, dan teks layar | T | Satu proyeksi menjaga rute dan batas tetap sejajar. `camera.project` dan `camera.pixel_size` mengatur posisi dan ukuran label. Untuk menentukan apakah medan menutupi label, perender perlu menghitung kedalaman. |
| Memilih subjek dan memperlihatkan akibat tindakan | W, B, G, V, F, D, H | Bentuk dan batas wilayah menjadi subjek di W, B, G, dan V. Aksi benda terlihat di F, D, H, W, dan V. Ayunan kapak pada H84 hingga H118 memberi satu contoh ancang-ancang 8 frame dan jeda 16 frame sebelum pohon miring. Benturan di V351 hingga V355 jauh lebih singkat. |
| Mengulang ikon untuk memperlihatkan sebaran | B, G, V, T | Ikon menandai kota dan penduduk di Belanda, kapal dan penduduk di Great Lakes, serta kegiatan ekonomi di Virginia. Jumlah ikon belum tentu sama dengan jumlah objek. |
| Menjaga detail pada jarak dekat | F, D, H, T, P | Ukuran benda di ketiga video membuatnya bisa dikenali tanpa label. T mencakup rujukan foto, izin model, proporsi, cahaya, bayangan, dan pemeriksaan ukuran penuh. P mencakup larangan bentuk dasar polos dan bagian "Lengkapi detail". |
| Memakai lelucon untuk memperlihatkan reaksi | F, D, S, P | Florida memberi wajah pada negara. Dingo Fence memakai mata besar dan adegan pencarian. Di video salju, mata bergerak saat salju menumpuk. Penyunting memilih urutan tatapan dan kejadian sesuai apa yang perlu diketahui penonton lebih dulu. |

## Teks, suara dan pemeriksaan

| Keputusan | Dasar | Bukti atau alasan |
|---|---|---|
| Membatasi caption Indonesia menjadi satu atau dua kata | P, T | Batas ini berlaku untuk produksi Geoverum. [Caption sumber](README.md#teks) juga memuat frasa yang lebih panjang. Pemenggalan mengikuti makna, kata sangkal, dan waktu ucapan. |
| Memilih huruf, ukuran, dan posisi | Semua video, T | Median delapan video menunjukkan tinggi huruf sekitar 39 piksel dan garis dasar di y = 1385. Caption pada F, D, dan H mencapai opasitas penuh dalam sekitar 4 frame. Inter SemiBold 53 piksel dan pusat x = 540 merupakan pilihan teknis. |
| Menyorot kata aktif | Semua video | Enam video memakai teks putih. S dan H mewarnai kata aktif dengan kuning. Sampel `#EBD24F` berasal dari H. |
| Menampilkan judul dan pertanyaan | F, D, H, G, S | F, D, H, dan G memakai judul timbul. H8 dan D246 memberi dua contoh satu huruf per frame. Kata kunci pembuka muncul lagi di akhir S dan G. |
| Membedakan angka, label, dan tahun | Semua video, T | W, S, G, D, dan H menonjolkan angka. Pada S1401, angkanya kuning dan satuannya putih. Label memakai alas pada S417 dan B1104. Tahun muncul di F, H, S, dan V. Pada H858 hingga H927, tanggal bertumpuk dengan caption. |
| Memisahkan dialog tokoh dan narasi | F, B, T | Florida memakai huruf miring untuk dialog. Pada B1375 hingga B1560, balon percakapan muncul saat narator masih berbicara. Posisi teks dan penyuntingan naskah mengikuti kebutuhan keterbacaan. |
| Menentukan kenyaringan jika target belum ditetapkan | Semua video, T | [Median delapan campuran](README.md#suara) adalah −14,5 LUFS. Batas puncak keluaran mengikuti [panduan audio](../../.agents/bersama/audio.md). |
| Menyesuaikan bunyi dengan gerak | W, G, S, V, B, T | Gemuruh mengikuti pembentukan gunung. Bunyi air berlanjut saat benua berganti. Aksen pendek menyertai perubahan tetes air, benturan, dan kemunculan kincir. Ketukan yang terlalu rapat bisa menutupi ucapan. |
| Memberi bunyi pada penghitung, benda, dan lingkungan | P, H, T | P mencakup ketukan, perubahan nada, arah bunyi, dan suasana. Tingkat suara rendah pada H796 hingga H799, lalu naik pada H800. Aturan untuk angka korban melarang efek bunyi. |
| Mengatur campuran di fframes | T | `voice()` menandai narasi. `duck_under_voice()` menurunkan volume musik selama narasi. `suara::count` menyelaraskan ketukan dengan angka. Tingkat suara lingkungan diatur sekitar 13 dB di bawah narasi. Pemisahan klip perlu diperiksa agar waktu ucapan dan jeda tetap sama. |
| Menjaga bukti tetap terlihat | P, T | Jika perbandingan memerlukan peta yang diam, penyunting boleh memindahkan caption untuk satu kelompok frasa. Untuk menilai gerak yang mengganggu, penyunting membandingkan dua pemutaran dengan rekaman yang sama dan satu gerak dimatikan. |
| Membuat sampul dan memeriksa hasil | P, T | P mencakup seluruh aturan sampul. T mencakup pemeriksaan akhir, termasuk posisi peta saat latar berganti dan waktu baca pada kecepatan normal. |
