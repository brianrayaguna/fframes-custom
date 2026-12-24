# Panduan produksi Geografi

## Cara membaca panduan

Jika dua arahan bertentangan, ikuti urutan ini:

1. Arahan pengguna dan catatan proyek.
2. Isi rekaman narasi, termasuk urutan, jeda, dan durasinya.
3. Kebenaran data, yaitu nama, angka, tahun, batas, dan status wilayah.
4. Kejelasan bukti di layar.
5. Nilai awal dalam panduan ini.

Istilah dan satuan:

- **Nilai awal** adalah angka untuk percobaan pertama. Ubah jika hasil render menunjukkan masalah.
- **Bukti** adalah gambar yang menjawab pertanyaan penonton.
- **Patokan** adalah bentuk yang tetap dikenali saat kamera berubah, misalnya tanjung, kelokan sungai, atau kota.
- **Caption** adalah teks ucapan narator. **Label** adalah nama atau angka pada peta. **Dialog** adalah teks ucapan tokoh.
- Ukuran memakai kanvas 1080 × 1920 piksel. Untuk kanvas 9:16 lain, kalikan ukuran dengan lebar kanvas dibagi 1080.
- Nomor frame adalah frame proyek pada 30 fps dan dimulai dari F0.

## Pilih gambar dari narasi

Untuk setiap kalimat, catat empat hal: kata pemicu, bukti yang sudah terlihat, tindakan berikutnya, dan saat akibatnya terbaca. Beberapa kalimat boleh memakai satu adegan jika pertanyaannya sama.

| Isi narasi | Gambar | Periksa |
|---|---|---|
| Jumlah penduduk | Tampilkan bangunan dan warga di permukiman. Naikkan angka sampai nilai yang disebut narator. | Warga berada di darat. Kata pembatas seperti "hampir" tetap ada. Ikon tidak dikira sebagai hitungan orang. |
| Perjalanan atau pengiriman | Ikuti satu kendaraan dari asal ke tujuan. Tunjukkan barang berpindah ke penerima. | Asal, arah, tujuan, dan penerima dikenali tanpa caption. |
| Perbandingan luas | Tampilkan kedua wilayah pada skala dan proyeksi setara luas yang sama. | Luas cocok dengan data sumber. |
| Perubahan batas | Pertahankan sudut kamera dan garis pantai. Ubah garis batas dan tampilkan tahunnya. | Klaim, kendali, tanggal penandatanganan, dan tanggal berlaku dibedakan. |
| Angka yang sulit dibayangkan | Tampilkan satuannya, lalu bandingkan dengan benda yang dikenal pada skala yang sama. | Bagian yang diperbesar diberi tanda. |
| Dua istilah yang sering tertukar | Tampilkan dua cakupan dari posisi kamera yang sama. | Setiap istilah punya bukti sendiri. |
| Kesepakatan dua pihak | Tampilkan kedua pihak, syaratnya, lalu perubahan pada peta. | Penonton dapat menunjuk siapa yang memutuskan dan apa yang berubah. |
| Mekanisme yang terlalu kecil di peta | Tunjukkan letaknya, peragakan pada latar tetap, lalu kembali ke peta. | Gerak benda tidak tercampur dengan gerak kamera. |
| Wujud asli bangunan, dokumen, atau saksi | Sisipkan foto. Hubungkan foto dengan lokasinya. | Foto memberi informasi yang tidak ada pada ikon. |

Aturan urutan:

- Jika narator sudah menyebut hasilnya, tunjukkan cara hasil itu tercapai.
- Jika jawabannya mengejutkan, sembunyikan bukti sampai narator mengucapkan kata penentunya.
- Jika penonton perlu membandingkan dua nilai, tahan nilai pertama sampai nilai kedua terbaca.
- Jika narator menyebut daftar yang harus dihitung, tambahkan objek satu per satu dan pertahankan objek sebelumnya.
- Tutup dengan gambar yang menjawab pertanyaan pembuka.

### Contoh satu kalimat

Narasi: "Sejak jembatan itu dibuka, warga tak perlu menunggu air surut."

