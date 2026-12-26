# Tujuh video tambahan

Laporan ini membahas tujuh video yang diukur secara ringkas. Tiga video lain dari kumpulan yang sama, yaitu [Pulau](pulau.md), [Lebah](lebah.md), dan [Operasi](operasi.md), sudah memiliki laporan sendiri. SHA-256 ketiganya sama dengan [daftar sumber lama](data/sumber.csv), sehingga ketiganya tidak dihitung ulang.

Laporan membahas penyuntingan. Kebenaran klaim narasi tidak diperiksa.

## Ringkasan

| Video | Detik | Adegan | Median adegan (detik) | Adegan terlama (detik) | Caption | LUFS | dBTP | Y50 |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Kaca mobil | 40,400 | 16 | 2,20 | 6,87 | 44 | −17,78 | −4,68 | 39,6 |
| Manusia purba | 39,267 | 17 | 1,80 | 6,40 | 44 | −17,25 | −5,04 | 38,1 |
| Titanic | 49,000 | 22 | 2,28 | 5,00 | 50 | −17,62 | 0,14 | 38,8 |
| Menyetir pesawat | 46,800 | 20 | 2,18 | 4,53 | 54 | −17,62 | 0,05 | 33,0 |
| Tiket pesawat | 51,467 | 14 | 3,14 | 9,40 | 39 | −18,72 | −4,70 | 44,6 |
| Burung | 47,300 | 16 | 3,07 | 6,80 | 52 | −17,56 | −5,10 | 37,2 |
| Supermarket | 38,467 | 19 | 2,00 | 3,30 | 53 | −16,18 | −1,80 | 75,1 |

Judul dan SHA-256 tercantum di [ringkas-sumber.csv](data/ringkas-sumber.csv). Enam video memakai caption berkotak. Supermarket memakai caption bergaris tepi.

## Temuan

**Wajah narator cepat berganti dengan gambar.** Enam video dibuka dengan wajah satu layar. Gambar pertama masuk pada detik 0,27 sampai 1,30. Tiket pesawat dibuka dengan klip turbin dan wajah kecil tanpa latar di sepertiga bawah selama 3,42 detik.

**Narator selalu kembali di akhir.** Penutupnya berlangsung 1,00 sampai 3,13 detik dengan median 2,07 detik. Isinya pertanyaan, ajakan, atau lelucon. Enam video juga menampilkan wajah di tengah. Menyetir pesawat tidak.

**Adegan panjang tetap berubah.** Adegan terlama ada di Tiket pesawat pada detik 15,8 sampai 25,3. Retakan muncul, melebar, mematahkan bilah, lalu turbin meledak di sudut yang sama.

**Satu susunan gambar dipakai dua kali untuk membandingkan.** Di Kaca mobil, palu dan pecahan keramik mengenai jendela yang sama. Di Burung, dua tokoh duduk bergantian di bangku yang sama.

## Teknik yang berulang

| Teknik | Video dan waktu dalam detik |
| --- | --- |
| Kisi tipis di latar hitam | Kaca mobil 6,6 dan 30,0. Titanic 29,2. Tiket pesawat 31,6. Burung 3,8. |
| Tangan dari sudut pandang tokoh | Kaca mobil 0,3. Manusia purba 7 dan 35. Menyetir pesawat 13,3, 18, 26,5, dan 33,4. Supermarket 19,9 dan 32,9. |
| Pandangan dari atas | Kaca mobil 3. Manusia purba 16. Titanic 31,4. Menyetir pesawat 41. Burung 20,4 dan 27,8. Supermarket 3,4. |
| Mata kartun pada tokoh | Kaca mobil 18. Manusia purba 0,7. Menyetir pesawat 0,7. Burung 6,3. Supermarket 6,3. |
| Angka berjalan | Manusia purba 2,3. Titanic 18,4. |
| Silang merah untuk menolak | Titanic 19,9. Burung 26,7. |
| Garis putus-putus dengan jarak | Burung 28,5, bertuliskan "5 METER". |
| Ikon mundur atau maju | Titanic 3,5 dan 34. |
| Keadaan berubah di sudut tetap | Titanic 41,5. Lambung utuh berkarat, berlubang, lalu pecah menjadi piksel. |

## Pemeriksaan rapat

- **Silang merah.** Di Burung, dua garis tumbuh dari sisi kanan sejak detik 26,7 dan selesai sekitar 18 frame kemudian. Gambar menjadi kelabu, lalu caption "enggak" muncul. Di Titanic, silang tergambar dalam sekitar 10 frame. Angka satu miliar baru lengkap 5 frame sebelum silang mulai menutupinya. Jeda sependek itu tidak dijadikan patokan waktu baca.
- **Masuk ke skala mikroskopis.** Di Titanic pada detik 38,3 sampai 38,8, cawan membesar dengan tepi warna yang terpisah. Label merah ikut membesar dan keluar layar. Bakteri tampil sesudahnya dalam bingkai lingkaran.
- **Pergeseran ke rak bawah.** Di Supermarket pada detik 27,9 sampai 28,3, kamera turun dengan kabur tegak. Caption tetap tajam dan tidak ikut bergerak.
- **Warna panah.** Panah berwarna putih di latar gelap pada Kaca mobil dan Titanic. Panah berwarna hitam di atas logam terang pada Tiket pesawat.
- **Kontak palu.** Di Kaca mobil, palu mundur lebih dahulu, menyentuh kaca saat caption "kaca samping", lalu gelombang melingkar menyebar dari titik kontak.

## Metode dan batas

- **Adegan.** Pembagian adegan dilakukan dengan mata dari lembar kontak dua gambar per detik. Awal adegan lalu digeser ke perubahan gambar terbesar dalam jarak paling jauh 0,35 detik. Batas pada transisi bertahap merupakan perkiraan. Satu adegan dapat memuat beberapa gerak. Hasilnya ada di [ringkas-adegan.csv](data/ringkas-adegan.csv).
- **Caption.** Teks dibaca dengan pengenal teks macOS pada sepuluh gambar per detik, sehingga ketelitian waktunya 0,1 detik. Celah sampai 0,3 detik disambung ke caption sebelumnya. Pada Pulau, cara ini menemukan 52 caption, sama dengan pengukuran per frame. Pada Operasi hasilnya 46 karena dua caption terbelah, sedangkan pengukuran per frame mencatat 44. Pembacaan yang terbelah digabung pada tujuh video ini.
- **Caption Supermarket.** Tulisan kemasan mengganggu pembacaan. Beberapa ejaan diperbaiki dengan mata dan sebagian frasa pendek dapat terlewat. Durasinya tidak masuk ke median caption.
- **Posisi.** Kolom `bawah_teks_px` adalah tepi bawah bidang teks. Pada Pulau dan Operasi, nilainya sekitar 13 piksel di bawah garis dasar.
- **Cahaya.** Y50 adalah median dari median luma tiap frame pada gambar 144 × 256.
- **Audio.** Kenyaringan dan puncak diukur dengan `loudnorm` FFmpeg. Musik dan efek suara tujuh video ini belum didengarkan, sehingga laporan ini tidak mengubah aturan musik dan efek suara.
