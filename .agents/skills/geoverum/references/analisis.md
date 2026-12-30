# Cara menganalisis video dan memperbarui profil

Baca berkas ini saat menambah video standar, memeriksa ulang temuan, atau mengubah aturan Geoverum.

## Kedudukan sumber

1. **Video standar** menentukan kualitas dan menjadi sumber angka. Hanya pengguna yang menambah atau mengeluarkan video standar.
2. **Laporan** di `research/geoverum/` mencatat apa yang terlihat dan terukur.
3. **Panduan** memuat aturan yang diambil dari laporan.
4. **Hasil render sendiri** membuktikan bahwa suatu teknik dapat dibuat di fframes. Hasil itu tidak menjadi sumber angka atau target kualitas, meskipun pengguna menyetujuinya.

Video standar saat ini adalah Florida (F), Dingo Fence (D), dan Halifax (H).

## Urutan analisis

Pengukuran otomatis beberapa video dapat berjalan bersamaan di direktori terpisah. Tinjau hasil setiap video secara utuh sebelum membandingkan temuan antarvideo.

1. **Tulis pertanyaannya.** Misalnya, berapa lama sorotan wilayah berlangsung hingga warnanya stabil?
2. **Catat sumber.** Isi kode, ID, dan SHA-256 di `sumber.csv`. Simpan video di luar Git.
3. **Ukur seluruh video** dengan `scripts/ukur.py`.
4. **Lihat seluruh video** pada dua gambar per detik dengan `scripts/lembar.py`. Jangan menilai dari pembukanya saja.
5. **Cocokkan ukuran dengan gambar.** Periksa setiap potongan yang terdeteksi. Cari potongan yang terlewat.
6. **Isi daftar adegan**, lalu daftar kejadian. Tulis fungsi adegan sebelum tekniknya.
7. **Periksa teknik penting per frame.** Catat awal, puncak, akhir, dan kata narator yang terkait.
8. **Bandingkan dengan video standar lain.** Tulis persamaan, perbedaan, dan kondisi yang menjelaskan perbedaannya.
9. **Tulis temuan dan batasnya** di `research/geoverum/README.md`.
10. **Tentukan perubahan aturan** dengan tabel di bawah.
11. **Uji aturan baru** pada adegan pendek di fframes. Bandingkan dengan adegan sejenis dari video standar pada ukuran yang sama.
12. **Terapkan perubahan yang disetujui.** Jika usulan baru belum disetujui, minta persetujuan sebelum mengubah panduan.

Untuk analisis saja, laporkan temuan dan usulan perubahan setelah langkah 8. Simpan laporan ke repositori hanya jika diminta.

### Perintah

`ukur.py` memerlukan FFmpeg, `opencv-python-headless`, `numpy`, dan `faster-whisper` dengan model `small`. Gunakan video vertikal 1080 × 1920 piksel dengan laju tetap 30 fps, jumlah frame yang tercatat, dan trek audio.

Jika format sumber berbeda, simpan berkas asli beserta SHA-256 dan laju frame aslinya. Buat salinan kerja dengan rasio gambar yang sama tanpa meregangkan peta. Untuk sumber 9:16, gunakan perintah berikut.

```bash
ffmpeg -i VIDEO -vf "fps=30,scale=1080:1920" -c:v libx264 -c:a aac SALINAN.mp4
```

Catat bahwa nomor frame hasil pengukuran mengacu pada salinan kerja. Cocokkan kejadian dengan sumber asli berdasarkan waktu dalam detik. Ukur kenyaringan dan puncak sejati pada audio asli karena enkode ulang dapat mengubah keduanya.

Jika transkripsi kosong atau durasi ucapan nol, `kata_per_menit` bernilai `null`. Periksa rekaman sebelum menafsirkan hasilnya. Untuk trek yang sepenuhnya senyap, `puncak_sejati_dbtp` juga bernilai `null`.

```bash
python .agents/skills/geoverum/scripts/ukur.py KODE VIDEO DIREKTORI_HASIL
```

```bash
python .agents/skills/geoverum/scripts/lembar.py VIDEO HASIL.jpg FRAME_AWAL FRAME_AKHIR LANGKAH KOLOM
```

Gabungkan hasil `potongan`, `gerak`, dan `caption` ke berkas bernama sama di `research/geoverum/data/`. Tambahkan kolom `video` di depan. Simpan hasil per frame dan lembar gambar di luar Git.

## Kapan temuan menjadi aturan

Panduan hanya memuat aturan. Asalnya dicatat di [daftar asal aturan](../../../../research/geoverum/dasar-aturan.md) dengan kode F, D, H, T, atau P.

