# Panduan produksi Geografi

Baca [aturan produksi bersama](../../../bersama/produksi.md) lebih dahulu. Berkas itu memuat urutan prioritas, satuan, waktu bunyi, dan pemeriksaan umum. Panduan ini hanya memuat aturan khas Geografi.

Istilah tambahan:

- **Kejadian** adalah satu perubahan di layar yang menambah informasi.
- **Dunia visual** adalah jenis latar, misalnya citra satelit atau peta kertas.
- **Patokan** adalah bentuk yang tetap dikenali saat kamera berubah, misalnya tanjung atau kota.
- **Dialog** adalah teks ucapan tokoh.

## Susun cerita

| Bagian | Aturan |
|---|---|
| Pembuka | Tampilkan kejanggalan, lalu ajukan pertanyaannya. Contoh: wilayah seharga $0 atau pohon yang dikirim ke negara lain. |
| Masa lampau | Ganti dunia visual saat cerita mundur ke masa lampau. |
| Tengah | Tunjukkan pelaku, tindakan, lalu akibatnya pada peta. |
| Penutup | Kembali ke tempat atau benda dari pembuka. Tampilkan keadaannya sekarang. |

### Jaga kepadatan

- Beri setiap frasa satu kejadian. Nilai awal jarak antarkejadian adalah 1,5 detik.
- Jika tidak ada kejadian selama 3 detik, periksa alasannya. Tahan gambar hanya jika penonton sedang membaca, membandingkan, atau menyimak dialog.
- Mulai kejadian sekitar 7 frame sebelum kata terkait.
- Jika jawabannya mengejutkan, tahan gambarnya sampai narator mengucapkan kata penentunya.

## Pilih gambar dari narasi

Untuk setiap frasa, catat kata pemicu, kejadian, dan akibat yang harus tetap terlihat.

| Isi narasi | Gambar |
|---|---|
| Nama wilayah | Nyalakan wilayahnya, lalu tampilkan nama atau bendera. |
| Daftar wilayah | Nyalakan satu per satu. Pertahankan wilayah sebelumnya. |
| Harga atau utang | Tempelkan label harga. Coret angkanya saat lunas. |
| Jarak atau panjang | Gambar garisnya sambil menaikkan angka sampai nilai akhir. |
| Dua ukuran | Bagi layar. Tahan nilai pertama sampai nilai kedua terbaca. |
| Ukuran atau kecepatan benda | Letakkan di samping benda yang dikenal. |
| Pengiriman atau perjalanan | Gerakkan satu benda di sepanjang rute sampai tujuan. |
| Konflik dua pihak | Pertemukan tokohnya di lokasi. Beri dialog pendek. |
| Kejadian besar di satu kota | Turun ke citra kota, tampilkan kejadiannya, lalu mundur untuk menunjukkan jangkauannya. |
| Korban | Tampilkan angka satu per satu pada kartu gelap. Jangan pakai lelucon. |
| Tahun yang berulang | Gerakkan kalender atau angka tahun. |

Pilih baris yang cocok dengan narasi. Tidak semua baris harus dipakai.

### Jaga ketepatan data

- Samakan skala kedua peta saat membandingkan jarak. Pakai proyeksi setara luas saat membandingkan luas. Jangan hitung luas dari piksel peta biasa.
- Bedakan klaim, kendali, tanggal penandatanganan, dan tanggal berlaku.
- Cocokkan data batas dengan tahun ceritanya. Data provinsi Natural Earth di koleksi lokal masih menggabungkan Kalimantan Utara dengan Kalimantan Timur.
- Pertahankan kata seperti "hampir" dan "diperkirakan" di dekat angkanya.
- Jika tinggi, jarak, atau ukuran benda diubah agar terbaca, tulis keterangan seperti "Tinggi dilebihkan" atau "Tidak sesuai skala" di bawah caption.
- Beri label "rute perkiraan", "rekonstruksi", atau "dramatisasi" jika gambar dapat dikira data atau kutipan asli.