| Pertanyaan penonton | Adegan |
|---|---|
| Mengapa warga dulu menunggu? | Tahan kamera di tepi sungai. Tampilkan warga menunggu saat air tinggi. Ganti penanda waktu. Tampilkan warga menyeberang pada tinggi air yang sama. Pakai satu batu sebagai patokan tinggi air. |
| Ke mana warga bisa pergi sekarang? | Tampilkan kedua permukiman dan penyeberangan lama. Ikuti satu warga lewat jembatan sampai tujuan. |

Jangan tampilkan lama waktu yang dihemat jika sumbernya tidak ada.

### Bandingkan dua masa

1. Samakan proyeksi dan skala kedua peta.
2. Cocokkan sedikitnya tiga patokan yang tidak berubah di sekitar wilayah pembanding.
3. Jika ketiganya cocok, tumpuk kedua peta. Jika tidak, tampilkan kedua peta terpisah dengan tahun masing-masing.
4. Cantumkan tahun dan sumber peta. Beri label "rekonstruksi" pada garis yang bukan berasal dari arsip.

## Tentukan kamera

Pakai baris pertama yang cocok:

| Urutan | Kondisi | Kamera |
|---|---|---|
| 1 | Penonton membandingkan luas, batas, atau dua angka | Tahan sudut dan skala. |
| 2 | Tokoh sedang bereaksi atau berdialog dan semua penutur terlihat | Tahan bingkai. Bedakan penutur lewat gerak dan letak dialog. |
| 3 | Bukti berikutnya tertutup atau berada di luar bingkai | Ubah sudut atau jarak sampai bukti terlihat. |
| 4 | Bukti terlalu kecil untuk dibaca | Dekati lokasinya. |
| 5 | Narasi menjelaskan jarak atau hubungan dua tempat | Mundur sampai kedua tempat terlihat, lalu ikuti rutenya. |
| 6 | Tidak ada kondisi di atas | Tahan kamera. Gerakkan pelaku atau benda. |

### Terbang di atas medan

1. Tentukan bingkai awal dan bingkai akhir sebelum lintasannya.
2. Pertahankan satu patokan di layar selama kamera bergerak.
3. Hitung mundur dari kata yang harus dipahami. Kamera tiba sebelum kata itu diucapkan, kecuali jika adegan perlu menahan kejutan.
4. Jika lintasan melewati bidang kosong yang panjang, potong langsung ke peta lokal. Samakan letak tujuan pada kedua gambar.
5. Tahan kamera di tujuan sampai akibatnya terbaca.