| Bukti | Tulis di panduan sebagai |
|---|---|
| Teknik terlihat di sedikitnya dua video standar | Aturan. Catat kode videonya di daftar asal aturan. |
| Teknik terlihat di satu video standar | Pilihan, dengan kata "boleh" dan kondisi pemakaiannya |
| Angka diukur pada sedikitnya tiga kejadian dari dua video | Rentang dan nilai awal. Pakai median sebagai nilai awal. |
| Angka diukur pada kejadian yang lebih sedikit | Nilai awal. Catat jumlah contohnya di daftar asal aturan. |
| Aturan diperlukan untuk ketepatan data, keterbacaan, izin, atau fframes | Aturan. Catat dasar T. |
| Tidak ada bukti dan bukan kebutuhan teknis | Jangan masukkan |

Jika pengguna meminta aturan tertentu, tulis aturannya dan catat dasar P. Arahan pengguna mengalahkan temuan. Teknik dari hasil render yang disetujui pengguna juga berdasar P, tetapi angkanya hanya menjadi nilai awal.

### Jika temuan bertentangan

1. Periksa ulang kedua ukuran pada gambar.
2. Cari kondisi yang membedakannya, misalnya dialog dan peta. Jika ada, tulis satu aturan untuk tiap kondisi.
3. Jika tidak ada, tulis rentangnya dan pilih cara yang dipakai lebih banyak video.
4. Jika jumlahnya sama, minta pengguna memilih.

### Menghapus aturan

- Hapus aturan jika semua video yang mendasarinya dikeluarkan dari standar.
- Hitung ulang median dan ubah kode dasar jika hanya sebagian videonya dikeluarkan.
- Hapus temuan, data, dan contoh video itu dalam perubahan yang sama. Riwayatnya tetap ada di Git.

## Letak informasi

| Informasi | Berkas |
|---|---|
| Kapan profil dipakai dan urutan produksi | `SKILL.md` |
| Aturan dan nilai awal | `references/panduan.md` |
| Cara menganalisis dan memperbarui profil | `references/analisis.md` |
| Aturan yang berlaku untuk semua profil | `.agents/bersama/produksi.md` |
| Asal setiap aturan | `research/geoverum/dasar-aturan.md` |
| Temuan, perbandingan, dan batas analisis | `research/geoverum/README.md` |
| Data | `research/geoverum/data/*.csv` |
| Model, bahan, dan alat bunyi yang dipakai ulang | `scripts/aset-bersama/pustaka/` |

Tulis setiap angka referensi beserta caranya diukur di laporan. Panduan hanya memuat nilai yang dipakai saat produksi. Ikuti juga [aturan pemeliharaan bersama](../../../bersama/produksi.md#pemeliharaan-profil).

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

- Pakai kalimat perintah dengan satu tindakan: "Tahan kamera sampai angka terbaca."
- Sebut kondisi sebelum tindakan jika aturan tidak selalu berlaku: "Jika dua luas dibandingkan, samakan skalanya."
- Tulis hasil yang dapat diperiksa di layar. Ganti "buat lebih dinamis" dengan perubahan yang harus terlihat.
- Tulis angka bersama satuannya. Tulis lama gerak dalam frame pada 30 fps.
- Pakai satu istilah untuk satu hal. Daftar istilah ada di awal panduan.
- Tulis panduan agar dapat dipahami secara mandiri. Simpan nama video dan asal aturan dalam laporan riset.
- Gunakan nama teknik seperti "sorotan wilayah".

### Laporan

- Pakai kalimat berita: "Kapak mengenai pohon sekitar H96."
- Pisahkan yang terlihat, yang terukur, dan yang ditafsirkan. Awali tafsiran dengan "Kemungkinan".
- Sebut jumlah contoh untuk setiap median.
- Tulis hal yang tidak diperiksa. Jangan menyebut suara "cocok" jika belum didengarkan.

### Keduanya

- Pakai bahasa Indonesia baku yang sederhana. Pertahankan istilah kode seperti `camera.project` apa adanya.
- Hapus kalimat yang tidak mengubah tindakan atau pemahaman pembaca.
- Pakai tabel untuk membandingkan dan daftar bernomor untuk urutan.

| Jangan tulis | Tulis |
|---|---|
| "Transisi dibuat sinematik dan menarik." | "Kecilkan gambar lama sampai kabur, potong, lalu kecilkan gambar baru." |
| "Biasanya sekitar 18 frame." | "Nilai awal 18 frame. Rentang 16 sampai 26 frame." |
| "Video ini memakai efek suara yang bagus." | "Suara naik pada H800, dua frame setelah ledakan terlihat." |

## Periksa sebelum selesai

1. Setiap aturan berdasar F, D, atau H di daftar asal aturan dapat ditunjuk di laporan atau data.
2. Setiap nilai awal di panduan sama dengan median di laporan, atau diberi dasar T atau P.
3. Tidak ada nama, angka, atau tautan dari video yang sudah dikeluarkan.
4. Semua tautan relatif membuka berkas yang ada.
5. Aturan baru tidak bertentangan dengan aturan lama. Gabungkan aturan yang isinya sama.
6. Batasi perubahan khusus Geoverum pada profil ini. Jika aturan bersama berubah, periksa dampaknya pada Geoverum, Flofarana, dan Hypoverum.