## Pilih dunia visual

| Dunia | Pakai untuk |
|---|---|
| Citra satelit luas | Pertanyaan, letak, hubungan antartempat, dan penutup |
| Peta kertas atau peta berwarna redup | Masa lampau |
| Citra kota atau lahan | Bukti dan kejadian di satu tempat |
| Lokasi di darat | Dialog dan konflik tokoh |
| Latar polos bergaris | Penjelasan satu benda atau hewan |
| Bola Bumi | Gejala seukuran samudra atau seluruh Bumi |
| Irisan laut, tanah, atau isi Bumi | Sebab yang berada di bawah permukaan |

Pertahankan letak dan bentuk wilayah saat dunia berganti agar penonton tetap mengenali tempatnya.

### Pindah dunia

1. Mulai gerak kamera pada gambar lama.
2. Kecilkan atau geser gambar sampai kabur. Nilai awalnya 10 frame.
3. Potong ke dunia baru di tengah gerak.
4. Lanjutkan gerak ke arah yang sama selama sekitar 18 frame, lalu berhenti pada tujuan.

## Gerakkan kamera

Pakai baris pertama yang cocok:

| Urutan | Kondisi | Kamera |
|---|---|---|
| 1 | Penonton membandingkan luas, batas, atau angka | Tahan sudut dan skala. |
| 2 | Tokoh berdialog | Tahan bingkai. Potong ke wajah penutur saat reaksinya penting. |
| 3 | Narator menyebut tempat baru | Geser atau dekati tempat itu sambil menyalakannya. |
| 4 | Bukti terlalu kecil | Turun ke citra yang lebih rinci. |
| 5 | Akibatnya meluas atau tempat kedua muncul | Mundur sampai semuanya terlihat. |
| 6 | Tidak ada kondisi di atas | Tahan kamera. Gerakkan benda. |

| Gerak | Nilai awal |
|---|---|
| Gerak biasa antartempat | 29 frame. Rentang 20 sampai 44 frame. |
| Turun dari wilayah ke kota | 92 frame. |
| Mundur dari lahan ke benua | 91 frame dalam dua tahap. |