Untuk medan 3D, ikuti [kamera, medan, dan koordinat tekstur](../../../../skills/fframes-video/references/3d.md#camera-paths-and-terrain) serta [cahaya dan bahan](../../../../skills/fframes-video/references/3d.md#lighting-and-tone-mapping). Tampak atas tetap membawa distorsi proyeksi peta dasarnya. Jangan hitung luas dari jumlah piksel pada proyeksi yang tidak setara luas.

### Ikuti satu perjalanan

- Pakai satu kendaraan dan satu muatan yang bentuknya mudah dikenali.
- Tahan kamera saat kendaraan berbelok jika penonton perlu melihat penghalang jalur langsung. Mundurkan kamera jika penghalang itu berada di luar bingkai.
- Pertahankan arah gerak di layar saat sudut berganti. Jika arahnya harus berbalik, tampilkan kedua ujung perjalanan lebih dahulu. Jangan membalik peta.
- Cocokkan posisi muatan pada frame sebelum dan sesudah potongan.
- Beri label "rute perkiraan" jika datanya bukan rute sebenarnya.
- Beri label waktu jika perjalanan dipersingkat dan lamanya memengaruhi kesimpulan.

## Susun lapisan peta

| Lapisan | Aturan | Periksa pada awal, tengah, dan akhir gerak |
|---|---|---|
| Permukaan: citra, batas, rute, nama wilayah | Pakai satu proyeksi dan satu transformasi. | Batas dan tulisan bergerak bersama daratan. |
| Benda di lokasi: kendaraan, gedung, tokoh | Tempatkan pada koordinat peta. Sesuaikan ukuran dan bayangannya dengan jarak kamera. | Kaki, roda, dan lambung menyentuh permukaan. |
| Label tegak | Proyeksikan pangkalnya dengan `camera.project`. Batasi ukurannya dengan `camera.pixel_size`. | Pangkal label tetap di lokasinya. |
| Depan kamera: awan, jam, judul besar | Atur jaraknya dari kamera. Pakai `Geometry::text` jika sisi huruf perlu terlihat. | Benda di depan tidak menutupi bukti. |
| Layar: caption dan legenda | Gambar setelah adegan 3D dan efek kamera. | Posisi, ukuran, dan ketajaman tetap. |

`camera.project` tidak mendeteksi benda yang tertutup medan. Jika bukit harus menutupi label, tempatkan label di dalam adegan 3D. Menggeser dan memperbesar satu grup SVG tidak menghasilkan perubahan perspektif.

### Ukuran dan warna

| Unsur | Nilai awal | Periksa |
|---|---|---|
| Garis penunjuk | Lebar 3 px | Garis tidak menutupi garis pantai. |
| Titik lokasi | Diameter 16 px | Titik terlihat saat kamera mundur. |
| Pembagi layar | Lebar 14 px, pusat x = 540 | Kedua peta memakai skala yang sama. |

- Pakai satu warna untuk satu pihak sepanjang episode. Tambahkan nama, ikon, atau pola agar pihak itu dikenali tanpa warna.
- Bedakan kecerahan laut dan daratan sampai garis pantai terbaca.
- Pertahankan arah cahaya saat membandingkan wilayah. Ubah arah cahaya hanya jika narasi membahas siang dan malam.
- Bedakan elevasi permukaan, genangan saat ini, dan risiko banjir. Tulis asumsi pada simulasi.

## Tulis caption dan teks lain

### Caption

| Pengaturan | Nilai awal |
|---|---|
| Font | Inter SemiBold, putih, bayangan gelap lembut, tanpa kotak |
| Ukuran | 53 px untuk semua caption. Tinggi huruf seperti h, d, dan l menjadi sekitar 39 px pada hasil render. |
| Posisi | Pusat horizontal x = 540. Garis dasar y = 1386. |
| Isi | Satu sampai lima kata per frasa |
| Masuk | Opasitas naik selama 4 frame |

Kunci garis dasar, bukan pusat teks. Huruf berekor seperti g, p, dan y menambah sekitar 11 px di bawah garis dasar. Tambahan itu bukan perubahan ukuran font.

- Ganti caption saat narator berganti frasa. Pergantian gambar tidak mengatur pergantian caption.
- Satukan kata depan dengan tempatnya, angka dengan satuannya, kata pembatas seperti "hampir" dengan angkanya, dan kata sangkal dengan kata kerjanya.
- Hilangkan frasa lama saat frasa baru masuk.
- Jika belum ada penanda waktu, pakai nilai awal 0,5 detik untuk satu kata, 0,8 detik untuk dua kata, 1,1 detik untuk tiga kata, 1,4 detik untuk empat kata, dan 1,6 detik untuk lima kata. Angka ini berasal dari caption Geoverum berbahasa Indonesia.
- Jika frasa lebih lebar dari 860 px, pecah di jeda ucapan. Jangan kecilkan hurufnya.
- Tampilkan nilai akhir sebuah angka paling lambat saat narator menyebutnya.

### Label, judul, dan dialog

| Teks | Tinggi tinta awal | Aturan |
|---|---|---|
| Nama daerah | 28 sampai 39 px, Montserrat Bold | Jika tidak muat, pindahkan ke ruang kosong dan beri garis penunjuk. |
| Judul | 72 sampai 121 px, Montserrat ExtraBold | Jangan tutupi patokan. |
| Angka utama | 80 sampai 111 px | Letakkan satuan di sebelah angka. |
| Dialog | 41 sampai 60 px per baris | Letakkan dekat penutur. Sembunyikan caption narator selama tokoh berbicara. |

Jangan tampilkan kalimat yang sama pada peta, dialog, dan caption secara bersamaan. Beri label "dramatisasi" pada dialog rekaan yang dapat dikira kutipan sejarah.

### Naskah yang masih bisa diubah

- Sebut pelaku dan tindakannya. Pakai satu nama untuk satu tempat.
- Ulangi nama pelaku jika "mereka" dapat merujuk ke dua pihak.
- Pisahkan kalimat yang memuat dua hubungan sebab akibat.
- Pertahankan "hampir", "diperkirakan", dan "menurut" beserta sumbernya.

Contoh: ubah "Pembangunan jembatan memberikan kemudahan akses bagi masyarakat" menjadi "Sekarang warga bisa menyeberang saat air pasang". Jika rekaman sudah final, pertahankan ucapannya.

## Atur akting dan lelucon

- Arahkan pupil tokoh ke penyebab sebelum alis atau badannya bereaksi.
- Saat benda berpindah tangan, tampilkan genggaman sebelum benda terangkat. Ikuti [aturan tokoh bersendi](../../../../skills/fframes-video/references/3d.md#articulated-objects).
- Tahan sasaran di layar sampai akibat tindakan terbaca.
- Pakai lelucon hanya jika lelucon itu menjelaskan hubungan antarpihak. Jangan membuat lelucon tentang korban.

## Arahkan suara

| Kondisi | Tindakan |
|---|---|
| Tokoh menoleh karena sebuah bunyi | Mulai bunyi sebelum sumbernya terlihat. |
| Kemunculan benda harus mengejutkan | Mulai bunyi saat benda terlihat. |
| Satu tindakan melintasi beberapa sudut | Teruskan bunyi yang sama. |
| Adegan pindah masa | Hentikan bunyi adegan lama sebelum perpindahan. |
| Tokoh menjawab dan konsonannya tertutup musik | Turunkan musik selama jawaban. |
| Narator menyebut jumlah korban | Jangan beri efek suara pada tiap angka. |
| Narator diam | Pertahankan jeda rekaman. Tambahkan bunyi hanya jika ada tindakan yang terlihat. |

### Tempatkan bunyi di fframes

1. Tandai narasi dengan `AudioTrack::voice()`. Pakai `duck_under_voice()` pada musik jika ucapan tertutup.
2. Potong klip narasi yang memuat jeda panjang. `duck_under_voice()` mengikuti rentang klip, sehingga jeda di dalam klip tetap menurunkan musik.
3. Untuk bunyi kontak, kurangi waktu kontak dengan jarak aksen dari awal berkas. Contoh: kontak pada F150 jatuh di detik 5. Jika aksen berada 0,08 detik dari awal berkas, mulai trek pada detik 4,92.
4. Jika berkas memakai `offset` atau `rate`, ikuti [rumus waktu aksen](../../../../skills/fframes-video/references/audio.md#timing-an-accent).
5. Jika adegan [bertumpang tindih](../../../../skills/fframes-video/references/api.md#video-and-scene), hitung waktu trek dari awal video.

## Periksa hasil

1. Render bagian tersulit beserta frame sebelum dan sesudahnya. Pakai `strip` untuk lintasan dan `frame` untuk titik kontak.
2. Putar tanpa suara dan tanpa caption. Tunjuk asal, arah, tujuan, dan akibatnya. Jika salah satunya tidak terlihat, perbaiki gambar.
3. Dengarkan tanpa gambar, lalu dalam mono. Periksa nama, angka, pergantian penutur, dan akhir kata.
4. Periksa frame sebelum, saat, dan sesudah gerak tercepat. Cari lompatan posisi, label tertutup, batas bergeser, dan teks ganda.
5. Putar hasil ekspor pada kecepatan normal di layar ponsel. Periksa caption pada latar paling terang.
6. Cocokkan lokasi, tahun, satuan, legenda, dan status wilayah dengan sumber.
7. Jalankan `audio analyze`. Jika proyek tidak menetapkan target, pakai −14,5 LUFS terintegrasi. Jaga puncak sejati hasil enkode di bawah −1 dBTP.
8. Bandingkan durasi gambar dan audio sampai akhir.

Perintah `inspect` mencari kesalahan teknis. Perintah itu tidak menilai apakah penonton memahami perjalanan.
