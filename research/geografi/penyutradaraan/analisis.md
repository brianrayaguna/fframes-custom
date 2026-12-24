# Gerak gambar dan fungsi adegan

Ketiga video berukuran 1080 × 1920 piksel pada 30 frame per detik. [Analisis suara dan gambar](suara.md) mencakup seluruh audio dan sampel gambar dari ketiga unggahan. Tabel memakai durasi gambar. Audio masing-masing berakhir sekitar 0,05 sampai 0,07 detik kemudian.

Data gerak berasal dari [869 pasangan frame](gerak-adegan.csv) dalam catatan pengukuran lokal. [Rentang adegan](pengamatan.csv) memakai perkiraan waktu. Angka kenyaringan terintegrasi berasal dari `projects/market/notes/referensi.md`, berkas lokal yang kini tidak ada di repositori ini. Pengukuran baru memakai [campuran mono per detik](audio.csv). Kedua pengukuran memakai satuan berbeda.

| Nomor | Video | Durasi dalam detik | Pasangan terlacak | Median gerak dalam piksel per enam frame | Kenyaringan terintegrasi dalam LUFS |
|---|---|---:|---:|---:|---:|
| 11 | Florida | 90,13 | 389 | 12,59 | −14,3 |
| 12 | Dingo Fence | 62,10 | 235 | 6,97 | −14,4 |
| 13 | Halifax dan Boston | 61,70 | 245 | 22,07 | −14,3 |

## Apa yang berubah saat kamera berhenti

Pada delapan detik pertama Florida, label harga muncul bergantian. Pertanyaan muncul setelah kata "gratis". Median gerak mencapai 20,01 piksel pada 37 pasangan. Sekitar detik 10,60, mata tokoh mengarah ke wilayah yang kemudian tampak pada peta lama. Pada detik 40 sampai 56, median turun menjadi nol pada 76 pasangan. Nilai tertinggi tetap mencapai 113,59 piksel. Dialog di desa dan perpindahan kembali ke peta berada dalam rentang yang sama. Karena itu, median satu rentang tidak menggambarkan setiap gerak di dalamnya.

Pada Dingo Fence, garis menunjukkan panjang pagar sebelum angka muncul. Pada detik 24 sampai 32, dingo berlari di atas latar berkisi. Median gerak pada 27 pasangan mencapai nol dan nilai tertinggi hanya 6,47 piksel. Pada detik 56 sampai 62, dua kelompok hewan terlihat di sisi berbeda. Median naik menjadi 12,02 piksel. Latar tetap memudahkan perbandingan gerak hewan. Tampak luas memperlihatkan akibat pemasangan pagar.

Pada Halifax, busur lintasan menghubungkan dua lokasi sebelum gambar mendekati pelabuhan. Pada detik 20 sampai 27, dua kapal menuju satu titik. Median gerak mencapai 18,29 piksel pada 23 pasangan. Pada detik 44 sampai 61, median mencapai 29,96 piksel pada 67 pasangan. Kereta menunjukkan jalur bantuan. Kalender memisahkan peristiwa itu dari tradisi pengiriman pohon. Benda yang sama di pembuka dan penutup menjelaskan hubungan kedua kota.

Kamera ditahan dengan alasan yang berbeda. Dalam dialog, penonton melihat tanggapan tokoh. Dalam peragaan, penonton membandingkan posisi benda dengan latar. Dalam perjalanan, kamera bergerak tetapi arah dan tujuannya tetap terlihat.

## Cara membaca ukuran

Setiap pasangan berjarak enam frame atau 0,2 detik. Skrip menghitung median perpindahan titik terlacak pada tiap pasangan. [Ringkasan](ringkasan.csv) memuat median dan nilai tertinggi dari hasil tiap pasangan yang seluruh interval geraknya berada dalam rentang pilihan. Pasangan boleh berakhir tepat pada batas akhir. Kolom ukuran kosong jika tidak ada pasangan yang lolos.

Gerak benda, perubahan skala, dan pilihan titik memengaruhi hasil. Median nol masih memungkinkan sebagian benda bergerak. Potongan cepat dapat menggagalkan pelacakan. Kenyaringan mengacu pada seluruh campuran. Catatan bunyi tidak mengungkap pengaturan tiap trek. Kedekatan angka antarvideo tidak menunjukkan mutu penyuntingan.

## Menambah video

1. Simpan video sumber di proyek lokal. Catat identitas sumber, resolusi, laju frame, dan durasinya. Putar dengan suara. Tandai awal tindakan, kata pemicu, saat bukti terbaca, dan akibatnya. Periksa beberapa frame sebelum serta sesudah tiap potongan.
2. Beri setiap video nomor unik. Nomor 1 sampai 13 sudah dipakai, jadi mulai dari 14. Tambahkan rentang terpilih ke `pengamatan.csv`. Isi kolom aksi dengan hal yang terlihat atau terdengar. Isi kolom keputusan dengan alasan penyuntingan yang akan diuji. Catat ketidakpastian waktu. Ikuti [cara mengukur suara](suara.md#cara-membaca-data-suara) untuk memperbarui data per detik dan catatan bunyi.
3. Untuk sumber 1080 × 1920 pada 30 frame per detik, jalankan perintah berikut dari akar repositori. Ganti jalur dan nomor sesuai sumber. Gunakan lingkungan Python dengan NumPy dan OpenCV. Untuk format berbeda, sesuaikan pengukuran dengan durasi dan ukuran sumber sebelum membandingkan.

```sh
set -e
r=research/geografi/penyutradaraan
a=.agents/skills/geografi/scripts/audit
out=$(mktemp -d)
video=/jalur/video.mp4
nomor=14
python3 "$a/perspektif.py" "$nomor" "$video" > "$out/baru.csv"
python3 "$a/banding.py" "$out/banding" "$video" --start "$nomor"
head -n 1 "$r/gerak-adegan.csv" > "$out/semua.csv"
awk -F, -v n="$nomor" 'FNR > 1 && $1 != n' "$r/gerak-adegan.csv" >> "$out/semua.csv"
tail -n +2 "$out/baru.csv" >> "$out/semua.csv"
python3 scripts/geografi/ringkas.py "$out/semua.csv" "$r/pengamatan.csv" > "$out/ringkasan.csv"
cat "$out/ringkasan.csv"
```

Periksa nomor sumber, jumlah pasangan, dan rentang tanpa hasil. Bandingkan kandidat teks dengan gambar asli. Setelah pemeriksaan, salin `semua.csv` ke `gerak-adegan.csv` dan perbarui `ringkasan.csv` dalam direktori laporan. Untuk menghitung ulang data yang tersimpan, jalankan perintah berikut.

```sh
r=research/geografi/penyutradaraan
python3 scripts/geografi/ringkas.py "$r/gerak-adegan.csv" "$r/pengamatan.csv" | diff -u "$r/ringkasan.csv" -
```

Pilih dua adegan dengan fungsi sejenis. Pertahankan rekaman dan ubah satu keputusan, misalnya saat kamera mulai mundur. Putar kedua versi tanpa memberi tahu penonton mana yang baru. Catat jawaban mereka tentang penyebab dan akibat, kata yang luput, dan waktu ketika arah gerak membingungkan. Jika hasil berbeda menurut jenis cerita, tuliskan kondisi pemakaian tiap pilihan di [panduan produksi](../../../.agents/skills/geografi/references/panduan.md). Jika belum ada uji penonton, laporkan hasil pemeriksaan teknis secara terpisah.