- Percepat di awal dan perlambat menjelang tujuan. Pakai kabur gerak hanya saat kamera atau benda bergerak cepat.
- Siapkan citra yang lebih rinci untuk kamera dekat. Ganti citra di tengah gerak dan samakan letaknya.
- Pertahankan satu patokan di layar. Periksa bahwa tepi citra tidak masuk bingkai.
- Untuk medan 3D, ikuti [kamera dan medan](../../../../skills/fframes-video/references/3d.md#camera-paths-and-terrain) serta [cahaya dan bahan](../../../../skills/fframes-video/references/3d.md#lighting-and-tone-mapping).

## Bangun peta

### Wilayah menyala

| Tahap | Nilai awal |
|---|---|
| Naik ke putih | 2 sampai 4 frame |
| Memudar ke warna pihak | 18 frame. Rentang 16 sampai 26 frame. |
| Hasil | Warna pihak dengan relief dan batas yang tetap terlihat |

### Warna

| Unsur | Nilai awal |
|---|---|
| Laut dalam | `#195465` |
| Laut dangkal | `#2C717E` |
| Pihak biru | `#109ABC` |
| Pihak oranye | `#DB7E11` |
| Pihak hijau | `#3EC38B` atau `#29A027` |
| Pihak merah | `#923520` |

- Pakai satu warna untuk satu pihak sepanjang episode. Tambahkan nama, bendera, atau ikon agar pihak itu dikenali tanpa warna.
- Beri garis pantai dan batas wilayah tepi terang yang tipis.

### Lapisan di fframes

| Lapisan | Aturan |
|---|---|
| Permukaan: citra, batas, rute | Pakai satu proyeksi dan satu transformasi. |
| Benda di lokasi | Tempatkan pada koordinat peta. Cocokkan ukuran dan bayangannya. |
| Label tegak | Proyeksikan pangkalnya dengan `camera.project`. Batasi ukurannya dengan `camera.pixel_size`. |
| Layar: caption dan legenda | Gambar setelah adegan 3D dan efek kamera. |

`camera.project` tidak mendeteksi benda yang tertutup medan. Jika bukit harus menutupi label, tempatkan label di dalam adegan 3D.

## Buat benda dan tokoh

- Pilih satu benda utama yang mewakili cerita. Biarkan benda itu melakukan tindakan yang disebut narator.
- Beri gerak tiga tahap: ancang-ancang, tindakan, lalu akibat. Nilai awal: ancang-ancang 8 frame, kontak, lalu akibat mulai terlihat 16 frame kemudian.
- Tinggalkan akibatnya di peta, misalnya garis, bekas, atau warna baru.
- Buat benda cukup besar untuk dikenali tanpa label. Beri tekstur, bayangan, dan tepi yang jelas.
- Jangan pakai bentuk dasar berwarna polos sebagai hasil akhir.
- Cocokkan proporsi bangunan nyata dengan foto rujukan. Pakai model glTF berlisensi jika hasilnya lebih baik.
- Samakan tingkat detail, arah cahaya, dan bayangan semua benda dalam satu adegan.
- Render satu frame ukuran penuh saat benda paling dekat sebelum menyusun gerak akhir.

### Pakai pustaka model

[Pustaka Geografi](../../../../scripts/geografi-assets/pustaka/README.md) berisi model, bahan, awan, dan alat bunyi untuk fframes.

1. Cari model di pustaka sebelum membuat model baru.
2. Sesuaikan warna, ukuran, dan bagian model dengan cerita episode.
3. Jika model baru dapat dipakai di episode lain, usulkan penambahannya ke pustaka.

### Lengkapi detail

Pakai baris yang cocok dengan isi adegan.

| Unsur | Detail yang harus terlihat pada jarak kamera terdekat |
|---|---|
| Benda utama | Bagian kecil yang menjelaskan fungsinya, misalnya jendela, pagar, tangga, sambungan, dan antena |
| Permukaan | Tekstur warna dan peta normal. Tekstur tidak melar di bidang miring. |
| Laut | Riak, buih, dan warna yang berubah mengikuti gelombang. Benda di air menimbulkan riak atau cipratan. |
| Bawah laut | Batu, karang, tumbuhan, gelembung, dan ikan yang berenang |
| Batuan panas | Kerak gelap, celah menyala, dan butir pijar yang naik |
| Udara | Awan bergumpal dengan sisi terang dan sisi teduh, serta kabut tipis pada jarak yang berbeda |

- Gerakkan detail latar lebih pelan daripada benda utama.
- Kurangi kabut jika warna atau tepi benda utama memudar.
- Hapus unsur yang hanya mengulang ucapan narator tanpa menambah bukti.

### Lelucon

Lelucon boleh muncul lewat wajah pada wilayah, mata besar, atau pencarian yang gagal. Pastikan lelucon itu menjelaskan sikap, hubungan, atau masalah.

## Tulis teks

### Caption

| Pengaturan | Nilai awal |
|---|---|
| Isi | Satu atau dua kata dalam satu baris |
| Font | Inter SemiBold 53 px, putih, bayangan lembut, tanpa kotak |
| Hasil render | Tinggi huruf tegak sekitar 39 px |
| Posisi | Pusat x = 540, garis dasar y = 1385 |
| Masuk | Opasitas naik selama 4 frame |
| Sorotan | Boleh memberi warna `#EBD24F` pada kata yang sedang diucapkan |

- Ganti caption saat narator mengucapkan pasangan kata berikutnya. Hilangkan caption lama saat caption baru masuk.
- Pasangkan kata yang membentuk satu arti, misalnya "Sri Lanka" atau "85 meter". Jangan gabungkan akhir kalimat dengan awal kalimat berikutnya.
- Kunci garis dasar, bukan pusat teks.
- Satukan kata sangkal dengan kata kerjanya.
- Jika dua kata lebih lebar dari 860 px, tampilkan satu per satu. Jangan kecilkan hurufnya.

### Teks lain

| Teks | Aturan |
|---|---|
| Judul wilayah | Pakai huruf 3D tebal putih di atas wilayahnya. Munculkan satu huruf tiap frame. |
| Angka utama | Pakai angka tebal kuning. Letakkan satuan di sebelahnya. |
| Label tempat | Letakkan di dekat tempatnya, lebih kecil dari angka utama. |
| Tahun atau masa | Tampilkan saat dunia visual berganti. |
| Dialog | Cetak miring di posisi caption. Hilangkan caption narator. |

### Naskah yang masih bisa diubah

Jika rekaman sudah final, pertahankan ucapannya.

- Sebut pelaku dan tindakannya. Pakai satu nama untuk satu tempat.
- Pisahkan kalimat yang memuat dua hubungan sebab akibat.
- Contoh: ubah "Pembangunan jembatan memberikan kemudahan akses bagi masyarakat" menjadi "Sekarang warga bisa menyeberang saat air pasang".

## Atur suara

Ikuti juga [aturan suara bersama](../../../bersama/produksi.md#suara).

| Kondisi | Tindakan |
|---|---|
| Seluruh video | Pakai target −14,3 LUFS terintegrasi. |
| Angka di layar berjalan | Beri ketukan yang mengikuti perubahan angkanya. Naikkan nada saat angka naik dan turunkan saat menuju nilai negatif. Tutup dengan satu bunyi pada nilai akhir. |
| Beberapa benda muncul berurutan | Beri satu bunyi pelan untuk tiap benda. Geser arah suaranya mengikuti letak benda. |
| Adegan berada di laut, udara, atau bawah tanah | Pasang suasana tempatnya selama adegan, lalu pudarkan di kedua ujung. |
| Benda memiliki bunyi khas | Pakai bunyinya sekali saat benda itu muncul, misalnya klakson kapal. |
| Kejadian besar | Boleh menurunkan suara beberapa frame sebelum kejadian. |
| Narator menyebut korban | Jangan beri ketukan atau efek pada angkanya. |

### Tempatkan bunyi di fframes

1. Tandai narasi dengan `AudioTrack::voice()`. Pakai `duck_under_voice()` pada musik jika ucapan tertutup.
2. Potong klip narasi yang memuat jeda panjang. `duck_under_voice()` mengikuti rentang klip, sehingga jeda di dalam klip tetap menurunkan musik.
3. Pakai `suara::count` dari pustaka untuk angka yang digerakkan `ease`. Beri rentang frame yang sama agar ketukan mengikuti angka di layar.
4. Mulai suasana tempat sekitar 13 dB di bawah narasi dan efek kecil di bawah puncak narasi. Turunkan bunyi yang menutupi ucapan.

## Buat sampul

- Buat sampul seperti poster film dokumenter: sinematik dan sederhana.
- Pakai satu subjek nyata di lokasinya.
- Pakai kabut atau cahaya alami. Redam warnanya dan sisakan satu warna aksen.
- Tulis judul yang singkat.
- Jangan pakai objek 3D mengilap atau warna jenuh yang mencolok.

## Periksa hasil

Jalankan [pemeriksaan akhir bersama](../../../bersama/produksi.md#pemeriksaan-akhir), lalu periksa hal berikut:

1. Bandingkan setiap adegan utama dengan adegan sejenis dari [video standar](../../../../research/geografi/README.md) pada ukuran yang sama. Periksa kepadatan, detail benda, warna, dan keterbacaan.
2. Putar tanpa suara dan tanpa caption. Tunjuk tempat, pelaku, tindakan, dan akibatnya. Jika salah satunya tidak terlihat, perbaiki gambar.
3. Periksa tepi citra pada gerak kamera tercepat.
4. Cocokkan lokasi, tahun, satuan, dan status wilayah dengan sumber.
