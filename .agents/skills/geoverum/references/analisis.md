# Cara menganalisis video dan memperbarui profil

Baca berkas ini saat menambah video standar, memeriksa ulang temuan, atau mengubah aturan Geoverum.

## Kedudukan sumber

Hanya pengguna yang menetapkan video standar. Gunakan video itu sebagai acuan mutu dan sumber pengukuran. Catat hasil pengamatan di `research/geoverum/`. Tulis aturan produksinya di panduan.

Gunakan hasil render untuk menguji teknik di fframes. Persetujuan atas hasil render tidak menjadikannya video standar atau sumber pengukuran.

Gunakan kode pada [indeks video standar](../../../../research/geoverum/README.md#video-standar). Cocokkan ID dan SHA-256 dengan [daftar sumber](../../../../research/geoverum/data/sumber.csv).

## Urutan analisis

Pengukuran otomatis beberapa video dapat berjalan bersamaan di direktori terpisah. Tinjau hasil setiap video secara utuh sebelum membandingkan temuan antarvideo.

1. Tentukan apa yang akan diukur, misalnya waktu yang diperlukan sampai warna sorotan stabil.
2. Catat kode, ID, dan SHA-256 di `sumber.csv`. Simpan video di luar Git.
3. Ukur seluruh video dengan `scripts/ukur.py`.
4. Periksa dua gambar per detik sepanjang video dengan `scripts/lembar.py`.
5. Cocokkan setiap dugaan potongan dengan gambar asli. Cari peralihan yang luput dari detektor.
6. Catat fungsi tiap adegan, lalu perubahan informasi di dalamnya.
7. Periksa teknik yang akan diukur per frame. Catat awal, puncak, akhir, dan kata pemicu. Bedakan gerak kamera dari gerak benda dengan mengikuti satu patokan di peta.
8. Bandingkan adegan yang menjawab pertanyaan serupa. Catat apa yang tetap terlihat saat narator beralih ke kalimat berikutnya. Jika tujuan sudah bisa dikenali sebelum namanya muncul, sebutkan petunjuk yang mengungkapnya.
9. Tulis temuan dan batas analisis di `research/geoverum/README.md`.
10. Tentukan aturan yang perlu diubah berdasarkan [jumlah contoh](#kapan-temuan-menjadi-aturan).
11. Uji aturan baru pada adegan pendek di fframes. Bandingkan dengan adegan sejenis dari video standar pada ukuran yang sama.
12. Terapkan perubahan yang sudah disetujui. Jika usulan baru belum disetujui, minta persetujuan sebelum mengubah panduan.

Untuk analisis saja, laporkan temuan dan usulan perubahan setelah langkah 8. Simpan laporan ke repositori hanya jika diminta.

### Perintah

`ukur.py` memerlukan FFmpeg, `opencv-python-headless`, `numpy`, dan perintah `tinyasr`. Pilih `--lang en` untuk narasi bahasa Inggris atau `--lang id` untuk bahasa Indonesia. Gunakan video tegak 1080 × 1920 piksel pada laju tetap 30 frame per detik. Pastikan jumlah frame tercatat dan video memiliki trek audio.

Jika format sumber berbeda, simpan berkas asli beserta SHA-256 dan laju frame aslinya. Buat salinan kerja dengan rasio gambar yang sama tanpa meregangkan peta. Untuk sumber 9:16, gunakan perintah berikut.

```bash
ffmpeg -i VIDEO -vf "fps=30,scale=1080:1920" -c:v libx264 -c:a aac SALINAN.mp4
```

Catat bahwa nomor frame hasil pengukuran mengacu pada salinan kerja. Cocokkan kejadian dengan sumber asli berdasarkan waktu dalam detik. Ukur kenyaringan dan puncak sejati pada audio asli karena enkode ulang dapat mengubah keduanya.

Jika transkripsi kosong atau durasi ucapan nol, `kata_per_menit` bernilai `null`. Periksa rekaman sebelum menafsirkan hasilnya. Untuk trek yang sepenuhnya senyap, `puncak_sejati_dbtp` juga bernilai `null`.

```bash
python .agents/skills/geoverum/scripts/ukur.py KODE VIDEO DIREKTORI_HASIL --lang en
```

```bash
python .agents/skills/geoverum/scripts/lembar.py VIDEO HASIL.jpg FRAME_AWAL FRAME_AKHIR LANGKAH KOLOM
```

Gabungkan hasil `potongan`, `gerak`, dan `caption` ke berkas bernama sama di `research/geoverum/data/`. Tambahkan kolom `video` di depan. Masukkan ringkasan tiap video ke kolomnya di `ringkasan.csv`. Simpan hasil per frame dan lembar gambar di luar Git.

- Pertahankan hasil detektor agar ringkasan dapat dihitung ulang. Catat waktu peralihan yang terlihat dan selisihnya dari detektor di laporan. Bedakan potongan, sapuan, pergantian citra, dan gerak di dalam satu bidikan.
- Jika beberapa nomor masuk beruntun untuk satu jumlah, hitung rangkaian itu sebagai satu kejadian. Jika narator menyebut nama satu per satu, catat tiap nama sebagai kejadian tersendiri.
- Untuk angka berjalan, ukur dari piksel pertama angka sampai frame pertama nilai akhir. Ukur kesempatan membaca sesudahnya secara terpisah.
- Hitung selisih waktu di dalam tiap video dahulu. Gabungkan pengamatan sejenis sebelum menghitung median. Untuk durasi dalam frame, bulatkan setengah frame ke atas. Sebutkan ukuran sampel dan arti rentang yang dipakai.

## Kapan temuan menjadi aturan

Catat dasar setiap keputusan di [daftar asal aturan](../../../../research/geoverum/dasar-aturan.md) dengan kode video, T, atau P. Bedakan hasil yang perlu terlihat dari cara membuatnya. Misalnya, pertahankan posisi pulau ketika latar berganti. Jika memilih sapuan, gunakan durasi hasil pengukuran sebagai nilai awal.

| Bukti | Tulis di panduan sebagai |
|---|---|
| Teknik terlihat di sedikitnya dua video standar | Tulis aturan sesuai tujuan adegannya. Jika cara lain juga memperlihatkan bukti yang sama, jelaskan kapan memilih tiap cara. |
| Teknik terlihat di satu video standar | Pilihan, dengan kata "boleh" dan kondisi pemakaiannya |
| Angka diukur pada sedikitnya tiga kejadian dari dua video | Rentang dan nilai awal. Pakai median sebagai nilai awal. |
| Angka diukur pada kejadian yang lebih sedikit | Nilai awal. Catat jumlah contohnya di daftar asal aturan. |
| Aturan diperlukan untuk ketepatan data, keterbacaan, izin, atau fframes | Aturan. Catat dasar T. |
| Tidak ada bukti dan bukan kebutuhan teknis | Jangan masukkan |

Jika pengguna meminta aturan tertentu, tulis aturannya dan catat dasar P. Arahan pengguna mengalahkan temuan. Teknik dari hasil render yang disetujui pengguna juga berdasar P, tetapi angkanya hanya menjadi nilai awal.

### Jika temuan bertentangan

1. Periksa ulang kedua ukuran pada gambar.
2. Cari kondisi yang membedakannya, misalnya dialog dan peta. Jika ada, tulis satu aturan untuk tiap kondisi.
3. Jika beberapa cara sama-sama menjelaskan kejadian, pertahankan pilihan itu. Misalnya, setelah daftar wilayah, periksa apakah narator membahas seluruh kelompok atau hanya satu anggota.
4. Jika hasil ukur berbeda untuk kondisi yang sama, tulis rentangnya. Jika harus menetapkan satu cara, pilih cara yang dipakai lebih banyak video. Jika jumlahnya sama, minta pengguna memilih.

### Menghapus aturan

- Hapus aturan jika semua video yang mendasarinya dikeluarkan dari standar.
- Hitung ulang median dan ubah kode dasar jika hanya sebagian videonya dikeluarkan.
- Hapus temuan, data, dan contoh video itu dalam perubahan yang sama. Riwayatnya tetap ada di Git.

## Letak informasi

| Informasi | Berkas |
|---|---|
| Kapan profil dipakai dan urutan produksi | `SKILL.md` |
| Aturan dan nilai awal | `references/panduan.md` |
| Contoh penyutradaraan dan waktu untuk adegan rekaan | [Contoh adegan](contoh.md) |
| Fungsi gerak khusus peta beserta uji Rust | [Gerak lapisan](../assets/gerak.rs) |
| Cara menganalisis dan memperbarui profil | `references/analisis.md` |
| Aturan yang berlaku untuk semua profil | `.agents/bersama/produksi.md` |
| Asal setiap aturan | `research/geoverum/dasar-aturan.md` |
| Temuan, perbandingan, dan batas analisis | `research/geoverum/README.md` |
| Data | `research/geoverum/data/*.csv` |
| Model, bahan, dan alat bunyi yang dipakai ulang | `scripts/aset-bersama/pustaka/` |

Tulis setiap angka referensi beserta caranya diukur di laporan. Pisahkan waktu contoh rekaan dari pengukuran video standar. Jika menambah contoh, jelaskan alasan pemilihan gambar dan bagian yang bisa diubah untuk rekaman lain. Ikuti juga [aturan pemeliharaan bersama](../../../bersama/produksi.md#pemeliharaan-profil).

### Kolom data

| Berkas | Kolom |
|---|---|
| `sumber.csv` | `video,id_youtube,sha256` |
| `adegan.csv` | `video,awal_detik,akhir_detik,dunia_visual,fungsi,perubahan` |
| `kejadian.csv` | `video,detik,kejadian` |
| `teknik.csv` | `teknik,video,contoh,frame_terlihat,frame_kata_mulai,urutan` |

Mulai nomor frame dari 0. Tulis selang sebagai awal sampai akhir, dengan frame akhir tidak termasuk. Pakai titik desimal di CSV dan koma desimal di Markdown.

## Tata bahasa

### Panduan

- Tulis satu tindakan per kalimat. Misalnya, "Tahan kamera sampai angka terbaca."
- Jika aturan hanya berlaku dalam kondisi tertentu, sebutkan kondisinya lebih dulu. Misalnya, "Jika dua luas dibandingkan, samakan skalanya."
- Tulis hasil yang dapat diperiksa di layar. Ganti "buat lebih dinamis" dengan perubahan yang harus terlihat.
- Tulis angka bersama satuannya. Tulis lama gerak dalam frame pada 30 fps.
- Pakai satu istilah untuk satu hal. Daftar istilah ada di awal panduan.
- Tulis panduan agar dapat dipahami secara mandiri. Simpan nama video dan asal aturan dalam laporan riset.
- Gunakan nama teknik seperti "sorotan wilayah".

### Laporan

- Tulis apa yang terlihat. Misalnya, "Kapak mengenai pohon sekitar H96."
- Pisahkan yang terlihat, yang terukur, dan yang ditafsirkan. Awali tafsiran dengan "Kemungkinan".
- Sebut jumlah contoh untuk setiap median.
- Sebutkan apa yang belum diperiksa. Nilai hubungan bunyi dengan gambar hanya jika audionya sudah didengarkan.
- Cantumkan kode video dan nomor frame pada contoh adegan. Hindari rujukan yang hanya jelas jika pembaca tahu urutan pekerjaan.

### Keduanya

- Pakai bahasa Indonesia baku yang sederhana. Pertahankan istilah kode seperti `camera.project` apa adanya.
- Hapus kalimat yang tidak mengubah tindakan atau pemahaman pembaca.
- Pakai tabel untuk membandingkan dan daftar bernomor untuk urutan.

| Jangan tulis | Tulis |
|---|---|
| "Transisi dibuat sinematik dan menarik." | "Kecilkan gambar lama sampai kabur, potong, lalu kecilkan gambar baru." |
| "Biasanya sekitar 18 frame." | "Pudarkan ke warna pihak selama 18 frame. Rentang 11 sampai 26 frame." |
| "Video ini memakai efek suara yang bagus." | "Suara naik pada H800, dua frame setelah ledakan terlihat." |

## Periksa sebelum selesai

1. Setiap aturan yang bersumber dari video standar dapat ditunjuk di laporan atau data.
2. Setiap nilai awal di panduan sama dengan median di laporan, atau diberi dasar T atau P.
3. Tidak ada nama, angka, atau tautan dari video yang sudah dikeluarkan.
4. Semua tautan relatif membuka berkas yang ada.
5. Aturan baru tidak bertentangan dengan aturan lama. Gabungkan aturan yang isinya sama.
6. Batasi perubahan khusus Geoverum pada profil ini. Jika aturan bersama berubah, periksa dampaknya pada Geoverum, Flofarana, dan Hypoverum.
