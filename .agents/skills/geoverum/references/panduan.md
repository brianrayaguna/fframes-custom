# Panduan produksi Geoverum

## Cara membaca panduan

Jika dua arahan bertentangan, ikuti urutan ini:

1. Arahan pengguna dan catatan proyek.
2. Isi rekaman narasi, termasuk durasi, jeda, napas, dan tawa.
3. Kejelasan bukti di layar.
4. Keterbacaan caption.
5. Nilai awal dalam panduan ini.

Istilah dan satuan:

- **Nilai awal** adalah angka untuk percobaan pertama. Ubah jika hasil render menunjukkan masalah.
- **Bukti** adalah gambar atau bunyi yang mendukung ucapan narator.
- **Kontak** adalah frame saat dua benda bersentuhan.
- **Caption** adalah teks ucapan narator. **Label** adalah nama atau angka pada objek.
- Ukuran memakai kanvas 1080 × 1920 piksel. Untuk kanvas 720 × 1280, kalikan ukuran dan koordinat dengan dua pertiga.
- Nomor frame adalah frame proyek pada 30 fps dan dimulai dari F0. Jika proyek memakai laju lain, ubah durasi ke detik lebih dahulu.
- Nama seperti Kasir atau Laut merujuk pada [video referensi](pengukuran.md). Nomor frame video itu hanya ada di catatan pengukuran.

## Susun adegan mengikuti narasi

### Buka, isi, dan tutup

| Kondisi | Tindakan |
| --- | --- |
| Penonton belum mengenal prosesnya | Buka dengan kesulitan yang terlihat atau pertanyaan narator. |
| Penonton sudah mengenal prosesnya | Buka langsung dengan bagian yang berubah. |
| Hubungan beberapa tokoh perlu dipahami | Buka dengan seluruh kelompok. |
| Jawaban terlihat sebelum narator menyebutnya | Tunda gambar yang membocorkannya. Pertahankan caption sesuai ucapan. |
| Narator sudah menyebut jawabannya | Tunjukkan cara kerjanya. |
| Kalimat terakhir menyambung ke pembuka | Putar akhir dan awal secara berurutan. Jaga setiap kata tetap utuh. |
| Kalimat terakhir selesai di dalam video | Tahan gambar sampai kalimat dan reaksinya selesai. |

### Tampilkan wajah narator

