# Apa yang menghubungkan dua gambar?

Saat gambar berganti, penonton bisa mengikuti benda, arah gerak, bunyi, atau pertanyaan yang belum terjawab. Keempatnya dapat berlangsung melintasi potongan. Sebaliknya, dalam satu pengambilan gambar, aksi bisa selesai jauh sebelum penonton sempat membaca hasilnya.

## Cakupan

Sebanyak 22 sumber mencakup 16 video YouTube, tiga artikel dan tiga rekaman penjelasan proses penyuntingan. Dua artikel menyertakan lima video bersuara. Total durasi [24 rekaman](cakupan.csv) sekitar 4 jam 57 menit 46 detik. Artikel 17 juga memuat empat GIF tanpa suara. Artikel 19 hanya memuat teks dan lima gambar diam.

Tinjauan awal menggunakan satu gambar setiap enam detik dan 573 segmen audio berurutan sepanjang rekaman. Audio diputar pada 2,35 kali kecepatan asli, kecuali sumber 08 pada 3,6 kali. Pemeriksaan berikutnya menggunakan gambar yang lebih rapat dan audio pada kecepatan asli untuk bagian terpilih. Pemeriksaan per frame pada sumber 22 mengukur waktu baca dalam rekaman layar. Jarak antarsampel gambar pada tinjauan awal terlalu lebar untuk mengukur potongan singkat.

Nomor sumber mengikuti panduan `editing-decisions`. Paragraf pertama setiap bagian menjelaskan materi sumber. Paragraf berikutnya mengusulkan cara menguji keputusan penyuntingan. Waktu mengacu pada rekaman masing-masing.

## Hasil audit

| Bagian | Temuan | Cara memeriksa hasil |
| --- | --- | --- |
| `editing-decisions` | Sumber 19 membahas simbol. Sumber 20 menjelaskan susunan suara dan pencarian arsip. Keduanya belum membuktikan kesinambungan gerak dalam contoh lintas lokasi. | Gunakan uji 08 untuk mengikuti gerak. Gunakan 19 untuk menilai pengulangan simbol dan 20 untuk menilai perubahan irama. |
| `fframes-video` | Dalam contoh 02, gambar wajah muncul sebelum aksen. Pada contoh 14, klik terakhir sengaja bergeser dari pergantian gambar. | Tandai awal gambar, puncak gerak dan aksen suara secara terpisah. Pilih titik yang perlu bertepatan dengan ketukan. |
| fframes | Perintah `audio at` sebelumnya memeriksa awal frame sehingga dua waktu berbeda dalam satu frame memberi hasil yang sama. | Periksa sampel sebelum dan tepat saat trek mulai. Bandingkan posisi bunyi dalam berkas asli dan hasil ekspor. |
| [Geoverum](../../.agents/skills/geoverum/SKILL.md) | Contoh 07 dan 16 memperlihatkan cara mempertahankan posisi objek dan kesan satu perjalanan saat sudut berganti. | Ikuti satu barang sampai berpindah tangan. Dengarkan lintasan tanpa gambar dan hitung berapa kali kendaraan terdengar lewat. |
| [Flofarana](../../.agents/skills/flofarana/SKILL.md) | Pada contoh 03 dan 04, reaksi mengubah makna ucapan. Pada contoh 22, waktu baca baru dimulai setelah angka berhenti bergulir. | Dengarkan perubahan nada bicara sebelum memotong jeda. Periksa waktu kontak, kemunculan teks, dan keterbacaan angka secara terpisah. |

## Irama dan cerita

### 01 · [Andrew · The Power of Simple Editing](https://www.youtube.com/watch?v=pdLEHfkwgV8&t=43s)

**00:53–01:01.** Tangan mengambil cangkir bermotif bunga. Sudut pandang berpindah ke atas, cairan dituang, lalu cangkir naik ke bibir. Bunyi pintu lemari, denting cangkir, tuangan dan seruputan menandai tahap yang berbeda.

Ikuti satu benda saat meringkas pekerjaan. Pertahankan langkah yang perlu dipelajari penonton. Untuk menunjukkan barang sudah sampai, perlihatkan siapa yang menerimanya.

### 02 · [Tim Runia · Five Editing Secrets for Storytelling](https://www.youtube.com/watch?v=dhpazqW_OaU&t=529s)

