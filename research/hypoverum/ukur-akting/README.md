# Pengukuran akting dan kamera

[Laporan visual](../bedah-akting.md) · [Akting dan proyeksi](../sistem-akting.md)

Kelima deret waktu memakai *The 3 WARS of Saddam Hussein [No AI] 720P*. SHA-256 `fa341ab27ac51f7db818b458d67aca7ddead24373b7c03952d6a2188cb98cfa5`. Ukuran 338.604.602 byte. H.264, 1280 × 640, BT.709, 60 fps, 99.368 frame. Audio AAC stereo 44,1 kHz. Salinan 30 fps pada [baris 5](../referensi.csv) memakai nomor frame berbeda.

F0 adalah gambar pertama. Kolom `mm_ss_ff` berarti menit, detik, lalu nomor frame 00 sampai 59 dalam detik itu. F1015 berarti 00:16:55 atau 16,9167 detik. Sumbu x ke kanan, y ke bawah, titik nol di kiri atas. Kiri dan kanan mengikuti layar. Koordinat berasal dari ukuran asli saat didekode OpenCV. Kanal abu-abu memakai BGR2GRAY 8 bit. Rentang frame menyertakan kedua ujung. Daerah gambar [awal,akhir) tidak menyertakan batas kanan dan bawah.

## Lima deret dari 986 frame unik

| Tabel | Rentang | n | Arti dan batas |
|---|---:|---:|---|
| [Aula](aula.csv) | 892 sampai 1183 | 292 | Persentase tepi kuat pada penonton di kiri dan kamera di kanan |
| [Mimbar](podium.csv) | 1184 sampai 1406 | 223 | Y tinta teratas di dua wilayah mata dan batas kumis dekat pusat |
| [Lidah](lidah.csv) | 19881 sampai 20032 | 152 | Ujung berwarna, pusat warna, dua tepi bibir dan jarak mendatar relatif |
| [Pasar](pasar.csv) | 20036 sampai 20160 | 125 | Persentase tepi kuat pada pedagang di kiri dan pembeli di kanan |
| [Tawa](tertawa.csv) | 66658 sampai 66851 | 194 | Rentang antara kumis dan bibir, pita putih, lebar kepala pada satu baris, prediksi dua model |

### Fokus

Hitung Sobel 3 × 3 pada abu-abu di setiap kotak. Persentase piksel dengan panjang vektor gradien di atas 400 menunjukkan keberadaan tepi yang kuat. Kotak aula (x0, y0, x1, y1) adalah (180,145,635,412) dan (911,136,1240,474). Kotak pasar (55,65,461,301) dan (802,80,1068,272). Angka nol berarti tidak ada tepi yang melewati ambang. Kontras benda, ukuran dan geraknya juga memengaruhi hasil. Baca perubahan dalam kotak yang sama sambil memeriksa gambar. Dari sini tidak bisa ditentukan jarak fokus optis atau bukaan lensa.

### Alis

Cari piksel pertama yang lebih gelap dari 122 di (593,185,619,287) dan (748,185,770,284). Untuk kumis cari pita gelap lebih dari 14 piksel pada rata-rata x679 sampai 681, bermula di y239 sampai 301. Awal masuk hitungan dan akhir berada satu piksel setelah pita. Piksel teratas dapat berpindah dari kelopak ke alis berbeda. Pergantian bentuk harus dicek secara visual. Hindari menyebut selisih ini sebagai jarak gerak satu titik anatomi.

### Lidah

Di (416,188,551,297), pilih warna dengan R−G > 49, R−B > 55, R > 132 dan G < 202. Ujung adalah rata-rata x pada 14 baris teratas dari bagian terpilih. Y menyatakan baris pertama. Area dan pusat x dihitung dari seluruh piksel terpilih. Cari pusat pita abu-abu < 121 terpanjang pada y ujung + 19 di x421 sampai 454 serta x510 sampai 542. Kurangi x ujung dengan titik tengah antara kedua tepi. Selisih membantu mengurangi gerak kamera, meski rotasi, perubahan skala dan perubahan bentuk tetap berpengaruh.

### Tawa

Rata-ratakan tujuh kolom x637 sampai 643. Ambil awal pita putih kedua (abu-abu > 229, panjang minimal 4, mulai setelah y41) sebagai akhir mulut. Cari ujung pita gelap terakhir (< 75, panjang minimal 9) sebelum pita putih itu sebagai bawah kumis. Selisihnya mencakup garis bibir bawah. Akhir pita putih adalah batas janggut. Pita putih pertama sepanjang lebih dari 12 piksel yang mulai di y36 sampai 156 memberi jarak antara rambut dan kumis. Lebar pada y178 memakai dua tepi gelap terluar (< 102, panjang minimal 5) di x437 sampai 843. Ini hanya proksi skala di dekat pelipis. Pada beberapa pose garis bibir menyatu dengan kumis. Jangan pakai metode ini untuk figur lain tanpa kalibrasi ulang.

### Uji kurva