- Tampilkan wajah saat narator bertanya, membatasi klaim, menyimpulkan, atau menutup cerita.
- Beralih ke bukti saat penonton perlu melihat objeknya. Ucapan boleh berlanjut di atas gambar bukti.
- Jika wajah kembali di tengah kalimat, cocokkan [gerak bibir dengan ucapan](../../../../skills/fframes-video/references/captions.md#speech-across-cuts).
- Jika rekaman wajah tidak ada, tahan objek yang sedang dibahas.

### Pilih gambar menurut tujuan

| Tujuan | Tindakan |
| --- | --- |
| Membandingkan hasil | Ulangi gerak yang sama pada dua permukaan. Samakan skala, sudut, dan cahaya. |
| Menjelaskan proses | Pertahankan titik kontak di tengah saat memperbesar. Tahan gambar sampai akibatnya terlihat. |
| Membandingkan jumlah | Tahan angka pertama saat angka kedua muncul. |
| Menunjukkan bukti foto | Tampilkan foto utuh, arahkan mata ke satu detail, lalu perbesar detail itu. |
| Menunjukkan lokasi | Pilih satu bentuk yang mudah dikenali. Tandai tujuan sebelum mendekat. |
| Mengulang kejadian | Ulangi latar, arah gerak, dan bunyi. Ubah hanya bagian yang memberi informasi baru. |
| Mengatur lelucon | Tampilkan informasi pertama, beri jeda, lalu tampilkan pembanding dan reaksi tokoh. |

Jika narator tetap serius, sampaikan lelucon lewat tatapan atau reaksi tokoh. Jika narator tertawa, kosongkan caption selama tawa.

### Hitung mundur dari aksi

1. Tentukan kata yang ditekankan. Contohnya, kata itu diucapkan pada F90.
2. Letakkan kontak pada frame itu.
3. Kurangi durasi gerak. Gerak sepanjang enam interval frame dimulai pada F84.
4. Tahan gambar setelah F90 sampai akibatnya terbaca.

Jika satu aksi melintasi potongan, lanjutkan fase geraknya di sudut kedua. Ulangi ancang-ancang hanya jika ada percobaan kedua. Jangan membekukan proses yang durasinya sedang dijelaskan.

## Atur caption dan label

### Pilih gaya caption

Pakai satu gaya sepanjang video.

| Kondisi | Gaya |
| --- | --- |
| Proyek mengacu pada Tempe, Tahu, Torani, Kasir, Talenan, Permen, atau Nasgor | Teks bergaris tepi |
| Proyek mengacu pada COVID, Dinosaurus, Korea Utara, Operasi, Pulau, Lebah, Amazon, Bakteri, Granat, Puasa, atau Laut | Teks berkotak |
| Proyek tidak punya acuan | Teks bergaris tepi |

| Pengaturan | Teks bergaris tepi | Teks berkotak |
| --- | --- | --- |
| Font | Inter 24pt Bold, bobot 700 | Arial Bold, bobot 700. Cadangan: Inter 24pt Bold |
| Ukuran | 66 px | Arial 53 px atau Inter 54 px |
| Warna huruf | `#FFFFFF` | `#FFFFFF` |
| Pusat horizontal | x = 540 | x = 540 |
| Garis dasar | y = 1396 | y = 1367 |
| Garis tepi | Hitam, 10 px, sudut membulat, digambar di belakang huruf | Tidak ada |
| Kotak | Tidak ada | Hitam, tinggi 84 px, ruang kiri dan kanan 18 px, sudut membulat |
| Bayangan | Hanya jika teks sulit dibaca: salinan hitam 6 px lebih rendah, garis tepi 15 px, opasitas 40% | Tidak ada |
| Posisi saat menutupi aksi | y = 1565 | y = 1424 atau y = 1467 |

"24pt" adalah bagian dari nama font Inter, bukan ukuran huruf. Pindahkan caption untuk satu kelompok frasa, lalu kembalikan ke posisi utama saat segmen berganti.

### Ganti caption

- Ganti caption saat narator berganti frasa. Pergantian gambar tidak mengatur pergantian caption.
- Mulai dengan dua atau tiga kata dalam satu baris.
- Satukan angka dengan satuannya, dan kata pembatas seperti "hampir" dengan angkanya.
- Pakai huruf kecil kecuali untuk nama dan singkatan.
- Pertahankan kata pembatas seperti "hanya" atau "belum".
- Jika gambar berganti sebelum frasa selesai, tahan caption sampai kata terakhir.
- Jika balon ucapan atau label sudah memuat seluruh frasa, sembunyikan caption utama.
- Jika frasa lebih lebar dari 860 px, pecah di batas frasa. Jangan kecilkan hurufnya.
- Jika belum ada penanda waktu, pakai nilai awal 0,5 detik untuk satu kata, 0,8 detik untuk dua kata, 1,1 detik untuk tiga kata, 1,4 detik untuk empat kata, dan 1,6 detik untuk lima kata.

### Label dan angka

- Pakai Inter 18pt ExtraBold, bobot 800, huruf kapital putih, kotak merah `#FC0000`, dan jarak antarhuruf −1 px.
- Atur ukuran huruf sampai tinggi kapital mencapai 40% sampai 46% tinggi kotak satu baris.
- Letakkan label dekat objeknya. Samakan tinggi kotak untuk dua pilihan yang berdampingan.
- Jika objek menjauh, kecilkan label bersama objek.
- Tahan nilai akhir dan satuannya selama 1 detik sejak keduanya lengkap. Jangan biarkan objek lain menutupinya.

| Hubungan | Penunjuk |
| --- | --- |
| Satu detail | Panah putih melengkung |
| Lintasan | Garis putus-putus |
| Beberapa objek ke satu penjelasan | Garis tipis berujung lingkaran |

## Atur gerak dan warna

Pisahkan latar, tubuh, lengan, mata, benda, bayangan, penunjuk, dan caption sebagai lapisan. Samakan perspektif dan arah cahayanya. Arahkan pupil ke benda berikutnya sebelum tangan bergerak.

| Kondisi | Gerak |
| --- | --- |
| Bukti baru perlu segera terlihat | Potong langsung. |
| Pertanyaan masih sama | Pertahankan sudut. |
| Detail perlu dilihat dan letaknya jelas | Potong langsung ke detail. |
| Detail perlu dilihat dan letaknya belum jelas | Ikuti tangan atau penunjuk, lalu perbesar dalam 6 sampai 10 frame. |
| Dua benda berbentuk serupa | Sejajarkan pusat dan ukurannya, lalu potong langsung. |
| Objek masuk | Perbesar cepat, lalu perlambat sampai berhenti. Tambahkan pantulan kecil hanya untuk bahan lentur. |
| Waktu cerita berubah | Pertahankan posisi objek. Ganti latar di tengah gangguan garis digital selama 1 detik. Tambahkan ikon maju atau mundur jika arah waktunya belum jelas. |
| Dua tampilan tempat yang sama dibandingkan | Sejajarkan patokannya. Geser garis putih ke tengah, tahan 0,7 detik, lalu keluarkan. |
| Bentuk berubah dalam dua tahap | Tutup bentuk lama dengan siluet putih, ganti bentuknya, lalu pulihkan tekstur. |

- Hentikan efek kabur sebelum bukti perlu dibaca. Jaga caption tetap tajam.
- Redupkan atau kaburkan latar yang mengalihkan perhatian dari objek.
- Setelah koreksi warna, periksa apakah noda, serat, dan goresan masih terlihat.

### Susun kolase dan dokumen

- Pilih satu contoh yang menjawab ucapan narator. Tampilkan beberapa contoh sekaligus hanya untuk menunjukkan keragaman.
- Pisahkan contoh yang angkanya perlu dibaca.
- Jika beberapa bukti berasal dari kejadian berbeda, tulis keterangan bahwa contohnya terpisah.
- Pertahankan rasio gambar dan tepi dokumen asli.
- Beri label "reka ulang" pada adegan yang dapat dikira rekaman kejadian.
- Untuk potongan kertas, ikuti [gerak bertahap](../../../../skills/fframes-video/references/design.md#mixed-media). Kurangi geraknya jika tulisan sulit dibaca.

## Pilih musik

1. Dengarkan narasi dan bunyi tindakan sebelum memilih musik.
2. Pilih tempo menurut ritme ucapan. Tabel di bawah berisi perkiraan dari video referensi.
3. Pakai bagian lagu yang mereda saat penonton perlu mendengar kontak atau reaksi.
4. Jika akhir video menyambung ke awal, hindari aksen penutup yang keras.

| Contoh | Tempo (ketukan per menit) | Susunan |
| --- | ---: | --- |
| Kasir | 85 | Nada pendek seperti tuts atau bilah kayu |
| Talenan dan Nasgor | 107 | Petikan jarang, lalu ketukan bernada tinggi pada paruh kedua |
| Permen | 120 | Dua frasa melodi bergantian, bas lebih kuat di pertengahan |

## Sinkronkan efek suara

Letakkan aksen bunyi pada kontak, bukan awal berkasnya. Contoh: kontak terjadi pada detik 2,400 dan aksen berada 0,085 detik dari awal berkas. Mulai trek pada detik 2,315. Jika berkas memakai `offset` atau `rate`, ikuti [rumus waktu aksen](../../../../skills/fframes-video/references/audio.md#timing-an-accent).

| Aksi | Bunyi |
| --- | --- |
| Sapuan pendek | Letakkan aksen pada gerak tercepat. Cari "short airy bass whoosh". |
| Perubahan skala besar | Mulai embusan rendah sebelum gambar berganti. Cari "deep transition rumble". |
| Pergantian waktu | Pakai bunyi putar balik hanya jika arah waktu belum jelas dari gambar. |
| Gesekan | Teruskan bunyi selama alat menyentuh permukaan. Ganti karakternya saat bahan berubah. |
| Cairan | Pakai satu bunyi tuangan meski sudut berubah. Pendekkan ekornya jika menutupi ucapan. |
| Label | Jangan beri klik sebagai bawaan. Tambahkan klik jika nama perlu penekanan. |
| Beberapa objek muncul | Beri bunyi mengikuti kemunculan tiap kelompok, bukan ketukan musik. |

- Jika satu gerak melintasi beberapa sudut, pakai satu bunyi.
- Ulangi bunyi untuk gerak yang fungsinya sama. Jangan ulangi jika pendengar akan mengira ada tindakan kedua.
- Jika bunyi membuktikan perbedaan bahan, samakan kenyaringan kedua contoh dan dengarkan tanpa musik. Jika kenyaringannya sendiri yang menjadi bukti, pertahankan selisih asli rekaman.

## Periksa hasil

1. Putar tanpa suara. Periksa urutan aksi, caption terpanjang, dan frame sebelum serta sesudah setiap kontak cepat.
2. Dengarkan tanpa gambar pada volume rendah, lalu dalam mono. Periksa setiap kata yang mengubah makna kalimat.
3. Putar hasil ekspor pada kecepatan normal di layar ponsel. Pastikan tombol aplikasi tidak menutupi caption.
4. Jika akhir menyambung ke awal, periksa satu putaran penuh.
5. Jalankan `audio at` untuk trek aktif dan `audio analyze` untuk campuran.
6. Ikuti target kenyaringan proyek atau platform. Jika tidak ada target, pakai −14 LUFS terintegrasi sesuai [panduan audio](../../../../skills/fframes-video/references/audio.md#check-the-mix). Kenyaringan video referensi bukan target.
7. Ukur ulang puncak sejati setelah enkode AAC. Jaga nilainya di bawah −1 dBTP.
8. Cocokkan durasi audio, durasi gambar, dan jumlah frame. Pastikan semua aset muncul.
