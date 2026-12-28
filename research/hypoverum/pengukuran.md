# Catatan pengukuran Hypoverum

Berkas ini memuat referensi pendek 9:16. Referensi video panjang ada di [laporan terpisah](video-panjang.md).

## Empat video sejarah

Keempat berkas berukuran 1080 × 1920 piksel pada 60 fps. Jumlahnya 17.888 frame. Durasi gambar dihitung dari jumlah frame dibagi laju frame. Durasi kontainer dapat sedikit lebih panjang karena audio.

| Video | Frame | Detik | Y10 / Y50 / Y90 | Perubahan terbesar | Hasil pemeriksaan |
|---|---:|---:|---|---|---|
| 01 Paraguay | 5.017 | 83,617 | 41 / 114 / 211 | F4560, 76,000 detik | Gelap ke tebing dan langit |
| 02 Bencana laut | 4.133 | 68,883 | 37 / 92 / 221 | F2083, 34,717 detik | Gelap ke ruang pamer |
| 03 Balkan | 4.368 | 72,800 | 28 / 94 / 208 | F1875, 31,250 detik | Bendera ke petak peta |
| 04 Gereja | 4.370 | 72,833 | 30 / 88 / 205 | F2118, 35,300 detik | Ruang gelap ke langit |

[Skrip ukur](../../.agents/skills/hypoverum/scripts/ukur.py) memerlukan Python 3.11 atau lebih baru, NumPy, FFmpeg, dan FFprobe. Jalankan dari akar repositori dengan video tegak atau mendatar berlaju tetap dan nama keluaran yang belum ada.

```bash
python3 .agents/skills/hypoverum/scripts/ukur.py 1.mp4 2.mp4 3.mp4 4.mp4 -o hasil.csv
```

- Skrip menghitung SHA-256 dan membaca setiap frame dalam skala abu-abu dengan sisi panjang 256 piksel, yaitu 144 × 256 untuk video 9:16. Y10, Y50, dan Y90 adalah persentil ke-10, ke-50, dan ke-90 dari seluruh piksel pada skala 0–255, termasuk caption. Nilai ini menggambarkan sebaran terang seluruh video. Untuk memeriksa kepala putih, ukur bagian kepala secara terpisah.
- Untuk setiap pasangan frame berurutan, skrip menghitung rata-rata selisih absolut piksel. Kolom `beda_median` memuat median hasil tersebut. Kolom `puncak_frame` menunjuk frame kedua dari pasangan dengan selisih terbesar. Gerak kamera, perubahan objek, dan kilatan juga dapat menghasilkan nilai tinggi. Angka ini tidak menghitung potongan.
- Pemeriksaan visual menggunakan sampel sepanjang masing-masing video dengan jarak sekitar tiga detik, lima frame di sekitar setiap puncak, dan sampel berjarak 0,4 detik pada empat bagian terpilih. Pemeriksaan dengar terbatas pada 3,5 detik mulai dari detik 30, 55, 32, dan 12 untuk video 01–04 secara berurutan.
- [Data CSV](referensi.csv) menyimpan sidik berkas. [Laporan visual](README.md) memisahkan pengamatan dari usulan teknik. Aturan kamera diam, pemilihan pose, dan penggunaan ilustrasi raster merupakan keputusan produksi berdasarkan contoh tersebut.

## Pengukuran rinci bencana laut

Pengukuran rinci berikut menggunakan salinan 720 × 1280 pada 60 fps dengan 4.133 frame. Alur, durasi, dan potongan F2083 sesuai dengan video 02. Keduanya dihitung sebagai satu cerita. Kesamaan biner kedua salinan tidak diasumsikan. Ukuran caption di panduan mengacu pada kanvas 1080 × 1920.

## Adegan

Awal 16 adegan dalam frame sumber: 0, 285, 345, 557, 937, 1140, 1401, 1722, 2083, 2334, 2517, 2819, 2975, 3250, 3606, 3895.

| Ukuran | Hasil |
|---|---|
| Rata-rata durasi adegan | 4,3 detik |
| Rentang umum | 3–6 detik |
| Calon potongan, termasuk pergantian gambar di dalam adegan | 24 |
| Median jarak antarcalon potongan | 2,6 detik |

## Kamera

| Gerak | Hasil |
|---|---|
| Dorongan pelan | 6–10% per detik |
| Mundur pelan pada papan grafik | Sekitar −4% per detik |
| Mundur untuk membuka informasi | Skala 1,58 ke 1,0 dalam sekitar 1 detik, lalu pelan |
| Sergapan di peta | Skala 1,04 ke 1,31 dalam sekitar 0,4 detik |
| Ayunan di laut | 3,8 px dengan periode sekitar 58 frame |
| Peralihan geser atau putar yang kabur | 0,15–0,2 detik |
| Sapuan diagonal | Sekitar 0,33 detik |
| Latar judul yang menajam dari kabur | Frame 557–690 |

## Caption dan suara

| Ukuran | Hasil |
|---|---|
| Caption | Huruf tebal kapital, setiap kata membesar saat muncul |
| Kenyaringan | −16,1 LUFS |
| Puncak sejati | −1,1 dBTP |

Target −15 LUFS di panduan adalah pilihan profil untuk pemutaran di ponsel. Caption 54 px dengan huruf besar dan kecil yang memuat paling banyak dua kata, judul 3D tanpa kartu, dan musik yang berdenyut juga merupakan pilihan profil. Semuanya tidak berasal dari pengukuran ini.

## Metode

1. Calon potongan dicari dari perbedaan antarframe, lalu diperiksa pada frame di sekitarnya.
2. Skala kamera dihitung dari pergeseran titik latar yang sama di beberapa frame.
3. Suara diukur dengan pengukur kenyaringan EBU R128.
4. Kecepatan gerak dan lama peralihan dibulatkan. Nilainya dipakai sebagai titik awal.

## Ukuran tokoh 3D

| Ukuran | Nilai |
|---|---|
| Tinggi | 1,24 m |
| Jari-jari kepala | 0,222 m |
| Lama perpindahan gerakan | 0,34 detik |

Rangka dan gerakan dasar berasal dari model `tani.glb` di koleksi. Permukaan badan, kostum, dan wajah dibuat dalam kode.
