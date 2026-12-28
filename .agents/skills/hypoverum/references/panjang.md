# Video panjang 16:9

Berkas ini mengatur babak, komposisi, peta, suara, dan urutan kerja video 16:9. Baca [panduan produksi](panduan.md) terlebih dahulu. Nilai awal untuk kedua format ada di [tabel format](panduan.md#pilih-format). Asal angkanya ada di [pengukuran video panjang](../../../../research/hypoverum/video-panjang.md).

## Susun babak

Ikuti urutan rekaman. Cari bagian berikut di dalam rekaman, lalu beri gambar yang sesuai. Lewati bagian yang tidak ada.

| Bagian | Waktu acuan | Gambar |
|---|---|---|
| Kejadian pembuka | 0–40 detik | Mulai di tengah satu kejadian. Tetap di satu tempat dan ganti sudut kamera. |
| Pertanyaan besar | 40–60 detik | Tampilkan 3–4 cuplikan pendek dari babak yang akan datang. |
| Judul | Sebelum 1:10 | Tulis judul sebagai huruf 3D di adegan. |
| Latar belakang | Sampai babak pertama | Mundur ke awal cerita lewat peta atau metafora. |
| Kembali ke pembuka | Saat narasi mencapai kejadian itu | Ulangi tempat, kostum, dan sudut kamera pembuka. |
| Babak utama | Menurut rekaman | Beri [penanda babak](#tandai-babak) di awal setiap babak. |
| Akibat | Setelah puncak cerita | Tahan komposisi yang sama, lalu ubah keadaannya. |
| Penutup | Kalimat terakhir | Tampilkan tokoh utama di tempat tenang. |

- Tentukan 3–5 babak. Tulis pertanyaan yang dijawab setiap babak dalam daftar adegan.
- Akhiri setiap babak dengan akibat atau pertanyaan yang belum terjawab.
- Pilih 2–4 gambar yang berulang, misalnya satu benda atau satu sudut ruangan. Ubah keadaannya setiap kali muncul.
- Jangan menambahkan bagian sponsor atau ajakan yang tidak ada dalam rekaman.

### Tandai babak

Pakai satu bentuk penanda sepanjang video. Mulai dengan deretan kotak yang jumlahnya sama dengan jumlah babak.

1. Kaburkan adegan yang sedang tampil dengan `Peralihan::kabur`. Jangan memakai latar polos.
2. Masukkan judul dan kotak dari tepi layar selama 0,5–0,8 detik.
3. Bubuhkan cap pada kotak babak itu saat narator menyebut babaknya. Letakkan bunyi cap pada frame kontak.
4. Biarkan kotak berikutnya kosong agar penonton tahu masih ada babak lain.
5. Tahan sekitar 3 detik, lalu pudarkan selama 0,75 detik. Batasi seluruh penanda hingga 6 detik.

Jika jumlah babak mengungkap jawaban, pakai nama babak tanpa kotak kosong.

## Jaga perhatian

- Ganti jenis gambar setiap 20–60 detik. Pilih tokoh dalam tempat, peta, benda dari dekat, papan data, arsip berbingkai, atau metafora.
- Untuk cerita sejarah, mulai dengan pembagian waktu berikut: tokoh dalam tempat 50%, peta 25%, metafora 10%, serta benda, papan, dan arsip 15%.
- Di dalam adegan panjang, tambahkan unsur satu per satu saat disebut. Contoh: bendera, nama, lalu angka.
- Untuk mengganti topik tanpa potongan, ubah jarak kamera. Contoh: kamera mundur selama 0,5 detik hingga terlihat bahwa peta itu tampil di layar ruang rapat.
- Tahan gambar 3–5 detik setelah rangkaian yang ramai atau saat narator berhenti.
- Jelaskan gagasan abstrak dengan benda yang bergerak. Contoh: bidak catur untuk penyingkiran lawan politik.

### Lelucon

- Munculkan benda lucu 0,1–0,3 detik setelah kata pemicunya. Tahan sekitar 1 detik.
- Buat lelucon dari keadaan, ekspresi, atau benda dalam cerita. Hindari meme, tokoh berhak cipta, dan karikatur agama, suku, atau gender.
- Beri jarak minimal satu adegan antara lelucon dan pembahasan korban.

### Korban dan kekerasan

- Tunjukkan akibat tanpa darah atau tubuh yang terluka. Pakai tempat kosong, benda yang tertinggal, siluet, atau nisan.
- Sebut peristiwa kematian dengan tanggal dan tempat. Jangan memperagakan eksekusi.
- Tahan gambar sampai kalimat selesai. Akhiri dengan memudar ke hitam selama 0,5 detik sebelum topik berikutnya.
- Jika narator menyebut angka korban, tampilkan angkanya beserta sumber atau rentangnya.

## Susun gambar mendatar

Persentase dihitung terhadap lebar atau tinggi kanvas.

| Susunan | Nilai awal |
|---|---|
| Tokoh seluruh badan | Tinggi 60–80%, berdiri di sepertiga kiri atau kanan |
| Tokoh setengah badan | Kepala setinggi 35–60%, sisi lain untuk benda atau tulisan |
| Dua tokoh | Pusat di x 33% dan 70%, dengan celah di tengah |
| Penyaji dan papan | Tokoh di x 0–30%, isi papan di x 30–95% |
| Kedalaman | Bahu atau kepala di latar depan, tokoh utama di tengah, tokoh lain kecil di belakang |
| Kerumunan | Dua atau tiga baris yang mengecil ke belakang |
| Lencana tahun | Pojok kanan atas, lebar sekitar 15–20%, jarak dari tepi 4% |
| Nama tokoh | Di sisi kosong tokoh atau y 72–82% |

- Mulai dari `Kamera::UTUH_DATAR`, `Kamera::BADAN_DATAR`, atau `Kamera::WAJAH_DATAR`. Geser `tuju` ke samping agar tokoh berada di sepertiga layar.
- Isi kedua sisi kanvas dengan benda dari tempat adegan. Periksa tepi kiri dan kanan karena tempat dari pustaka semula disusun untuk layar tegak.
- Pertahankan lencana tahun di posisi yang sama selama periodenya. Ganti angkanya saat narator berpindah tahun.

## Gerakkan peta

Pustaka belum memuat peta siap pakai. Bangun peta di proyek episode dari `projects/aset-bersama/maps/`.

1. Gunakan peta datar bertekstur kertas. Pakai warna krem untuk wilayah netral dan satu warna tetap untuk setiap pihak.
2. Tampilkan wilayah utuh, lalu dekati tempat yang disebut selama 0,5–2,5 detik.
3. Tunjukkan serangan secara berurutan: pasukan muncul, bergerak, kontak, bekas, lalu warna wilayah berubah.
4. Rambatkan warna dari batas wilayah saat wilayah direbut. Diamkan garis batas selama tidak ada pihak yang maju.
5. Letakkan tokoh di atas peta dengan tinggi 40–70% kanvas. Beri bayangan pada titik pijaknya.
6. Tulis nama negara dan kota hanya saat dibahas. Gunakan huruf setinggi minimal 28 px pada kanvas 1920 × 1080.
7. Cocokkan batas wilayah dengan tahun cerita. Beri keterangan "ilustratif" jika lokasi pasukan tidak tepat.

## Tampilkan arsip

- Letakkan foto atau rekaman di dalam benda, misalnya televisi, bingkai, atau koran. Benda masuk selama 0,5–0,7 detik sementara latarnya kabur.
- Tulis sumber dan tahun arsip di dekat bingkai.
- Periksa izin pemakaian sebelum memasukkan arsip.

## Potong dan pindahkan adegan

- Tempatkan potongan 0,1–0,4 detik sebelum kalimat baru, saat narator mengambil jeda. Jika gambar baru mengungkap jawaban, potong tepat pada kata penentunya.
- Gunakan potongan langsung untuk sebagian besar peralihan.
- Gunakan peralihan berikut hanya jika sesuai dengan tujuannya.

| Tujuan | Peralihan | Lama |
|---|---|---|
| Berpindah subjek dalam satu ruang | Pindah fokus | 0,2–0,6 detik |
| Berpindah dari adegan ke peta | Larut dengan satu benda yang tetap di tempat | 0,4–0,9 detik |
| Berpindah tempat dengan cepat | `Peralihan::geser` | 0,2–0,4 detik |
| Menutup bagian yang berat | Memudar ke hitam | 0,5 detik |

## Susun suara video panjang

- Ganti lagu pada awal babak. Gunakan `fade_out` dan `fade_in` yang bertumpuk 1–2 detik.
- Pakai 4–6 lagu untuk video 20–30 menit. Sesuaikan jumlahnya dengan jumlah babak.
- Hentikan musik 1–2 detik sebelum bagian yang berat atau jawaban utama.
- Gunakan bunyi yang sama untuk setiap penanda babak.

## Kerjakan per babak

1. Buat satu berkas Rust untuk setiap babak. Implementasikan setiap adegan sebagai `Scene` dengan nama yang memuat nomor babak, misalnya `B2Peta`.
2. Turunkan awal dan akhir adegan dari waktu kata dalam rekaman. Simpan di satu daftar agar semua babak memakai waktu yang sama.
3. Bangun tokoh, tempat, dan tekstur sekali di konstruktor. Bagikan ke semua babak.
4. Muat narasi dan musik lewat `MediaDirectory`, bukan `include_media_dir!`, agar rekaman panjang tidak masuk ke berkas program.
5. Buat animatik seluruh narasi dengan bentuk sederhana. Tonton sampai akhir sebelum memperinci adegan.
6. Kerjakan pembuka terlebih dahulu. Render pembuka dengan `render <rentang> --draft`, lalu lanjutkan ke babak berikutnya.
7. Ukur waktu render 10 detik pada adegan terberat dengan ukuran akhir. Perkirakan waktu seluruh video sebelum memulai render akhir.
8. Render seluruh video menjadi satu berkas setelah semua babak lolos pemeriksaan.

## Siapkan akhir video dan berkas pendamping

- Sisakan 8–12 detik setelah kalimat terakhir untuk elemen layar akhir YouTube. Lanjutkan adegan penutup dan sisakan ruang untuk dua video. Jangan menulis kredit di layar.
- Tulis `output/<nama>.srt` dari waktu kata rekaman. Isi setiap subtitle dengan satu atau dua baris. Batasi setiap baris hingga 42 karakter dan pecah baris pada batas frasa.
- Tulis daftar bab dalam dokumen deskripsi. Mulai dari 0:00, isi minimal tiga bab, dan beri setiap bab waktu paling sedikit 10 detik.

## Periksa video panjang

- [ ] Kejadian pembuka dan pertanyaan besar dapat dipahami tanpa mengetahui judul.
- [ ] Setiap babak dibuka dengan penanda yang sama dan jumlah kotaknya benar.
- [ ] Tidak ada rentang lebih dari 60 detik dengan jenis gambar yang sama.
- [ ] Tidak ada gambar yang diam lebih dari 5 detik, kecuali saat narasi membahas korban.
- [ ] Tokoh, benda, dan tulisan memakai kedua sisi kanvas. Tepi tempat tidak terlihat kosong.
- [ ] Tahun, warna pihak, dan batas wilayah tetap sesuai antarbabak.
- [ ] Lelucon tidak berdampingan dengan pembahasan korban.
- [ ] Berkas `.srt` dan daftar bab cocok dengan video akhir.
- [ ] Narasi tetap selaras dengan gerak mulut pada awal, tengah, dan akhir video.