Ambil t = F − 66662. Pakai 40 frame pertama untuk menaksir dua model. Model dua pose menguji offset 0 sampai 13, kelas = floor((t + offset)/7) mod 2. Tinggi per kelas ialah median. Galat mutlak rata-rata minimum pertama memberi offset 0 dengan tinggi 62 dan 72. Model delapan titik memakai pasangan (fase, px) (0,9), (5,89), (10,65), (15,88), (20,62), (25,87), (26,87), (31,30). Interpolasi lurus menuju titik berikut, kembali ke (40,9). Fase t mod 40. Bekukan keduanya. Hitung rata-rata |prediksi − tinggi_px| pada 120 baris berlabel uji. Baris di luar pengujian tidak masuk skor. Pemilihan titik berdasarkan pengamatan gerak ini membuat pengujian bersifat diagnostik dalam satu bidikan.

## Irisan dan geometri tambahan

- [Tinta](tinta.csv) memuat irisan manual terpilih dengan piksel < 122. Di sini kedua ujung **masuk** hitungan. Bila irisan x, kolom sumbu_tetap adalah x dan awal dan akhir menyatakan y. Empat irisan alis dan kelopak dari gambar pembanding 2560 × 1440 memakai nama sumber `jeruk_tinta`. Pisahkan keempat baris itu saat menghitung ukuran acuan. Tinggi isi mata dibedakan dari lebar garis. Efek antialias, kemiringan goresan, kompresi dan warna lokal membatasi presisi.
- [Nat lantai](nat.csv) memakai x = m × y + b. Telusuri piksel tergelap dekat jalur nat pada ubin, singkirkan perpotongan mendatar yang lemah, lalu pasang garis. Pada F19800 dua garis pertama yang terlihat ditelusuri di y340 sampai 625, dua berikutnya di y340 sampai 481. Cari titik yang meminimalkan jumlah kuadrat x − m × y − b untuk satu frame. Angka m dan b dibulatkan. Kesalahan pemilihan nat lebih penting daripada pecahan piksel.
- [Perpindahan](ruang.csv) memakai maksimal 150 titik sudut Shi-Tomasi per wilayah pada frame pertama (kualitas 0,015, jarak 6 piksel), Lucas-Kanade piramida 23 × 23 hingga level 4 ke frame akhir dan transformasi keserupaan dengan RANSAC, toleransi 1,5 piksel. Inlier adalah jumlah titik yang mendukung transformasi. Geser dihitung di patokan, bukan pusat layar. Gerak objek dan kamera dapat bercampur. Hasil merangkum dua ujung waktu, bukan jalur setiap frame.

## Cara memeriksa ulang

[Skrip ukur akting](../../../.agents/skills/hypoverum/scripts/ukur_akting.py) memerlukan Python dengan NumPy dan OpenCV. Jalankan dari akar repositori dengan [video acuan lokal](../../../.agents/skills/hypoverum/references/video/acuan-utama.mp4) di profil Hypoverum.

```sh
hasil=$(mktemp -d)
python3 .agents/skills/hypoverum/scripts/ukur_akting.py .agents/skills/hypoverum/references/video/acuan-utama.mp4 "$hasil"
for nama in aula podium lidah pasar tertawa; do
  cmp "$hasil/$nama.csv" "research/hypoverum/ukur-akting/$nama.csv" || exit 1
done
```

Skrip mencocokkan sidik berkas sebelum membaca frame. Perbedaan dekoder dapat memengaruhi piksel di dekat ambang. Irisan manual, perpindahan lapisan, nat dan pemindaian global memerlukan pengukuran terpisah.

## Hasil ekspor Kiriman Bersayap

Dua tabel tambahan berasal dari film *Kiriman Bersayap*, 2560 × 1440, 60 fps. [Laporan penerapan](../hasil-wajah.md) membedakan pengukuran terhadap film dari pengujian kurva pada video acuan.

- [Hasil tinta](hasil-tinta.csv) memakai abu-abu < 122 pada F0. Lebar kepala 1.077 px berasal dari lebar siluet PNG berambut di y699 dengan alfa > 128, dikalikan 440/516,068 sesuai proyeksi saat itu. Tebal setara memakai skala 486/1.077. Satuan dan koordinat acuan ada di [tinta](tinta.csv).
- [Hasil tawa](hasil-tawa.csv) memasangkan F170 sampai F249 dengan F66702 sampai F66781, dua putaran pertama berlabel uji. Rata-ratakan tujuh kolom berpusat pada x hasil proyeksi kepala. Ambil ujung pita abu-abu < 75 sepanjang lebih dari 65 px yang bermula pada y588 sampai 867 untuk bawah kumis. Ambil ujung pita gelap terakhir sesudahnya yang bermula sebelum y1028 dengan panjang minimal 6 px untuk bibir. Kolom selisih adalah 100 kali nilai mutlak selisih bukaan dibagi puncak masing-masing. Bila dua frame berurutan sama tinggi, pilih puncak pertama.
