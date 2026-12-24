# Panduan produksi Geografi

## Cara membaca panduan

Jika dua arahan bertentangan, ikuti urutan ini:

1. Arahan pengguna dan catatan proyek.
2. Isi rekaman narasi, termasuk urutan, jeda, dan durasinya.
3. Kebenaran data, yaitu nama, angka, tahun, batas, dan status wilayah.
4. Kejelasan bukti di layar.
5. Nilai awal dalam panduan ini.

Kolom **Dasar** menunjukkan asal aturan:

| Kode | Arti |
|---|---|
| F, D, H | Terlihat di video standar Florida, Dingo Fence, atau Halifax |
| T | Kebutuhan ketepatan data, keterbacaan, izin, atau fframes |
| P | Permintaan pengguna |

Istilah dan satuan:

- **Nilai awal** adalah angka untuk percobaan pertama. Ubah jika hasil render menunjukkan masalah.
- **Kejadian** adalah satu perubahan di layar yang menambah informasi.
- **Dunia visual** adalah jenis latar, misalnya citra satelit atau peta kertas.
- **Patokan** adalah bentuk yang tetap dikenali saat kamera berubah, misalnya tanjung atau kota.
- **Caption** adalah teks ucapan narator. **Label** adalah nama atau angka pada peta. **Dialog** adalah teks ucapan tokoh.
- Ukuran memakai kanvas 1080 × 1920 piksel. Lama gerak memakai frame pada 30 fps.

Bukti dan cara mengukurnya ada di [laporan tiga video](../../../../research/geografi/README.md). [Aturan analisis](analisis.md) menjelaskan cara mengubah panduan ini.

## Susun cerita

| Bagian | Aturan | Dasar |
|---|---|---|
| Pembuka | Tampilkan kejanggalan, lalu ajukan pertanyaannya. Contoh: wilayah seharga $0 atau pohon yang dikirim ke negara lain. | F D H |
| Masa lampau | Ganti dunia visual saat cerita mundur ke masa lampau. | F D H |
| Tengah | Tunjukkan pelaku, tindakan, lalu akibatnya pada peta. | F D H |
| Penutup | Kembali ke tempat atau benda dari pembuka. Tampilkan keadaannya sekarang. | F D H |

### Jaga kepadatan

- Beri setiap frasa satu kejadian. Nilai awal jarak antarkejadian adalah 1,5 detik. (F D H)
- Jika tidak ada kejadian selama 3 detik, periksa alasannya. Tahan gambar hanya jika penonton sedang membaca, membandingkan, atau menyimak dialog. (F D H)
- Mulai kejadian sekitar 7 frame sebelum kata terkait. (F D H)
- Jika jawabannya mengejutkan, tahan gambarnya sampai narator mengucapkan kata penentunya. (T)

## Pilih gambar dari narasi

Untuk setiap frasa, catat kata pemicu, kejadian, dan akibat yang harus tetap terlihat.

| Isi narasi | Gambar | Dasar |
|---|---|---|
| Nama wilayah | Nyalakan wilayahnya, lalu tampilkan nama atau bendera. | F D H |
| Daftar wilayah | Nyalakan satu per satu. Pertahankan wilayah sebelumnya. | F D |
| Harga atau utang | Tempelkan label harga. Coret angkanya saat lunas. | F |
| Jarak atau panjang | Gambar garisnya sambil menaikkan angka sampai nilai akhir. | D |
| Dua ukuran | Bagi layar. Tahan nilai pertama sampai nilai kedua terbaca. | D H |
| Ukuran atau kecepatan benda | Letakkan di samping benda yang dikenal. | D |
| Pengiriman atau perjalanan | Gerakkan satu benda di sepanjang rute sampai tujuan. | H |
| Konflik dua pihak | Pertemukan tokohnya di lokasi. Beri dialog pendek. | F |
| Kejadian besar di satu kota | Turun ke citra kota, tampilkan kejadiannya, lalu mundur untuk menunjukkan jangkauannya. | H |
| Korban | Tampilkan angka satu per satu pada kartu gelap. Jangan pakai lelucon. | H |
| Tahun yang berulang | Gerakkan kalender atau angka tahun. | H |

Kolom Dasar dengan satu kode berarti pilihan. Pakai jika cocok dengan narasi.

### Jaga ketepatan data

Semua aturan di bagian ini berdasar T.

