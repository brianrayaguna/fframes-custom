# Tujuh video tambahan

Dari sepuluh berkas yang diperiksa, tiga memiliki SHA-256 yang sama dengan berkas di [daftar sumber utama](data/sumber.csv). Ketiganya sudah dibahas di [Pulau](pulau.md), [Lebah](lebah.md), dan [Operasi](operasi.md).

Laporan ini hanya mencakup tujuh video lainnya. [Perbandingan sepuluh video](pengukuran.md#tempo-dan-bentuk-gambar-pada-sepuluh-video) membahas durasi adegan, posisi caption, dan perubahan gambar. Analisis ini tidak memeriksa kebenaran klaim narasi.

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

Adegan terlama ada di Tiket pesawat. Selama 9,40 detik, kamera tetap mengarah ke bilah turbin. Retakan muncul, melebar, lalu mematahkan bilah sebelum turbin meledak. [Catatan adegan](data/ringkas-adegan.csv) menempatkan awalnya pada detik 15,883 dan pergantian gambar berikutnya pada detik 25,283.

Di Kaca mobil, palu dan pecahan keramik mengenai jendela yang sama. Di Burung, dua tokoh bergantian duduk di bangku yang sama. Sudut kamera yang tetap memudahkan penonton membandingkan hasilnya.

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

## Pemeriksaan per frame

| Adegan | Pengamatan |
| --- | --- |
| Silang merah | Di Burung, dua garis mulai muncul dari kanan pada detik 26,7. Silang selesai sekitar 18 frame kemudian. Gambar menjadi kelabu, lalu muncul caption "enggak". Di Titanic, silang terbentuk dalam sekitar 10 frame. Angka satu miliar baru terlihat lengkap selama 5 frame saat silang mulai menutupinya. |
| Peralihan ke gambar mikroskopis | Di Titanic, pada detik 38,3 sampai 38,8, cawan membesar dan warna di tepinya terpisah. Label merah ikut membesar hingga keluar layar. Bakteri kemudian terlihat dalam bingkai lingkaran. |
| Peralihan ke rak bawah | Di Supermarket, pada detik 27,9 sampai 28,3, kamera turun. Gambar rak tampak kabur ke arah vertikal. Caption tetap tajam di tempatnya. |
| Panah | Di Kaca mobil dan Titanic, panah putih terlihat di atas latar gelap. Di Tiket pesawat, panah hitam terlihat di atas logam terang. |
| Kontak palu | Di Kaca mobil, palu mundur lalu menyentuh kaca saat caption "kaca samping" muncul. Gelombang melingkar menyebar dari titik kontak. |

## Metode dan batas

| Pengukuran | Cara ukur dan batasnya |
| --- | --- |
| [Adegan](data/ringkas-adegan.csv) | Lembar kontak memuat dua gambar per detik. Dari taksiran awal, batas tiap adegan bergeser ke perubahan gambar terbesar dalam jarak 0,35 detik. Batas transisi bertahap tetap berupa perkiraan. Satu adegan dapat memuat beberapa gerak. |
| [Caption](data/ringkas-caption.csv) | Pengenal teks macOS membaca sepuluh gambar per detik. Ketelitian waktunya 0,1 detik. Celah hingga 0,3 detik digabung dengan caption sebelumnya. Pada Pulau, hasilnya 52 caption, sama dengan pengukuran per frame. Pada Operasi, dua caption terbelah sehingga jumlahnya 46 alih-alih 44. Pada tujuh video ini, potongan yang terbaca terpisah digabung kembali. |
| Caption Supermarket | Tulisan pada kemasan mengganggu pembacaan. Beberapa ejaan dikoreksi dengan melihat gambar. Sebagian frasa pendek mungkin terlewat. Median durasi caption hanya mencakup enam video lain. |
| Posisi | Kolom `bawah_teks_px` menunjukkan tepi bawah bidang teks. Pada Pulau dan Operasi, letaknya sekitar 13 piksel di bawah garis dasar huruf. |
| Cahaya | Y50 adalah median dari nilai tengah luma setiap frame pada gambar 144 × 256. |
| Suara | Filter `loudnorm` FFmpeg mengukur kenyaringan dan puncak sinyal. Musik dan efek suara pada tujuh video ini belum diperiksa dengan mendengarkan rekaman. |
