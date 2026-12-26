# Analisis tiga video standar Geografi

Laporan ini memuat temuan dari tiga video yang menjadi standar kualitas profil Geografi. Aturan produksi ada di [panduan](../../.agents/skills/geografi/references/panduan.md). Asal setiap aturan ada di [daftar asal aturan](dasar-aturan.md). Cara menambah temuan ada di [aturan analisis](../../.agents/skills/geografi/references/analisis.md).

| Kode | Video | Durasi | Cerita |
|---|---|---|---|
| F | Florida | 90,1 detik | Cara Amerika Serikat mendapat Florida dari Spanyol |
| D | Dingo Fence | 62,1 detik | Alasan Australia membangun pagar terpanjang di dunia |
| H | Halifax | 61,7 detik | Alasan Kanada mengirim pohon Natal ke Boston tiap tahun |

ID dan sidik berkas ada di [sumber.csv](data/sumber.csv). Berkas video tidak disimpan di repositori.

## Susunan cerita

| Bagian | Florida | Dingo Fence | Halifax |
|---|---|---|---|
| Pembuka | Tiga wilayah dan harganya. Florida berharga $0. | Australia terbalik, lalu kaca pembesar mencari pagar. | Pohon ditebang di Kanada dan sampai di Boston. |
| Pertanyaan | Mengapa Spanyol memberikannya gratis? | Mengapa pagar itu dibuat? | Mengapa pohon itu dikirim? |
| Masa lampau mulai | 12,1 detik | 33,0 detik | 8,7 detik |
| Penutup | Florida, Texas, lalu Meksiko berganti warna. | Domba dan dingo terpisah oleh pagar. | Pohon yang sama menyala di Boston. |

Batas adegan dan fungsinya ada di [adegan.csv](data/adegan.csv).

## Kepadatan

| Ukuran | F | D | H |
|---|---|---|---|
| Kejadian yang dicatat | 52 | 36 | 41 |
| Median jarak antarkejadian | 1,5 detik | 1,5 detik | 1,35 detik |
| Jarak lebih dari 3 detik | 4 | 1 | 3 |

Satu kejadian adalah satu perubahan yang menambah informasi, misalnya wilayah menyala atau benda bertindak. Catatan dibuat dari dua gambar per detik, sehingga ketelitiannya sekitar 0,5 detik. Daftarnya ada di [kejadian.csv](data/kejadian.csv).

## Dunia visual

| Dunia | F | D | H |
|---|---|---|---|
| Citra satelit luas | 42% | 47% | 38% |
| Peta kertas atau peta perang | 30% | 31% | 18% |
| Citra kota atau lahan | 0% | 5% | 45% |
| Lokasi di darat dengan tokoh | 28% | 0% | 0% |
| Latar biru | 0% | 17% | 0% |

Persentase dihitung dari durasi. Jumlah kolom dapat berbeda 1% karena pembulatan.

- Ketiga video mengganti peta saat cerita masuk ke masa lampau.
- Florida memakai dialog tokoh untuk konflik. Dingo memakai latar biru untuk menjelaskan hewan. Halifax turun ke citra pelabuhan untuk kejadian utama.

## Kamera

| Ukuran | F | D | H |
|---|---|---|---|
| Potongan langsung | 9 | 2 | 1 |
| Bagian durasi saat kamera bergerak | 53% | 54% | 73% |
| Jumlah gerak | 45 | 31 | 30 |
| Median lama gerak | 28 frame | 24 frame | 44 frame |

Setengah dari semua gerak berlangsung 20 sampai 44 frame. Daftarnya ada di [gerak.csv](data/gerak.csv) dan [potongan.csv](data/potongan.csv).

Gerak yang diperiksa lewat gambar:

| Gerak | Frame | Lama | Yang terlihat |
|---|---|---|---|
| Dari Nova Scotia ke pelabuhan Halifax | H557 sampai H649 | 92 frame | Citra berganti ke yang lebih rinci di tengah gerak. |
| Dari pagar ke seluruh Australia | D289 sampai D380 | 91 frame | Dua tahap dengan pergantian citra pada D331. |
| Pembuka Florida | F2 sampai F58 | 56 frame | Peta dunia mendekat ke Amerika Utara. |