- Samakan skala kedua peta saat membandingkan jarak. Pakai proyeksi setara luas saat membandingkan luas. Jangan hitung luas dari piksel peta biasa.
- Bedakan klaim, kendali, tanggal penandatanganan, dan tanggal berlaku.
- Cocokkan data batas dengan tahun ceritanya. Data provinsi Natural Earth di koleksi lokal masih menggabungkan Kalimantan Utara dengan Kalimantan Timur.
- Pertahankan kata seperti "hampir" dan "diperkirakan" di dekat angkanya.
- Jika tinggi, jarak, atau ukuran benda diubah agar terbaca, tulis keterangan seperti "Tinggi dilebihkan" atau "Tidak sesuai skala" di bawah caption.
- Beri label "rute perkiraan", "rekonstruksi", atau "dramatisasi" jika gambar dapat dikira data atau kutipan asli.

## Pilih dunia visual

| Dunia | Pakai untuk | Dasar |
|---|---|---|
| Citra satelit luas | Pertanyaan, letak, hubungan antartempat, dan penutup | F D H |
| Peta kertas atau peta berwarna redup | Masa lampau | F D H |
| Citra kota atau lahan | Bukti dan kejadian di satu tempat | D H |
| Lokasi di darat | Dialog dan konflik tokoh | F |
| Latar polos bergaris | Penjelasan satu benda atau hewan | D |
| Bola Bumi | Gejala seukuran samudra atau seluruh Bumi | T |
| Irisan laut, tanah, atau isi Bumi | Sebab yang berada di bawah permukaan | T |

Pertahankan letak dan bentuk wilayah saat dunia berganti agar penonton tetap mengenali tempatnya.

### Pindah dunia

1. Mulai gerak kamera pada gambar lama.
2. Kecilkan atau geser gambar sampai kabur. Nilai awalnya 10 frame.
3. Potong ke dunia baru di tengah gerak.
4. Lanjutkan gerak ke arah yang sama selama sekitar 18 frame, lalu berhenti pada tujuan.

Dasar: F D untuk gerak mengecil dan nilainya, H untuk gerak menggeser.

## Gerakkan kamera

Pakai baris pertama yang cocok:

| Urutan | Kondisi | Kamera | Dasar |
|---|---|---|---|
| 1 | Penonton membandingkan luas, batas, atau angka | Tahan sudut dan skala. | T |
| 2 | Tokoh berdialog | Tahan bingkai. Potong ke wajah penutur saat reaksinya penting. | F |
| 3 | Narator menyebut tempat baru | Geser atau dekati tempat itu sambil menyalakannya. | F D H |
| 4 | Bukti terlalu kecil | Turun ke citra yang lebih rinci. | D H |
| 5 | Akibatnya meluas atau tempat kedua muncul | Mundur sampai semuanya terlihat. | F D H |
| 6 | Tidak ada kondisi di atas | Tahan kamera. Gerakkan benda. | T |

| Gerak | Nilai awal | Dasar |
|---|---|---|
| Gerak biasa antartempat | 29 frame. Setengah dari gerak yang diukur berlangsung 20 sampai 44 frame. | F D H |
| Turun dari wilayah ke kota | 92 frame. Hanya satu contoh. | H |
| Mundur dari lahan ke benua | 91 frame dalam dua tahap. Hanya satu contoh. | D |

