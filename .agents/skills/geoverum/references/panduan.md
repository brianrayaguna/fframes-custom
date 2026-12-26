# Panduan produksi Geoverum

Baca [aturan produksi bersama](../../../bersama/produksi.md) lebih dahulu. Berkas itu memuat urutan prioritas, istilah, satuan, waktu bunyi, dan pemeriksaan umum. Panduan ini hanya memuat aturan khas Geoverum.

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

Jika pengguna tidak memilih, pakai teks bergaris tepi. Pakai teks berkotak jika pengguna memintanya atau jika episode melanjutkan seri yang memakainya.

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
- Pakai huruf kecil kecuali untuk nama dan singkatan.
- Jika gambar berganti sebelum frasa selesai, tahan caption sampai kata terakhir.
- Jika balon ucapan atau label sudah memuat seluruh frasa, sembunyikan caption utama.
- Jika frasa lebih lebar dari 860 px, pecah di batas frasa.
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
2. Pilih tempo menurut ritme ucapan. Tabel di bawah berisi pilihan awal.
3. Pakai bagian lagu yang mereda saat penonton perlu mendengar kontak atau reaksi.
4. Jika akhir video menyambung ke awal, hindari aksen penutup yang keras.

| Tempo (ketukan per menit) | Susunan |
| ---: | --- |
| 85 | Nada pendek seperti tuts atau bilah kayu |
| 107 | Petikan jarang, lalu ketukan bernada tinggi pada paruh kedua |
| 120 | Dua frasa melodi bergantian, bas lebih kuat di pertengahan |

## Sinkronkan efek suara

Hitung awal trek dengan [aturan suara bersama](../../../bersama/produksi.md#suara).

| Aksi | Bunyi |
| --- | --- |
| Sapuan pendek | Letakkan aksen pada gerak tercepat. Cari "short airy bass whoosh". |
| Perubahan skala besar | Mulai embusan rendah sebelum gambar berganti. Cari "deep transition rumble". |
| Pergantian waktu | Pakai bunyi putar balik hanya jika arah waktu belum jelas dari gambar. |
| Gesekan | Teruskan bunyi selama alat menyentuh permukaan. Ganti karakternya saat bahan berubah. |
| Cairan | Pakai satu bunyi tuangan meski sudut berubah. Pendekkan ekornya jika menutupi ucapan. |
| Label | Jangan beri klik sebagai bawaan. Tambahkan klik jika nama perlu penekanan. |
| Beberapa objek muncul | Beri bunyi mengikuti kemunculan tiap kelompok, bukan ketukan musik. |

- Ulangi bunyi untuk gerak yang fungsinya sama. Jangan ulangi jika pendengar akan mengira ada tindakan kedua.
- Jika bunyi membuktikan perbedaan bahan, samakan kenyaringan kedua contoh dan dengarkan tanpa musik. Jika kenyaringannya sendiri yang menjadi bukti, pertahankan selisih asli rekaman.

## Periksa hasil

Jalankan [pemeriksaan akhir bersama](../../../bersama/produksi.md#pemeriksaan-akhir), lalu periksa hal berikut:

1. Periksa caption terpanjang dan setiap kata yang mengubah makna kalimat.
2. Jika akhir menyambung ke awal, periksa satu putaran penuh.
3. Jika proyek dan platform tidak menentukan kenyaringan, pakai −14 LUFS terintegrasi sesuai [panduan audio](../../../../skills/fframes-video/references/audio.md#check-the-mix).
4. Pastikan semua aset muncul.