**09:06–09:18.** Wajah di layar laptop sudah terlihat ketika alis terangkat mengikuti aksen musik. Frasa musik yang berulang memudahkan penonton mengantisipasi gerak kecil itu. Gambar kemudian beralih ke tetikus.

Tandai saat gerak mencapai puncak. Mundurkan awal gambar secukupnya agar penonton sempat menemukan wajah. Jika kejutan terletak pada kemunculan wajah, coba tempatkan potongan tepat pada ketukan.

### 03 · [Sleepy Charlie · How to Edit Like a God](https://www.youtube.com/watch?v=D6N_0QChktI&t=137s)

**02:34–02:55.** Kamera menyapu isi kamar dengan cepat. Sekitar 02:45, geraknya berhenti di tumpukan pakaian. Pembicara berganti pendapat tentang mana yang kotor dan bersih hingga mengaku tidak tahu. Tur berlanjut dengan cepat.

Biarkan satu gambar bertahan selama pembicara mengoreksi ucapannya. Coba potong lebih awal dan dengarkan apakah keraguannya masih terasa.

### 04 · [Tommy DeWitt · How I Know When to Cut](https://www.youtube.com/watch?v=o1kDjW1xXSQ&t=520s)

**08:39–08:59.** Pelari menunduk setelah gagal memenuhi batas waktu. Dari sudut rendah, napasnya terdengar di sela nada piano yang pelan. Setelah jeda, ia mengungkapkan rasa bangga. Tangannya tampak mengelus anjing.

Sambungkan kedua kalimat untuk menguji fungsi jeda. Kembalikan tarikan napas dan reaksi jika perubahan perasaan terdengar terlalu mudah.

### 05 · [Y Combinator · How to Make Launch Videos](https://www.youtube.com/watch?v=v12aSIZIXUs&t=2156s)

**35:43–36:08.** Pembahasan pada 33:21 masih menyangkut distribusi. Dalam demonstrasi kendali suara, Spotify terbuka dan gitar menutupi sebagian ucapan. Setelah perintah menurunkan volume sebesar 50 persen, musik terdengar lebih pelan. Angka itu berasal dari perintah lisan.

Susun demonstrasi sehingga hasil tindakan pertama memunculkan kebutuhan berikutnya. Pertahankan perubahan yang bisa didengar saat suara menjadi bukti keberhasilan perintah.

## Gerak dan perhatian

### 06 · [Herman Huang · Why Your Video Transitions Fail](https://www.youtube.com/watch?v=FZS0olGLPIw&t=65s)

**01:09–01:18.** Setelah contoh transisi dengan gangguan gambar dan suara, getaran pendek terdengar saat wajah masih terlihat. Kepala menunduk. Kamera mengikutinya ke ponsel. Nada yang lebih terang menandai notifikasi.

Hilangkan getaran sesaat. Jika alasan kamera bergerak ikut hilang, kembalikan getaran sebelum kepala menunduk. Periksa apakah bunyi kedua masih diperlukan.

### 07 · [Karl Shakur · The Perfect Match Cut Transition](https://www.youtube.com/watch?v=CWb6ldBOhNE&t=184s)

**03:01–03:08 dan 06:46–06:58.** Lingkaran merah menandai pusat roda bus dan sepeda. Kendaraan berganti, pusat roda tetap di tempat. Pada contoh mobil, penyunting memilih posisi dengan memeriksa gambar satu per satu.

Bandingkan pusat, ukuran dan perpindahan objek di kedua sisi potongan. Putar lagi tanpa garis bantu untuk melihat apakah mata tetap mengikuti objek.

### 08 · [HOBO Ae · Flow Editing in After Effects](https://www.youtube.com/watch?v=rLU8DswsFwc&t=172s)

**00:03–00:10 dan 02:52.** Sapuan mendatar menghubungkan penunggang kuda dan mobil. Kilatan mengantar kemunculan pemanah. Ketukan musik terus terdengar. Bagian tutorial memperlihatkan perubahan kurva waktu mobil.

Ikuti satu titik selama beberapa frame di kedua sisi potongan. Cocokkan arah, kecepatan dan tahap geraknya. Jika tangan sudah mengangkat benda, sudut berikutnya dapat langsung melanjutkan angkatan itu.