- Percepat di awal dan perlambat menjelang tujuan. Pakai kabur gerak hanya saat kamera atau benda bergerak cepat. (F D H)
- Siapkan citra yang lebih rinci untuk kamera dekat. Ganti citra di tengah gerak dan samakan letaknya. (D H)
- Pertahankan satu patokan di layar. Periksa bahwa tepi citra tidak masuk bingkai. (T)
- Untuk medan 3D, ikuti [kamera dan medan](../../../../skills/fframes-video/references/3d.md#camera-paths-and-terrain) serta [cahaya dan bahan](../../../../skills/fframes-video/references/3d.md#lighting-and-tone-mapping). (T)

## Bangun peta

### Wilayah menyala

| Tahap | Nilai awal | Dasar |
|---|---|---|
| Naik ke putih | 2 sampai 4 frame | F H |
| Memudar ke warna pihak | 18 frame. Rentang lima contoh: 16 sampai 26 frame. | F H |
| Hasil | Warna pihak dengan relief dan batas yang tetap terlihat | F D H |

### Warna

| Unsur | Contoh terukur | Dasar |
|---|---|---|
| Laut dalam | `#195465` | H |
| Laut dangkal | `#2C717E` | H |
| Pihak biru | `#109ABC` | F |
| Pihak oranye | `#DB7E11` | F |
| Pihak hijau | `#3EC38B` atau `#29A027` | F |
| Pihak merah | `#923520` | H |

- Pakai satu warna untuk satu pihak sepanjang episode. Tambahkan nama, bendera, atau ikon agar pihak itu dikenali tanpa warna. (F H T)
- Beri garis pantai dan batas wilayah tepi terang yang tipis. (F D H)

### Lapisan di fframes

Semua aturan di bagian ini berdasar T.

| Lapisan | Aturan |
|---|---|
| Permukaan: citra, batas, rute | Pakai satu proyeksi dan satu transformasi. |
| Benda di lokasi | Tempatkan pada koordinat peta. Cocokkan ukuran dan bayangannya. |
| Label tegak | Proyeksikan pangkalnya dengan `camera.project`. Batasi ukurannya dengan `camera.pixel_size`. |
| Layar: caption dan legenda | Gambar setelah adegan 3D dan efek kamera. |

`camera.project` tidak mendeteksi benda yang tertutup medan. Jika bukit harus menutupi label, tempatkan label di dalam adegan 3D.

## Buat benda dan tokoh

- Pilih satu benda utama yang mewakili cerita. Biarkan benda itu melakukan tindakan yang disebut narator. (D H)
- Beri gerak tiga tahap: ancang-ancang, tindakan, lalu akibat. Contoh Halifax: ancang-ancang 8 frame, kena, lalu pohon mulai rebah sekitar 16 frame kemudian. (H)
- Tinggalkan akibatnya di peta, misalnya garis, bekas, atau warna baru. (F D H)
- Buat benda cukup besar untuk dikenali tanpa label. Beri tekstur, bayangan, dan tepi yang jelas. (F D H)
- Jangan pakai bentuk dasar berwarna polos sebagai hasil akhir. (P)
- Cocokkan proporsi bangunan nyata dengan foto rujukan. Pakai model glTF berlisensi jika hasilnya lebih baik. (T)
- Samakan tingkat detail, arah cahaya, dan bayangan semua benda dalam satu adegan. (T)
- Render satu frame ukuran penuh saat benda paling dekat sebelum menyusun gerak akhir. (T)

### Pakai pustaka model

[Pustaka Geografi](../../../../scripts/geografi-assets/pustaka/README.md) berisi model, bahan, awan, dan alat bunyi untuk fframes. Semua aturan di bagian ini berdasar T.

1. Cari model di pustaka sebelum membuat model baru.
2. Sesuaikan warna, ukuran, dan bagian model dengan cerita episode.
3. Jika model baru dapat dipakai di episode lain, usulkan penambahannya ke pustaka.

### Lengkapi detail

Semua aturan di bagian ini berdasar P. Pakai baris yang cocok dengan isi adegan.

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

Lelucon boleh muncul lewat wajah pada wilayah, mata besar, atau pencarian yang gagal. Pastikan lelucon itu menjelaskan sikap, hubungan, atau masalah. (F D)

## Tulis teks

### Caption

| Pengaturan | Nilai awal | Dasar |
|---|---|---|
| Isi | Satu atau dua kata dalam satu baris | P |
| Font | Inter SemiBold 53 px, putih, bayangan lembut, tanpa kotak | T |
| Hasil render | Tinggi huruf tegak sekitar 39 px | F D H |
| Posisi | Pusat x = 540, garis dasar y = 1385 | F D |
| Masuk | Opasitas naik selama 4 frame | F D H |
| Sorotan | Boleh memberi warna `#EBD24F` pada kata yang sedang diucapkan | H |

- Ganti caption saat narator mengucapkan pasangan kata berikutnya. Hilangkan caption lama saat caption baru masuk. (F D H)
- Pasangkan kata yang membentuk satu arti, misalnya "Sri Lanka" atau "85 meter". Jangan gabungkan akhir kalimat dengan awal kalimat berikutnya. (T)
- Kunci garis dasar, bukan pusat teks. (T)
- Satukan angka dengan satuannya dan kata sangkal dengan kata kerjanya. (T)
- Jika dua kata lebih lebar dari 860 px, tampilkan satu per satu. Jangan kecilkan hurufnya. (T)
- Ambil waktu kata dari rekaman narasi. Jangan pakai durasi caption video standar karena narasinya berbahasa Inggris. (T)

### Teks lain

| Teks | Aturan | Dasar |
|---|---|---|
| Judul wilayah | Pakai huruf 3D tebal putih di atas wilayahnya. Munculkan satu huruf tiap frame. | F D H |
| Angka utama | Pakai angka tebal kuning. Letakkan satuan di sebelahnya. | D H |
| Label tempat | Letakkan di dekat tempatnya, lebih kecil dari angka utama. | D H |
| Tahun atau masa | Tampilkan saat dunia visual berganti. | F H |
| Dialog | Cetak miring di posisi caption. Hilangkan caption narator. | F |

Periksa bahwa label, judul, dan caption tidak bertumpuk. Halifax menumpuk tanggal dengan caption pada H858 sampai H927. Jangan tiru bagian itu. (T)

### Naskah yang masih bisa diubah

Aturan ini berdasar T. Jika rekaman sudah final, pertahankan ucapannya.

- Sebut pelaku dan tindakannya. Pakai satu nama untuk satu tempat.
- Pisahkan kalimat yang memuat dua hubungan sebab akibat.
- Contoh: ubah "Pembangunan jembatan memberikan kemudahan akses bagi masyarakat" menjadi "Sekarang warga bisa menyeberang saat air pasang".

## Atur suara

Suara video standar baru diukur, belum dinilai lewat pendengaran. Karena itu, sebagian besar aturan di bagian ini berdasar T.

| Kondisi | Tindakan | Dasar |
|---|---|---|
| Seluruh video | Pakai target −14,3 LUFS terintegrasi. | F D H |
| Hasil ekspor | Jaga puncak sejati di bawah −1 dBTP. Video standar mencapai +0,1 dBTP, tetapi jangan ditiru. | T |
| Benda menyentuh sasaran | Letakkan aksen bunyi pada frame kontak. | T |
| Angka di layar berjalan | Beri ketukan yang mengikuti perubahan angkanya. Naikkan nada saat angka naik dan turunkan saat menuju nilai negatif. Tutup dengan satu bunyi pada nilai akhir. | P |
| Beberapa benda muncul berurutan | Beri satu bunyi pelan untuk tiap benda. Geser arah suaranya mengikuti letak benda. | P |
| Adegan berada di laut, udara, atau bawah tanah | Pasang suasana tempatnya selama adegan, lalu pudarkan di kedua ujung. | P |
| Benda memiliki bunyi khas | Pakai bunyinya sekali saat benda itu muncul, misalnya klakson kapal. | P |
| Kejadian besar | Boleh menurunkan suara beberapa frame sebelum kejadian. | H |
| Satu tindakan melintasi beberapa sudut | Teruskan bunyi yang sama. | T |
| Narator menyebut korban | Jangan beri ketukan atau efek pada angkanya. | T |
| Narator diam | Pertahankan jeda rekaman. | T |

### Tempatkan bunyi di fframes

1. Tandai narasi dengan `AudioTrack::voice()`. Pakai `duck_under_voice()` pada musik jika ucapan tertutup.
2. Potong klip narasi yang memuat jeda panjang. `duck_under_voice()` mengikuti rentang klip, sehingga jeda di dalam klip tetap menurunkan musik.
3. Kurangi waktu kontak dengan jarak aksen dari awal berkas. Contoh: kontak pada F150 jatuh di detik 5. Jika aksen berada 0,08 detik dari awal berkas, mulai trek pada detik 4,92.
4. Pakai `suara::count` dari pustaka untuk angka yang digerakkan `ease`. Beri rentang frame yang sama agar ketukan mengikuti angka di layar.
5. Mulai suasana tempat sekitar 13 dB di bawah narasi dan efek kecil di bawah puncak narasi. Turunkan bunyi yang menutupi ucapan.
6. Jika berkas memakai `offset` atau `rate`, ikuti [rumus waktu aksen](../../../../skills/fframes-video/references/audio.md#timing-an-accent).

## Periksa hasil

1. Bandingkan setiap adegan utama dengan adegan sejenis dari video standar pada ukuran yang sama. Periksa kepadatan, detail benda, warna, dan keterbacaan.
2. Putar tanpa suara dan tanpa caption. Tunjuk tempat, pelaku, tindakan, dan akibatnya. Jika salah satunya tidak terlihat, perbaiki gambar.
3. Periksa frame tepat sebelum dan sesudah setiap potongan. Kedua adegan tidak boleh tercampur.
4. Periksa frame sebelum, saat, dan sesudah gerak tercepat. Cari lompatan posisi, tepi citra, dan teks bertumpuk.
5. Dengarkan tanpa gambar, lalu dalam mono. Periksa nama, angka, dan akhir kata.
6. Putar hasil ekspor di layar ponsel pada kecepatan normal.
7. Cocokkan lokasi, tahun, satuan, dan status wilayah dengan sumber.
8. Jalankan `inspect` dan `audio analyze`. Bandingkan durasi gambar dan audio sampai akhir.
