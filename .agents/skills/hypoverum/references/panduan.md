# Panduan produksi Hypoverum

Baca [aturan produksi bersama](../../../bersama/produksi.md) terlebih dahulu. Gunakan [catatan pengukuran](../../../../research/hypoverum/pengukuran.md) untuk menelusuri asal nilai awal.

## Pilih format

Pilih format sebelum menyusun adegan. Jika pengguna tidak menyebut format, gunakan 9:16 untuk rekaman sampai 3 menit dan 16:9 untuk rekaman yang lebih panjang. Untuk 16:9, baca juga [panduan video panjang](panjang.md).

| Unsur | Pendek 9:16 | Panjang 16:9 |
|---|---|---|
| Kanvas | 1080 × 1920, `Kanvas::TEGAK` | 1920 × 1080, `Kanvas::DATAR` |
| Lama adegan | 3–6 detik | 5–12 detik. Pembuka 3–5 detik, peta dan papan paling lama 30 detik. |
| Perubahan di dalam adegan | Setiap 2–3 detik | Setiap 1–3 detik pada peta dan papan, 2–4 detik pada tokoh |
| Sudut kedua | Paling lambat detik ke-2 | Paling lambat detik ke-4 |
| Bantahan atas dugaan keliru | Paling lambat detik ke-5 | Paling lambat 10 detik setelah dugaan disebut |
| Letak potongan | Awal kata pertama, geser paling banyak 3 frame | 0,1–0,4 detik sebelum kalimat |
| Laju `dorong` | 0,06–0,10 per detik | 0,01–0,03 per detik |
| Laju mundur | −0,04 per detik | −0,02 per detik |
| Laju `kitar` | 1–2 derajat per detik | 0,5–1 derajat per detik |
| Batas `guncang` dan `putar` | `guncang` dua kali dan `putar` sekali per video | `guncang` dua kali dan `putar` sekali per babak |
| Kamera awal | `UTUH`, `BADAN`, `WAJAH` | `UTUH_DATAR`, `BADAN_DATAR`, `WAJAH_DATAR` |
| Area judul dan bukti | y = 120–1200 px | x = 96–1824 px, y = 60–900 px |
| Ucapan sebagai teks | [Caption](#tulis-caption) di dalam gambar | Berkas `.srt` tanpa caption di dalam gambar |

## Susun cerita

Pilih susunan berdasarkan pertanyaan yang dijawab narasi.

| Jenis cerita | Urutan | Unsur yang dipertahankan |
|---|---|---|
| Sejarah | Keadaan awal, keputusan tokoh, tindakan, akibat | Tokoh, lokasi, dan penanda waktu |
| Hubungan antarkelompok | Pertanyaan, posisi tiap pihak, perbedaan kepentingan, hasil | Warna, simbol, dan letak tiap pihak |
| Perubahan aturan | Aturan awal, alasan perubahan, penerapan, dampak | Dokumen atau objek yang berubah fungsi |
| Mekanisme | Pertanyaan, bagian yang bergerak, kontak, hasil | Objek dan titik kontak |
| Perbandingan | Pembanding awal, contoh berikutnya, hasil | Satuan, skala, dan angka pembanding |

Gunakan pola lima bagian berikut untuk perbandingan yang diawali dugaan keliru. Jika narasi sudah direkam, ikuti urutan dan waktu dalam rekaman. Lewati bagian yang tidak ada. Jangan menambah ucapan atau menggeser narasi agar sesuai dengan pola ini.

| Bagian | Narasi | Gambar |
|---|---|---|
| 1. Dugaan | Buka dengan dugaan yang umum di kalangan penonton. | Tampilkan objek yang dimaksud atau gambarkan dugaan tokoh dalam awan pikiran. |
| 2. Bantahan | Munculkan bantahan sebelum batas waktu di [tabel format](#pilih-format). | Saat narator mengucapkan "Salah!" atau bantahan lain, ubah ekspresi tokoh dan munculkan judul 3D dengan efek hentakan. |
| 3. Pembanding | Sebutkan satu angka yang mudah diingat. | Tunjukkan nilainya dengan grafik, penggaris, atau benda yang dikenal penonton. |
| 4. Peningkatan | Perkenalkan contoh yang lebih besar. Gunakan "Tapi…" untuk mengantar kejutan. | Letakkan pembanding yang sama di samping setiap contoh baru. |
| 5. Jawaban | Ungkapkan jawaban utama. Untuk perbandingan ukuran, sebutkan nilai terbesar. | Tarik kamera hingga seluruh objek terlihat. Tampilkan reaksi tokoh. |

**Kata penentu** adalah kata atau frasa yang mengungkap jawaban. Mulai [gambar yang mengungkap jawaban](../../../bersama/produksi.md#gambar-dan-jawaban) pada kata tersebut.

Jika narasi membandingkan beberapa objek, pertahankan nilai dan satuan pembanding sepanjang video. Jika narator tidak menyampaikan ajakan di akhir, jangan menambahkannya.

### Buka dengan kejadian

Jika rekaman langsung menyebut kejadian, tampilkan akibatnya sejak frame pertama. Gunakan tokoh yang bergerak ke arah kamera atau objek yang sedang berubah. Potong ke sudut lain sebelum batas waktu di [tabel format](#pilih-format). Hindari pembuka berupa judul di atas latar diam.

### Atur tempo dan humor

- Rencanakan lama adegan sesuai dengan [tabel format](#pilih-format). Jika ucapan berlangsung lebih lama, pertahankan keutuhan ucapan dan variasikan gambar di tengah adegan.
- Tampilkan perubahan yang sesuai dengan ucapan. Ambil jedanya dari [tabel format](#pilih-format). Misalnya, hadirkan benda baru, ubah ekspresi tokoh, atau alihkan sasaran kamera.
- Untuk menjelaskan konsep abstrak, gunakan contoh visual. Balok air dapat menunjukkan kedalaman laut.
- Sampaikan humor lewat ekspresi dan gerakan tokoh. Pertahankan gaya bicara narator yang wajar.
- Saat membahas korban, hentikan humor. Gunakan ekspresi sedih atau biarkan tokoh diam.

## Buat daftar adegan

Catat waktu dalam detik sejak awal video. Contoh berikut menunjukkan satu adegan sepanjang 5 detik.

| Kolom | Contoh |
|---|---|
| Awal, akhir, dan kata pertama | 9,50–14,50. Adegan dimulai pada kata "Tapi". |
| Kata penentu dan waktu mulai | "10.000 meter" pada detik 12,80 |
| Tempat | Studio dengan dua model gunung |
| Gerakan tokoh | Tokoh menjelaskan, lalu mulai menunjuk ke samping pada detik 12,80. |
| Gerak kamera | Kamera mulai mundur pada detik 12,80 hingga kedua gunung terlihat utuh. |
| Peralihan ke adegan berikutnya | Geser |

Tempatkan potongan gambar sesuai dengan [tabel format](#pilih-format). Pertahankan waktu narasi dan caption.

Gunakan waktu video untuk caption dan waktu adegan untuk `Naskah`. Pada contoh di atas, gerakan menunjuk dimulai 3,30 detik setelah awal adegan, yaitu 12,80 dikurangi 9,50. Untuk gerak mulut, gunakan posisi pemutaran dalam berkas narasi.

## Pilih kostum dan tempat

Pertahankan bentuk tubuh, warna putih, dan kepala bulat tokoh. Pilih pakaian, penutup kepala, dan benda yang dipegang sesuai dengan topik.

Nama dalam tabel adalah kostum dan tempat siap pakai untuk [tokoh 3D](#pilih-jalur-render). Untuk ilustrasi berlapis, siapkan gambar dengan pakaian dan tempat yang sepadan.

| Topik | Kostum | Tempat |
|---|---|---|
| Sejarah dan tokoh | `pemandu`, `raja`, `kapten` | `museum`, `Laut` |
| Sains dan kesehatan | `ilmuwan`, `dokter` | `lab`, `kelas` |
| Alam dan hewan | `penjelajah`, `petani` | `alam`, `BawahLaut`, `salju` |
| Antariksa | `antariksa` | `bulan` |
| Teknologi dan kota | `pelajar`, `tukang` | `ruang_kerja`, `jalan` |
| Misteri | `detektif` | `museum`, `jalan` malam |
| Angka dan perbandingan | Kostum episode | `studio` |

- Gunakan satu kostum utama sepanjang video. Ganti hanya jika tokoh berperan sebagai orang lain.
- Bedakan warna atasan dari warna latar.
- Ubah warna, penutup kepala, atau aksesori pada kostum siap pakai agar tiap episode berbeda.
- Jika tokoh memerankan orang nyata, beri label namanya. Jangan memberinya kutipan yang tidak ada sumbernya.
- Setelah dua adegan `studio` berturut-turut, pindahkan tokoh ke lingkungan yang sesuai dengan topik.

## Arahkan perhatian penonton

- Untuk menunjukkan lokasi, mulai dengan gambar lebar. Sisakan ruang di depan arah gerak tokoh dan pertahankan satu patokan saat kamera mendekat.
- Untuk memperlihatkan tindakan, gunakan gambar sedang yang memuat wajah, tangan, dan objek. Arahkan mata ke sasaran sebelum tangan bergerak. Saat tangan melepas benda, pertahankan posisi benda di tempat kontak.
- Untuk menampilkan reaksi, dekatkan kamera atau ganti pose. Ubah arah alis, bukaan mata, atau bentuk mulut sesuai dengan makna ucapan. Tahan reaksi sampai terbaca.
- Saat dua tokoh berbicara, tetapkan posisi kiri dan kanan. Pertahankan kamera di satu sisi garis yang menghubungkan mereka. Jika sisi perlu berganti, tunjukkan kembali posisi keduanya dalam gambar lebar.
- Saat menampilkan peta atau grafik, pindahkan perhatian dari tokoh ke data. Posisikan tangan, penanda, dan label berdasarkan titik yang sama. Pertahankan konteks saat tokoh keluar dari layar.

## Gerakkan tokoh

- Mulai gerakan saat narator mengucapkan kata yang memicunya.
- Pertahankan setiap gerakan setidaknya 0,8 detik. Peralihan antargerakan berlangsung selama 0,34 detik.
- Pilih gerakan sesuai dengan makna ucapan. Nama dalam tabel berlaku untuk tokoh 3D. Untuk ilustrasi berlapis, buat pose yang sepadan dengan `Boneka` dan `Pose`.

| Ucapan | Gerakan |
|---|---|
| Bertanya atau menduga | `Berpikir` |
| Menjelaskan | `Menjelaskan`, `Mempersilakan` |
| Menyebut fakta penting | `Menunjuk` |
| Menunjuk benda di sebelahnya | `MenunjukSamping` |
| Membantah atau terkejut | `Kaget`, `TepukJidat` |
| Tidak tahu | `AngkatBahu` |
| Menyetujui atau menutup | `Jempol`, `Senang` |
| Bahaya | `Takut`, `Lari` |

- Saat tokoh berbicara, pilih bentuk mulut sesuai dengan `suara.mulut(waktu_rekaman)`. Saat tokoh hanya bereaksi, gunakan ekspresi tanpa gerak bicara.
- Saat tokoh berjalan atau berlari, sesuaikan perpindahan tubuh dengan kecepatan klip. Gunakan `tokoh.laju("m_walk_neutral_01")` untuk `Jalan` dan `tokoh.laju("m_run_neutral")` untuk `Lari`.
- Tempatkan tokoh sedikit ke samping di depan objek utama agar objek tetap terlihat.
- Putar tubuh tokoh 10–20 derajat ke arah objek yang dibahas.

### Pegang benda

Tangan harus tampak menahan benda, bukan menempel padanya. Untuk tokoh 3D, gunakan [`Pegang`](../../../../scripts/aset-bersama/hypoverum/README.md#genggaman) untuk benda yang punya letak sendiri dan `genggam` untuk benda yang mengikuti gerakan tangan. Untuk ilustrasi berlapis, gunakan `Jangkau`.

1. Tentukan titik tengah gagang. Gunakan titik yang sama untuk benda dan tangan.
2. Pilih arah jari dan telapak sesuai dengan cara orang memegang benda itu.
3. Atur tekukan jari sampai menyentuh permukaan. Gagang tipis memerlukan kepalan, sedangkan benda pipih ditahan jempol dari depan dan jari dari belakang.
4. Arahkan benda agar mata dan mulut tokoh tetap terlihat.
5. Saat benda masuk ke saku atau tas, putar telapak ke arah bukaannya. Sembunyikan bagian yang sudah masuk sebelum tangan terangkat.
6. Periksa potongan gambar tangan dengan `frame WAKTU --crop x,y,w,h` dari sudut kamera adegan.

| Benda | Arah jari sebelum menekuk | Arah telapak |
|---|---|---|
| Koper dan tas jinjing | Ke bawah | Ke belakang tubuh |
| Pengeras suara dan kaca pembesar | Ke depan | Ke sisi gagang |
| Ponsel dan paspor yang diperlihatkan | Ke atas | Ke kamera |
| Papan catatan | Melintang di bawah papan | Ke atas |
| Pena | Serong ke bawah | Ke papan |

## Gerakkan kamera

Tahan kamera saat penonton membandingkan angka, mengikuti kontak, atau membaca reaksi yang sudah jelas. Jika perubahan sudut memperlihatkan informasi baru, pilih satu gerak utama. Gunakan detik untuk parameter waktu di pustaka. Pada 30 fps, gerakan sepanjang 12 frame berlangsung selama 0,4 detik.

| Tujuan | Gerak utama | Nilai awal |
|---|---|---|
| Mengikuti penjelasan | Dekati objek dengan `dorong`. | Laju `dorong` di [tabel format](#pilih-format) |
| Memunculkan grafik | Mundur perlahan dengan `dorong` sampai semua nilai muncul, lalu tahan kamera. | Laju mundur di [tabel format](#pilih-format) |
| Memperlihatkan ukuran objek | Gunakan `buka` untuk beralih dari detail ke tampilan utuh. | 30–40 frame |
| Menyoroti satu titik | Dekati sasaran dengan `sergap`. | 12 frame |
| Menekankan kata "Salah!" | Gunakan `sergap`, lalu tambahkan `guncang` saat judul menghantam layar. | 5 frame untuk `sergap`, kekuatan 1 untuk `guncang` |
| Memperlihatkan bentuk 3D | Kelilingi objek dengan `kitar`. | Laju `kitar` di [tabel format](#pilih-format) |
| Menyusuri objek panjang | Tentukan posisi kamera di sepanjang objek dengan `ikuti`. | Bergerak selama 40–50 frame, lalu tahan posisi akhir selama 15 frame. |

- Gunakan `pegang` hanya jika ayunan membantu menunjukkan keadaan tempat, misalnya geladak kapal. Matikan ayunan saat membaca peta atau grafik.
- Mulai `buka` saat narator menyebut ukuran objek. Hitung waktu gerak sejak awal kata penentu.
- Batasi penggunaan `guncang` sesuai dengan [tabel format](#pilih-format).
- Saat menampilkan label atau penggaris, tetapkan nilai `kabur` pada `Kamera` ke 0 agar tulisan tetap tajam.

### Peralihan

- Gunakan potongan langsung sebagai pilihan awal, juga saat berpindah tempat. Ubah jarak atau sudut kamera dengan jelas di kedua sisi potongan.
- Gunakan `geser` hanya jika arah geraknya menghubungkan dua tempat atau topik.
- Jika cerita memiliki titik balik, gunakan `putar` pada bagian itu. Ikuti batasnya di [tabel format](#pilih-format).
- Jika tindakan berlanjut, cocokkan posisi tangan dan benda di kedua sisi potongan.
- Untuk memindahkan perhatian ke reaksi tokoh di depan, kurangi ketajaman latar setelah tindakan pemicu. Pertahankan ketajaman caption.
- Jika bentuk yang sama muncul dalam dua adegan, sejajarkan pusat dan ukurannya saat memotong gambar.
- Untuk `geser` dan `putar`, gunakan `u = waktu_video - waktu_potongan` dalam detik. Nilai `u` negatif sebelum potongan dan nol tepat saat gambar berganti.
- Pusatkan bagian yang paling kabur di sekitar potongan. Bagian ini tampak selama sekitar 5 frame. Biarkan pustaka menjalankan seluruh efek dari 0,18 detik sebelum potongan hingga 0,20 detik sesudahnya.

## Pilih jalur render

Pilih jalur tokoh untuk setiap adegan sebelum memilih kostum dan gerakan.

| Jalur | Pakai jika |
|---|---|
| [Tokoh 3D](../../../../scripts/aset-bersama/hypoverum/README.md#pasang-di-proyek) (`Tokoh`) | Tokoh berjalan, berlari, berputar, menekuk siku, atau terlihat dari beberapa sudut. |
| [Ilustrasi berlapis](../../../../scripts/aset-bersama/hypoverum/README.md#ilustrasi-berlapis) (`Lapisan`, `Boneka`) | Hanya tubuh bagian atas yang bergerak, sudut kamera hampir tetap, dan gambar PNG-nya tersedia. |

Tabel berikut memuat teknik tiap unsur. Untuk ilustrasi, pertahankan tekstur dan kontur gambar saat mengubah skala.

| Kebutuhan | Teknik |
|---|---|
| Latar dan tokoh ilustrasi | Muat PNG transparan sebagai `Lapisan`. Pisahkan bagian yang bergerak dengan `Lapisan::potong`. |
| Ekspresi | Untuk tokoh 3D, gunakan `tokoh.wajah`. Untuk ilustrasi, pasang tekstur wajah PNG atau gunakan `Naskah::wajah` dan `papan::svg` pada kepala. Jika tokoh berbicara, hubungkan bukaan mulut ke `Suara::mulut`. |
| Tangan dan benda pada ilustrasi | Atur titik bahu serta genggaman melalui `Boneka`, `Pose`, dan `Sendi`. Gunakan satu `Jangkau` untuk tangan dan benda sampai saat pelepasan. |
| Bangunan, kapal, dan kendaraan | Gunakan geometri 3D atau glTF jika kamera memperlihatkan sisi baru. Sesuaikan warna dan arah bayangan dengan ilustrasi. |
| Perpindahan fokus | Untuk latar lukisan opak, gunakan `Fokus` agar wajah tetap tajam. Gunakan kedalaman fokus kamera untuk objek 3D opak. |
| Air, api, asap | Gunakan `Suasana` untuk kilau air, nyala, dan asap. Untuk permukaan air yang memengaruhi posisi kapal, gunakan `Laut::tinggi` dan `Laut::pasang`. |
| Caption, grafik, panah, dan komposisi | Gunakan SVG untuk teks dan petunjuk yang perlu tetap tajam. Susun hasil render 3D di bawah lapisan informasi. |

Untuk permintaan khusus tanpa SVG pada seluruh proses, periksa [batas jalur piksel](../../../../research/hypoverum/README.md#pilihan-teknis-untuk-fframes) sebelum produksi.

## Atur gambar

- Tempatkan benda di latar depan, tokoh dan bukti di tengah, serta lingkungan di latar belakang.
- Gunakan kontur gelap, warna dasar yang jelas, dan bayangan berwarna pada tokoh. Kurangi kontras dan detail di belakang wajah. Sisakan tekstur pada kain, dinding, atau tanah agar bahan mudah dibedakan.
- Saat kamera bergeser, biarkan benda dekat melintas lebih jauh daripada latar. Periksa bagian latar yang semula tertutup tokoh.
- Pada latar terang, pertahankan garis tepi kepala dan bayangan di bawah dagu. Pada latar gelap, pisahkan siluet pakaian dari dinding. Periksa bayangan kontak pada kaki dan benda.
- Untuk ilustrasi dengan bayangan yang sudah dilukis, gunakan bahan `unlit` dan `ToneMapping::Linear`. Untuk lingkungan 3D dengan pencahayaan studio, gunakan `perender`. Jika bayangan pada kepala tokoh hilang, kurangi intensitas cahaya matahari.
- Gunakan skala yang sama untuk objek yang dibandingkan. Jika lebar atau jarak hanya berupa ilustrasi, beri keterangan pada dimensi tersebut.
- Beri label jika penonton tidak dapat mengenali nama atau nilai dari gambar saja.
- Tempatkan judul dan bukti di dalam area pada [tabel format](#pilih-format). Sisakan jarak minimal 60 px antara teks 3D dan tepi layar.
- Jika memakai efek shader, gunakan Skia. Terapkan efek warna sebelum menggambar caption di lapisan teratas.

## Tulis judul dan angka

Tulis judul, nama tempat, dan angka sebagai huruf 3D di dalam adegan dengan [`Judul`](../../../../scripts/aset-bersama/hypoverum/README.md#judul-3d). Jangan memakai kartu judul berlatar polos, garis hias, atau subjudul berhuruf renggang.

| Unsur | Nilai awal |
|---|---|
| Fon | Montserrat Black untuk angka dan pernyataan. Source Serif 4 Bold untuk tempat, tanggal, dan lembaga. |
| Isi | Paling banyak dua baris pendek, misalnya "208 dari 419" |
| Kemunculan | Satu huruf tiap frame, mulai saat kata terkait diucapkan |
| Kemiringan | 8–16 derajat ke dalam ruang (`yaw`) dan 2–5 derajat pada bidang gambar (`roll`) |
| Warna | Putih. Kuning untuk angka penentu, merah untuk bahaya atau batas. |
| Ukuran | Angka penentu 1,2–1,8 kali teks di sebelahnya |

- Pada adegan terang, gunakan `Letak::siang` agar tepi huruf tetap jelas.
- Periksa judul pada awal dan akhir gerak kamera. Kepala tokoh dan benda tidak boleh menutupinya.
- Saat membahas korban, gunakan fon serif putih tanpa warna penekanan.

## Tulis caption

Tulis caption di dalam gambar pada video 9:16. Pada video 16:9, tulis caption di dalam gambar hanya jika pengguna memintanya. Gunakan `Kata::untuk` dengan `Kanvas::DATAR`.

Pada kedua format, tulis judul, angka penentu, kata kunci, nama, dan tahun di dalam gambar. Tampilkan tulisan itu saat narator menyebutnya.

- Tampilkan paling banyak dua kata sekaligus. Kedua kata muncul bersama saat kata pertama diucapkan dan membesar dalam tiga frame.
- Gunakan Montserrat Black 54 px, putih dengan garis tepi hitam, tanpa kotak. Tulis dengan huruf besar dan kecil seperti kalimat biasa.
- Tempatkan caption dalam satu baris. Pada 9:16, gunakan area x = 110–970 px dan y = 1290–1440 px. Pada 16:9, gunakan area x = 360–1560 px dan y = 920–1010 px.
- Bagi kata menurut makna. Biarkan satu kata tampil sendiri jika pasangannya termasuk frasa berikutnya.
- Untuk menonjolkan satu kata penentu, tambahkan `{"merah": true}` pada `metadata` kata itu. Untuk seruan yang berdiri sendiri, buat kelompok tersendiri dan gunakan `{"besar": true}`.
- Jika judul sudah menampilkan kata yang sama saat diucapkan, hilangkan kata itu dari caption. Pertahankan waktu kata lainnya.

## Susun suara

Ikuti juga [aturan suara bersama](../../../bersama/produksi.md#suara).

1. Normalkan kenyaringan narasi ke −15 LUFS. Tandai treknya dengan `voice`.
2. Pilih musik dokumenter yang menegangkan dan memiliki denyut tetap untuk cerita kecelakaan, konflik, atau penyelidikan. Untuk topik lain, sesuaikan dengan suasana. Normalkan musik ke −24 LUFS dan aktifkan `duck_under_voice`.
3. Ukur tingkat bunyi lagu sebelum memotongnya. Mulai dari bagian yang sudah berdenyut dengan `offset`, bukan dari intro yang pelan. Tepatkan ketukan kuat pada kejadian pembuka.
4. Kecilkan musik saat narator membahas korban, lalu naikkan kembali pada adegan berikutnya.
5. Jika ada jeda sebelum jawaban utama, kecilkan atau hentikan musik selama jeda itu.
6. Untuk latar seperti laut atau jalan, tambahkan suara lingkungan dengan volume rendah.
7. Selaraskan efek suara dengan peralihan, kemunculan angka, dan kontak antarobjek. Hindari pemberian efek pada setiap kata.
8. Sesuaikan bunyi langkah dengan permukaan.
9. Gunakan efek suara kartun hanya pada bagian lucu. Saat narator menyebut korban, hindari aksen komedi dan ketukan pada angka.
10. Jika proyek atau platform tidak menetapkan target, usahakan kenyaringan akhir sekitar −15 LUFS.

## Buat sampul

Jika sampul diperlukan, pilih satu pose yang memperlihatkan hubungan tokoh dengan objek utama. Sisakan ruang untuk judul pendek. Periksa siluet pada ukuran kecil dan hindari gambar yang membocorkan jawaban.

## Buat dokumen deskripsi

Tulis `output/deskripsi-youtube.md` untuk setiap video. Isinya siap disalin ke YouTube.

1. Judul dan ringkasan pendek.
2. Keterangan rekonstruksi jika gambar bukan rekaman kejadian.
3. Tautan sumber fakta.
4. Kredit musik, model, tekstur, dan bunyi sesuai dengan lisensinya.
5. Tagar.

Untuk video 16:9, tambahkan [daftar bab](panjang.md#siapkan-akhir-video-dan-berkas-pendamping) setelah ringkasan.

Kredit berada di dokumen ini. Jangan menambahkan layar kredit di akhir video.

## Periksa hasil

Jalankan [pemeriksaan akhir bersama](../../../bersama/produksi.md#pemeriksaan-akhir). Periksa juga butir berikut sesuai dengan isi rekaman. Untuk video 16:9, lanjutkan dengan [pemeriksaan video panjang](panjang.md#periksa-video-panjang).

- [ ] Jika pembuka memuat bantahan, reaksi tokoh mengikuti waktu bantahan dalam rekaman.
- [ ] Gerak kamera memperjelas informasi. Saat kamera diam, perubahan ekspresi, objek, atau data tetap terbaca.
- [ ] Gerak mulut sesuai dengan ucapan dan berhenti saat jeda atau saat tokoh hanya bereaksi.
- [ ] Tangan, benda, dan pakaian tidak saling menembus saat tokoh bergerak maupun diam.
- [ ] Jari mengelilingi gagang atau menahan tepi benda. Benda di tangan tidak menutupi mata dan mulut.
- [ ] Saat kaki menapak, telapak kaki tidak meluncur atau menembus permukaan.
- [ ] Label, angka, dan penggaris terlihat utuh sepanjang gerak kamera.
- [ ] Objek yang dibandingkan memakai skala yang sama. Dimensi ilustratif diberi keterangan.
- [ ] Jika ada caption di dalam gambar, caption tidak menutupi wajah tokoh atau mengulang judul 3D. Setiap kelompok memuat paling banyak dua kata.
- [ ] Judul 3D terbaca pada adegan terang dan gelap serta tidak tertutup tokoh.
- [ ] Dokumen deskripsi memuat sumber dan semua kredit yang diwajibkan.
- [ ] Kostum dan tempat sesuai dengan topik. Warna pakaian tokoh mudah dibedakan dari latar.
- [ ] Tatapan mengarah ke sasaran. Posisi tangan dan benda berlanjut saat sudut kamera berganti.
- [ ] Kontur kepala, lipatan pakaian, dan bayangan kontak terbaca tanpa tepi putih pada lapisan transparan.
- [ ] Periksa titik penting dengan `Bingkai::terlihat`. Tinjau juga frame hasil render untuk mendeteksi benda yang tertutup atau berimpit dengan teks.