### 09 · [aaronWORLDD · My Favourite Transition Is Stupidly Simple](https://www.youtube.com/watch?v=XWalJh17XPQ&t=248s)

**04:26–04:38.** Lapisan putih pucat mencapai opasitas sekitar 80–90 persen selama satu frame lalu kembali transparan. Garis wajah masih terlihat di balik kilatan. Musik berlanjut di bawah penjelasan.

Bandingkan potongan langsung dengan kilatan redup dan putih penuh. Pertahankan kilatan hanya jika perubahan cahaya membantu penonton mengikuti perpindahan.

### 10 · [Creative Mind new journey · Motion Graphics With Claude](https://www.youtube.com/watch?v=tsGB-DIwZbo&t=316s)

**05:16–05:54 dan 09:19–09:28.** Narator memilih tampak samping mobil. Bodi merah dan nomor 27 tetap dikenali saat roda dan bagian depan berubah di bawah kursor. Mobil yang selesai diperbaiki kemudian melaju.

Tampilkan kedua keadaan bergantian. Sejajarkan bagian yang tetap agar penonton dapat menunjuk bagian yang berubah. Pertahankan perbedaan bentuk jika pergantian model memang penting.

### 11 · [Andrew · How to Color Grade Like a Pro](https://www.youtube.com/watch?v=RNwucCAbc-Q&t=186s)

**03:16–03:28.** Meja merah menjadi acuan di antara gambar pengunjung restoran. Narator menjelaskan cara membatasi kejenuhan warna dasar lalu menonjolkan warna tertentu.

Cek objek yang pertama kali menarik perhatian. Redupkan warna latar yang mengganggu. Pada peta, pastikan warna penanda status tetap dapat dibedakan.

## Suara

### 12 · [Tim Runia · Three Sound Effects for Storytelling](https://www.youtube.com/watch?v=JOm_EqBoW0M&t=584s)

**09:52–10:04.** Tayangan memperlihatkan gerak headphone, meter dan susunan trek efek. Klik, bunyi yang menguat perlahan, jeda dan hentakan rendah terdengar bergantian. Suara memanjang saat bidang pandang melebar.

Dengarkan efek tanpa musik dan narasi. Sebutkan aksi yang terdengar. Jika dua bunyi memberi kesan ada dua benturan untuk satu kontak, uji versi dengan satu bunyi.

### 13 · [Christopher Balladarez · How I Sound Design My Cinematic Films](https://www.youtube.com/watch?v=MrDjaN-Fos0&t=286s)

**04:49–05:02.** Musik mereda saat seseorang menyapa rombongan di jalur pegunungan. Suara sekitar tetap terdengar. Derap kaki hewan meneruskan irama melewati pergantian sudut kamera.

Cari saat suara lokasi dapat mengambil alih irama. Turunkan musik sebelum sapaan dan dengarkan apakah derap cukup kuat untuk menyambung kedua gambar.

### 14 · [Skymography · How to Sound Design Anything](https://www.youtube.com/watch?v=c0YINYT4Ozw&t=777s)

**13:09–13:22.** Pada rangkaian siluet, satu interval gambar lebih pendek. Penyunting menjelaskan alasan menggeser klik terakhir satu frame lebih lambat, lalu memutar ulang pola bunyinya.

Dengarkan pola klik tanpa gambar. Untuk penanda irama, jaga jarak antarklik. Untuk tepukan yang terlihat, cocokkan bunyi dengan saat kedua tangan bertemu.

### 15 · [Gaku Lange · How I Improved My Sound Design](https://www.youtube.com/watch?v=x7DITSVQChM&t=416s)

**07:30–07:42.** Penyunting memisahkan bagian akhir musik ke trek dengan gema. Nada terakhir meluruh ke dalam jeda. Ketukan sebelumnya tetap terdengar tegas.

Bandingkan akhir yang langsung putus dengan gema pada nada terakhir. Pendekkan gema jika menutupi suku kata berikutnya. Potongan mendadak dapat memperkuat lelucon.

### 16 · [Elliott Sauvage · My Sound Design Process (Škoda)](https://www.youtube.com/watch?v=1SzotB2c7m8&t=646s)