Tiga perpindahan dunia memakai potongan di tengah gerak cepat. Pada Florida dan Dingo, gambar lama mengecil dan kabur selama 9 sampai 11 frame. Gambar baru lalu mengecil selama 17 sampai 19 frame. Pada Halifax, letak benua dipertahankan saat warna peta berganti.

## Wilayah menyala

| Contoh | Mulai | Paling putih | Warna tetap | Lama memudar |
|---|---|---|---|---|
| Louisiana | F16 | F20 | F36 | 16 frame |
| Alaska | F106 | F110 | F127 | 17 frame |
| Texas | F424 | F426 | F444 | 18 frame |
| Meksiko | F2664 | F2666 | F2692 | 26 frame |
| Kanada | H7 | H9 | H30 | 21 frame |

Median lama memudar adalah 18 frame. Dingo juga menyalakan tiga negara bagian dari putih, tetapi waktunya tidak diukur per frame.

## Benda, teks, dan pembanding

- Kapak Halifax mengambil ancang-ancang pada H84 sampai H92 dan mengenai pohon sekitar H96. Pohon mulai miring pada H112 dan rebah pada H118.
- Judul "Canada" dan "Mexico" serta tulisan "Fence" muncul huruf demi huruf. Pada Halifax dan Dingo, satu huruf baru muncul tiap frame.
- Dingo dan Halifax memakai layar terbagi untuk membandingkan dua ukuran. Garis pembagi masuk dari kanan.
- Dingo dan Halifax menaikkan angka secara bertahap. Florida mengetik angka utang, lalu mencoretnya.
- Florida memberi wajah pada negara. Dingo memberi mata besar pada kanguru. Bagian korban Halifax tidak memakai lelucon.

Nomor frame ada di [teknik.csv](data/teknik.csv).

## Hubungan gambar dan kata

Pada 14 contoh, gambar mulai terlihat dengan median 7 frame sebelum kata terkait. Rentangnya dari 23 frame sebelum sampai 3 frame sesudah. Waktu kata berasal dari pengenalan ucapan otomatis dan dapat meleset beberapa frame.

## Caption

| Ukuran | F | D | H |
|---|---|---|---|
| Isi | 1 sampai 5 kata, satu baris | 1 sampai 5 kata, satu baris | 1 sampai 5 kata, satu baris |
| Garis dasar | y = 1385 | y = 1385 | y = 1369 |
| Tinggi huruf tegak | 39 px | 38 px | 42 px |
| Sorotan kata | Tidak ada | Tidak ada | Kuning `#EBD24F` |
| Dialog tokoh | Miring | Tidak ada | Tidak ada |

Caption mencapai opasitas penuh sekitar 4 frame setelah mulai terlihat. Durasi dalam [caption.csv](data/caption.csv) hanya petunjuk kasar, terutama untuk Halifax, karena sorotan kata mengubah bentuk yang dideteksi.

## Suara

| Ukuran | F | D | H |
|---|---|---|---|
| Kenyaringan terintegrasi | −14,3 LUFS | −14,4 LUFS | −14,3 LUFS |
| Rentang kenyaringan | 2,8 LU | 2,1 LU | 2,4 LU |
| Puncak sejati | +0,1 dBTP | +0,1 dBTP | +0,1 dBTP |
| Kata per menit | 165 | 185 | 204 |
| Jeda ucapan di atas 0,4 detik | 21 | 14 | 9 |

Pada H796 sampai H799, suara turun ke sekitar −28 sampai −32 dBFS. Ledakan terlihat pada H798 dan suara naik pada H800.

## Batas analisis

- Seluruh durasi diperiksa pada dua gambar per detik. Pemeriksaan rapat hanya dilakukan pada bagian yang tercantum di teknik.csv dan tabel di atas.
- Suara diukur, tetapi tidak didengarkan. Musik, efek, dan narasi tidak dapat dipisahkan dari hasil ukur. Laporan ini tidak menilai pilihan musik atau efek.
- Skala kamera saat gambar kabur tidak dapat dipercaya.
- Narasi berbahasa Inggris. Kecepatan bicara dan durasi caption bukan target untuk narasi Indonesia.
- Kebenaran klaim dalam video tidak diperiksa.