**11:50–12:02.** Mobil mendekat, melintas dan menjauh dalam beberapa sudut gambar. Bunyi lintasan paling kuat di tengah. Penyunting memperagakan kenaikan dan penurunan intensitasnya dengan tangan.

Pejamkan mata dan hitung kendaraan yang terdengar lewat. Untuk satu perjalanan, coba satu trek yang melintasi batas adegan. Mulai bunyi baru jika mobil memang lewat lagi.

## Demonstrasi dan proses kreatif

### 17 · [Skale · Writing a Launch Script](https://x.com/dchernyshuk/status/2132843830336700657)

**Artikel dan [video Jev](https://x.com/i/status/2099925682726002904), 00:00–00:20 dan 01:02–01:14.** Skale memakai perumpamaan tentang tanggung jawab dalam keluarga untuk menjelaskan beban piket pengembang. Video Jev membuka dengan latar belakang pendiri. Dua terminal kemudian berjalan berdampingan dengan kecepatan berbeda.

Pilih bukti sesuai pertanyaan penonton. Riwayat pendiri membantu menjawab siapa yang membuat produk. Perbandingan kinerja memerlukan kondisi pengujian yang jelas sebelum selisih di layar dapat dianggap mewakili kecepatan produk.

### 18 · [VETTED · Fixe Studio on Mixed Media](https://x.com/actuallyvetted/status/2068044580822368455)

Urutan video dalam artikel ialah B, A, C, D sesuai kode di [tabel cakupan](cakupan.csv). Fixe menjelaskan proses mencetak lalu memindai unggahan. Pada klip B, tangan yang memegang uang berganti sudut di F189. Pola uang kertas memenuhi layar sebelum halaman koran muncul di F209. Unggahan menyusul di F271. Di klip A, rekaman wawancara mengantar daftar pekerjaan mendirikan usaha. Klip D beralih dari berita ke kolase ketikan.

**Klip B, 00:10,367 sampai 00:11,067.** Pada 30 fps, F311 sampai F330 memuat sepuluh nilai yang masing-masing bertahan dua frame. Nilai terakhir hanya tampak di F331. F332 sudah berisi teks lain. Bandingkan hasil pindai dengan teks bersih pada ukuran dan durasi yang sama. Jika jumlahnya perlu diingat, uji waktu baca nilai akhir secara terpisah.

**Klip C, 00:04 sampai 00:11,233.** Pada 30 fps, gambar berganti di F120, F150, F181, F210, F240 dan F269. Aksen sekitar 4,13, 5,11, 6,13, 7,11, 8,13 dan 9,11 detik mengikuti pergantian itu. Waktu aksen merupakan perkiraan dari kenaikan spektrum campuran dengan langkah 10 milidetik. Selisih ini tidak menentukan waktu bunyi kontak pada video lain. F294 sampai F336 tampak hitam selama nada menanjak. F337 memperlihatkan panel surya. Bandingkan dengan versi yang menahan gambar sebelumnya sambil mempertahankan suara.

### 19 · [VETTED · Red5 on Editing](https://x.com/actuallyvetted/status/2052724566179610766)

**Artikel dan lima gambar diam.** Red5 membahas pengaruh karya lain, simbol dan keterbacaan tipografi. Gambar menunjukkan pilihan bentuk dan komposisi. Materi ini tidak memperlihatkan urutan gerak atau memperdengarkan suara.

Saat mengulang simbol, tentukan informasi baru yang dibawa kemunculan kedua. Uji keterbacaan dan waktu kemunculannya dalam hasil render.

### 20 · [Beech · GTE × Polymarket](https://quickest-seed-e77.notion.site/GTE-video-breakdown-2a801074825d80aba27dda3393469379)

**04:23–04:35 dan 06:03–06:16.** Beech menjelaskan susunan suara dari pembuka yang pelan hingga intensitasnya meningkat sebelum memilih gambar. Pada bagian kedua ia membahas pencarian arsip. Pratinjau berpindah dari kerumunan ke tangan pada tetikus dan wajah berhelm.

Susun jalur suara sementara untuk menentukan kapan energi berubah. Cocokkan pilihan arsip dengan perubahan itu. Untuk memeriksa kesinambungan satu gerak lintas lokasi, gunakan uji pada bagian 08.

### 21 · [Beech · Whop, GTA-Inspired Spot](https://quickest-seed-e77.notion.site/GTA-video-breakdown-23801074825d80b6b155f1571f27f653)

**05:34–05:46.** Beech berpindah dari tayangan dengan grafis layar ke berkas Figma berisi tata letak ponsel, ikon dan judul. Penjelasannya berlanjut selama perpindahan.

Pisahkan gambar dasar, posisi grafis dan teks yang dapat berubah. Coba nilai harga yang lebih panjang. Periksa apakah telunjuk masih menunjuk kendali yang tepat dan satuan tetap terbaca.

### 22 · [Beech · Whop’s $2B Milestone](https://quickest-seed-e77.notion.site/Whop-2b-video-breakdown-2af01074825d80469a8ee66daa1113f6)

**09:48–10:00 dan 10:17–10:20.** Beech membahas gerak dan irama. Dalam contoh penutup, angka bergulir dari $1,999,999,998 sampai $2,000,000,000 saat kalimat terakhir terdengar. Sebelum gangguan gambar pertama, sedikitnya 18 frame penuh menampilkan nilai akhir dengan jelas, dari sekitar 10:18,675 hingga 10:19,275.

Hitung waktu baca sejak digit terakhir stabil. Putar sekali pada ukuran tayang dan minta penonton menyebut nilai beserta satuannya. Jeda 0,60 detik berlaku untuk rekaman layar ini. Angka yang lebih asing atau satuan yang panjang mungkin memerlukan waktu tambahan.

## Pemeriksaan di fframes

Dua video uji berdurasi lima detik memakai gambar dan suara sintetis. Seluruh 150 frame pada kedua hasil ekspor identik. Ukuran gambar 360 × 640 piksel pada 30 fps. Audio stereo memakai 48.000 sampel per detik. Nomor frame dan sampel dimulai dari nol.

### Perjalanan pada peta

Kendaraan melintasi jembatan saat warna daratan berubah pada F36. Posisi horizontal pusat kendaraan pada F35, F36 dan F37 berturut-turut 175,5, 179,5 dan 183,5 piksel. Satu nada mengiringi perjalanan dari 0,225 sampai 2,175 detik. Puncaknya terjadi pada 1,200 detik. [Panduan Geoverum](../../.agents/skills/geoverum/references/panduan.md#gerakkan-kamera) menerapkan pemeriksaan ini saat sudut pandang berubah.

### Bunyi stempel

Stempel mulai turun pada F96 dan menyentuh kertas pada F102, tepat 3,400 detik. Bekas merah muncul saat kontak. Tulisan "1 cap" muncul pada F110. [Catatan waktu Flofarana](../flofarana/pengukuran.md#waktu-label-dan-bunyi) membedakan awal gerak, saat kontak, dan kemunculan teks.

Puncak ketukan dalam berkas sumber berada pada 0,210 detik. Pemutaran dimulai dari posisi 0,040 detik dengan kecepatan dua kali. Jarak dari awal pemutaran ke puncak menjadi (0,210 − 0,040) ÷ 2 = 0,085 detik. Agar ketukan terdengar saat kontak, [mulai trek](../../skills/fframes-video/references/audio.md#timing-an-accent) pada 3,315 detik.

| Awal trek | Sampel puncak pada WAV dan hasil dekode AAC | Waktu puncak | Selisih dari kontak |
| --- | ---: | ---: | ---: |
| 3,315 detik | 163.200 | 3,400 detik | 0 ms |
| 3,400 detik | 167.280 | 3,485 detik | 85 ms |

### Membaca hasil pemeriksaan

Jalankan subperintah berikut pada video uji dengan waktu yang sama.

```sh
cargo run --release -- audio at 224ms,225ms,1.2s,2.175s --json
cargo run --release -- audio at 3314ms,3315ms,3.4s --json
```

Pada F99, trek ketukan belum aktif di sampel 159.072 dan mulai di sampel 159.120. Perintah `audio at` menunjukkan trek aktif pada sampel yang dipilih. Dengarkan hasil ekspor dan ukur gelombangnya untuk menentukan letak bunyi. Uji ini memeriksa ketepatan waktu. Kejelasan narasi dan waktu baca perlu dinilai dengan materi yang akan ditayangkan.
