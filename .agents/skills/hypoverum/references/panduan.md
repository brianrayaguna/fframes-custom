# Panduan produksi Hypoverum

Baca [aturan produksi bersama](../../../bersama/produksi.md). Gunakan [pustaka Hypoverum](../../../../scripts/aset-bersama/hypoverum/README.md) untuk menggambar dan menyusun adegan. Lihat [dasar pengukuran](../../../../research/hypoverum/README.md) jika perlu menilai ulang suatu ukuran.

## Pilih format

Pilih format sebelum menyusun adegan. Gunakan waktu di tabel sebagai nilai awal untuk merancang gambar. Ikuti waktu rekaman jika berbeda. Jika pengguna tidak menyebut format, gunakan 9:16 untuk rekaman sampai 3 menit dan 16:9 untuk rekaman yang lebih panjang. Untuk 16:9, baca juga [panduan video panjang](panjang.md).

| Unsur | Pendek 9:16 | Panjang 16:9 |
|---|---|---|
| Kanvas di pustaka | `Kanvas::TEGAK` | `Kanvas::DATAR` |
| Lama adegan | 3 sampai 6 detik | 5 sampai 12 detik. Pembuka 3 sampai 5 detik, peta dan papan paling lama 30 detik. |
| Perubahan di dalam adegan | Setiap 2 sampai 3 detik | Setiap 1 sampai 3 detik pada peta dan papan, 2 sampai 4 detik pada tokoh |
| Sudut kedua | Sekitar detik ke-2 jika sudut awal menyembunyikan tindakan | Paling lambat detik ke-4 |
| Bantahan atas dugaan keliru | Paling lambat detik ke-5 | Paling lambat 10 detik setelah dugaan disebut |
| Letak potongan | Awal kata pertama, geser paling banyak 0,1 detik | 0,1 sampai 0,4 detik sebelum kalimat |
| Laju kamera maju | Tokoh membesar 6 sampai 10% per detik | Tokoh membesar 1 sampai 3% per detik |
| Laju kamera mundur saat menjelaskan | Tokoh mengecil 4% per detik | Tokoh mengecil 2% per detik |
| Laju kamera mundur saat mengungkap | Tokoh mengecil 18 sampai 30% per detik | Tokoh mengecil 10 sampai 20% per detik |
| Peralihan | Potong langsung saat bukti berpindah. Sambung gerak jika lintasannya penting. | Potongan langsung untuk sebagian besar peralihan |
| Batas `getar` dan `putar` | `getar` dua kali dan `putar` sekali per video | `getar` dua kali dan `putar` sekali per babak |
| Area judul dan bukti | y = 120 sampai 1200 px | x = 96 sampai 1824 px, y = 60 sampai 900 px |
| Ucapan sebagai teks | [Caption](#tulis-caption) di dalam gambar | [SRT terpisah](panjang.md#siapkan-akhir-video-dan-berkas-pendamping). Tambahkan caption di dalam gambar hanya jika diminta. |

## Susun cerita

Pilih susunan berdasarkan pertanyaan yang dijawab narasi.

| Jenis cerita | Urutan | Unsur yang dipertahankan |
|---|---|---|
| Sejarah | Keadaan awal, keputusan tokoh, tindakan, akibat | Tokoh, lokasi, dan penanda waktu |
| Hubungan antarkelompok | Pertanyaan, posisi tiap pihak, perbedaan kepentingan, hasil | Warna, simbol, dan letak tiap pihak |
| Perubahan aturan | Aturan awal, alasan perubahan, penerapan, dampak | Dokumen atau objek yang berubah fungsi |
| Mekanisme | Pertanyaan, bagian yang bergerak, kontak, hasil | Objek dan titik kontak |
| Perbandingan | Pembanding awal, contoh berikutnya, hasil | Satuan, skala, dan angka pembanding |

Jika perbandingan dimulai dengan dugaan keliru, cari bagian berikut dalam rekaman. Lewati bagian yang tidak diucapkan.

| Bagian | Narasi | Gambar |
|---|---|---|
| 1. Dugaan | Buka dengan dugaan yang umum di kalangan penonton. | Tampilkan objek yang dimaksud atau gambarkan dugaan tokoh dalam awan pikiran. |
| 2. Bantahan | Tandai saat narator membantah dugaan. | Pertahankan pembanding. Perlihatkan bagian yang bertentangan dengan dugaan. Tahan reaksi sampai perbedaannya terbaca. |
| 3. Pembanding | Sebutkan satu angka yang mudah diingat. | Tunjukkan nilainya dengan grafik, penggaris, atau benda yang dikenal penonton. |
| 4. Peningkatan | Perkenalkan contoh yang lebih besar. Jika narator mengucapkan "tapi", siapkan perubahan gambar pada jeda sesudahnya. | Letakkan pembanding yang sama di samping setiap contoh baru. |
| 5. Jawaban | Ungkapkan jawaban utama. Untuk perbandingan ukuran, sebutkan nilai terbesar. | [Tarik kamera](#gerakkan-kamera) hingga seluruh objek terlihat. Tampilkan reaksi tokoh. |

Tandai [kata penentu](../../../bersama/produksi.md#gambar-dan-jawaban), yaitu kata atau frasa yang mengungkap jawaban.

Jika narasi membandingkan beberapa objek, pertahankan nilai dan satuan pembanding sepanjang video. Jika narator tidak menyampaikan ajakan di akhir, jangan menambahkannya.

### Buka dengan kejadian

Jika rekaman langsung menyebut kejadian, tampilkan kejadian itu sejak frame pertama. Gunakan tokoh yang bergerak ke arah kamera atau objek yang sedang berubah. Jika gerakan dapat diikuti dari awal hingga akibatnya, pertahankan sudut itu. Jika tangan menutupi kontak, sisipkan sudut kedua saat tangan mulai bergerak. Hindari pembuka berupa judul di atas latar diam.

### Atur tempo dan humor

- Rencanakan lama adegan sesuai dengan [tabel format](#pilih-format). Jika ucapan berlangsung lebih lama, pertahankan keutuhan ucapan dan variasikan gambar di tengah adegan.
- Tampilkan perubahan yang sesuai dengan ucapan. Ambil jedanya dari [tabel format](#pilih-format). Misalnya, hadirkan benda baru, ubah ekspresi tokoh, atau alihkan sasaran kamera.
- Untuk menjelaskan konsep abstrak, gunakan contoh visual. Balok air dapat menunjukkan kedalaman laut.
- Sampaikan humor lewat ekspresi dan gerakan tokoh. Pertahankan gaya bicara narator yang wajar.
- Untuk lelucon kedua, taruh satu benda yang janggal atau tulisan kecil di latar, misalnya papan nama di meja yang terbakar. Pastikan penonton tidak mengira benda itu fakta sejarah.
- Ikuti [aturan topik sensitif](../../../bersama/produksi.md#topik-sensitif-dan-korban) saat membahas korban.

## Buat daftar adegan

Pecah kalimat saat pengetahuan penonton berubah. Tandai apa yang mereka duga, apa yang akan membuktikan atau membantahnya, dan siapa yang melihatnya lebih dulu. Gunakan waktu global untuk kata, gambar, caption dan bunyi. Catat frame pertama saat bukti dapat dikenali. Untuk 60 fps, bulatkan waktu kata dikali 60 ke atas jika jawaban harus menunggu ucapan.

| Fungsi ucapan | Keputusan gambar | Yang dipertahankan |
|---|---|---|
| Pelaku melakukan sesuatu | Perlihatkan tangan dan sasaran. Sisipkan detail jika jari menutup kontak. | Arah gerak dan satu bunyi aksi yang berlanjut melewati potongan |
| "Ternyata" atau "justru" | Tunjukkan hasil yang berbeda dari dugaan pada benda yang sama. | Letak benda sebelum dan sesudah perubahan |
| "Makin" atau "semakin" | Ubah besaran yang disebut. Perlihatkan hasil pada sedikitnya dua keadaan yang bisa dibandingkan. | Patokan tetap seperti bingkai spion, tiang atau garis air |
| Sebab berada di balik permukaan | Mulai dari bentuk luar. Buka penampang sambil mempertahankan tepi atau warna benda. Kembali ke luar saat akibatnya muncul. | Orientasi, skala dan arah aliran |
| Niat berbeda dari perbuatan | Tahan pose yang tampak sopan. Ubah tatapan saat maksudnya terdengar. | Tangan dan lawan bicara sebagai pembanding |
| Kata penghubung tanpa informasi baru | Lanjutkan gerak atau tahan reaksi. | Tempat dan suara sekitar |

Contoh pada kalimat "Tapi di dalamnya ada kupu-kupu." Gunakan satu baris per perubahan. Ganti waktu contoh dengan waktu rekaman.

| Waktu dan ucapan | Bukti dan akting | Kamera, cahaya dan bunyi |
|---|---|---|
| 9,50 sampai 12,00, "Tapi di dalamnya" | Tahan kurir di kanan dan kepala kantor di kiri. Arahkan mata kurir ke amplop. Selipkan jari di depan kertas. | Potong saat tangan bergerak. Pertahankan bayangan jari ke kiri dan suara ruang loket. |
| 12,00 sampai 12,80, "ada" | Buka lipatan tanpa memperlihatkan isinya. Pisahkan "ada" dari kelompok caption berikutnya. | [Perbesar lipatan](../../../../scripts/aset-bersama/hypoverum/README.md#bidik-satu-patokan) dari 160 menjadi 240 px di (480, 780). Kecilkan musik. Pasang gesek kertas pada gerak jari. |
| 12,80, F768, "kupu-kupu" | Tampilkan sayap dan caption pada kata penentu. Pertahankan lipatan sebagai ukuran. | Hentikan kamera. Biarkan warna sayap menonjol terhadap kertas tanpa menambah judul. |
| Setelah sayap terbaca | Alihkan pandangan ke kepala kantor. Ganti `Tegas` menjadi `Reda` saat ia melihat sayap. | Tahan badan ketika alis turun. Masukkan kembali petikan setelah reaksi, jika suasananya mendukung. |

Jika penonton mengikuti tokoh, arahkan tatapannya sebelum memotong ke sasaran. Jika penonton sudah tahu lebih dulu, biarkan tokoh melanjutkan tindakan sampai ia menyadari akibatnya. Periksa pantulan, bayangan, tulisan dan bunyi yang dapat membocorkan jawaban.

## Pilih gaya gambar

Pertahankan wajah putih bertinta dan bidang bayangan tegas pada tubuh serta pakaian tokoh. Render semua unsur lain dengan [bahan dan cahaya nyata](../../../../scripts/aset-bersama/hypoverum/README.md#latar-dan-benda-nyata), termasuk latar, perabot, benda di tangan, api, asap, dan air. Hewan di lingkungan tampak nyata. Hewan yang menjadi tokoh cerita digambar bertinta. Caption, judul, panah, dan label tetap mengikuti gaya profil. Hindari pori kulit dan kilap plastik pada wajah. Jika cerita memerlukan arsip, masukkan foto ke dalam koran atau bingkai.

Ukur tebal garis terhadap lebar kepala yang terlihat. Gunakan angka berikut untuk memulai gambar. Sesuaikan dengan ukuran tokoh di layar.

| Unsur | Nilai awal |
|---|---|
| Siluet | Cokelat kehitaman, tebal 3 sampai 4% lebar kepala. Pada bidikan dekat, tepi pipi bisa mencapai 4,5 sampai 5,3%. |
| Bibir dan lipatan mata | Tebal sekitar 1,65% dan 1,23%. Runcingkan ujung goresan. |
| Kerut dahi | Tebal 0,62 sampai 0,82%. Jaga sela putih di antara dua kerut. |
| Cahaya | Pilih sumber yang terlihat atau tersirat, misalnya jendela di kanan atas. Samakan arah bayangan pada tokoh, benda dan tanah. |
| Bayangan | Pisahkan sisi terang dan gelap dengan satu tepi tegas. Tambahkan garis terang di sisi yang menghadap sumber cahaya. Untuk jendela sore, lampu sorot, atau api, pilih [`senja`, `sorot`, atau `api`](../../../../scripts/aset-bersama/hypoverum/README.md#daftar-gambar). |
| Nada | Pada bidikan reaksi, pisahkan mata dari pipi dan rambut. Pada bidikan mekanisme, beri kontras tertinggi pada kontak. |
| Warna | Pertahankan warna penanda benda atau tokoh saat sudut berubah. Kurangi kejenuhan benda yang bersaing dengannya. |
| Jarak | Pisahkan benda dekat dan jauh dengan fokus lensa serta cahaya. Turunkan kontras di belakang wajah. |

### Arahkan cahaya dan warna

Tentukan sumber cahaya utama, permukaan penerima dan benda yang menghalangi cahaya. Pertahankan sisi terang saat berpindah sudut menurut posisi sumber di dunia. Jika lengan melewati lampu, pindahkan bayangannya juga.

| Perubahan cerita | Perlakuan cahaya dan warna | Uji pada gambar kecil |
|---|---|---|
| Menemukan petunjuk | Arahkan sorot sempit ke benda. Ulangi warnanya pada pantulan terdekat. | Setelah warna dihilangkan, petunjuk masih terpisah dari meja. |
| Ancaman mendekat | Pertahankan latar dingin. Perbesar pantulan lampu hangat pada bidang yang dilalui. | Arah datang cahaya terbaca sebelum wajah bereaksi. |
| Kehilangan pandangan | Kurangi kontras lapisan jauh lebih dahulu. Sisakan tepi bahu atau mata saat cahaya setempat padam. | Bandingkan titik paling gelap dengan keadaan awal memakai patokan yang sama. |
| Niat berubah di tempat yang sama | Gunakan naungan dahi, kelopak atau sudut alis. Pertahankan warna ruangan. | Perubahan raut terbaca tanpa perubahan warna seluruh gambar. |
| Ketegangan reda | Buka kembali bidang di sekitar tokoh. Pulihkan cahaya sekitar setelah akibatnya terbaca. | Benda yang berubah tetap dapat dikenali. |

Pada lembaran murni, uji [`nada`](../../../../scripts/aset-bersama/hypoverum/README.md#judul-dan-caption) sebelum teks. Pada `Lukis::gambar`, atur `Rupa` langsung. Hindari kurva kontras kedua pada latar yang sudah diolah. Periksa bidang putih wajah, detail gelap pakaian dan titik paling terang sebelum menambah pijar.

## Siapkan tokoh dan latar

Gunakan [bentuk kepala](../../../../scripts/aset-bersama/hypoverum/alat/kepala.py) yang sama untuk semua pose. Pertahankan lengkung dahi di bawah rambut. Bedakan sedikit volume pipi kiri dan kanan. Pendekkan dagu. Geser ujungnya sedikit dari tengah. Periksa siluet sebelum memasang rambut atau topi. Hindari peregangan seluruh kepala menjadi elips.

Turunkan bahu hingga leher tertutup. Pilih pakaian dan benda sesuai dengan peran tokoh.

| Bagian tubuh | Ukuran |
|---|---|
| Tinggi badan | 3,6 kali tinggi kepala, termasuk rambut atau topi |
| Pinggul | Bagian terlebar, 1,4 kali lebar kepala |
| Kaki saat berdiri | Dari awal celah antarkaki ke lantai sekitar 20% tinggi badan, termasuk sepatu |
| Tangan | 0,35 sampai 0,45 kali lebar kepala |

- Pilih [kostum, pose, ekspresi dan latar](../../../../scripts/aset-bersama/hypoverum/README.md#isi-yang-tersedia) sesuai adegan. Daftarkan hanya yang dipakai di `gambar/daftar.py`.
- Tentukan batas gambar tubuh per bidikan. Untuk bidikan dekat, atau jika meja tertutup menyembunyikan bagian bawah, setengah badan cukup. Gambar sampai sepatu jika kaki terlihat, misalnya di kolong meja yang terbuka.
- Simpan tokoh, kostum dan properti khusus cerita di [folder episode](../../../../scripts/aset-bersama/hypoverum/README.md#tambah-gambar-untuk-episode).
- Gunakan satu kostum utama sepanjang video. Ganti hanya jika tokoh berperan sebagai orang lain.
- Bedakan warna atasan dari warna latar.
- Jika tokoh memerankan orang nyata, beri label namanya. Jangan memberinya kutipan yang tidak ada sumbernya.
- Gambar setiap pose dari sudut kamera adegannya. Jika selisih sudut paling banyak 8 derajat dan sisi yang tampak tetap sama, gunakan kembali gambar tubuh.
- Jika kamera perlu memperlihatkan sisi lain suatu benda, buat gambar baru untuk sudut itu dan pindah dengan potongan.
- Jika lengan menyilang di depan dada, aktifkan `silang=True` dan tempatkan simpul kedua di bahu. Jaga garis bahu tetap menyambung dari leher dan sisakan garis pemisah di bawah lengan.

### Tentukan kaki penopang

- Sebelum menggambar dada dan tangan, tentukan kaki penopang. [Atur letak kedua sol](../../../../scripts/aset-bersama/hypoverum/README.md#atur-tumpuan), lalu geser panggul ke sisi penopang. Jika kaki merapat, pertahankan lebar panggul.
- Untuk jas pendek, sisakan satu bidang celana dari kelim sampai percabangan paha. Mulai dari sekitar 9% tinggi tokoh saat berdiri santai. Untuk jas lab dan jubah, biarkan kelim menutup pangkal paha.
- Saat tokoh menunjuk, condongkan dada ke arah yang mendukung geraknya. Saat ia bersorak, turunkan panggul dan buka lutut sambil menahan sol. Saat ia duduk, sesuaikan tinggi panggul dengan kursi dan arahkan lutut ke depan.
- Jika satu langkah terlihat utuh, mulai dari `tumpu`, `langkah` dan `menapak`. Pertahankan tumit dan ujung sepatu penopang di lantai. Saat kaki kanan maju, ayunkan lengan kiri ke depan. Periksa siluet paha dan betis pada ketiga gambar dari kamera adegan.

### Gambar rambut dan lipatan baju

- Gambar rambut sebagai satu bentuk yang mengikuti kepala. Garis dahinya melengkung, cambangnya lancip, dan goresan di dalamnya panjang serta searah sisiran.
- Beri rambut 1 sampai 3 garis kilat tipis yang sejajar dengan goresannya.
- Uji poni dengan alis paling tinggi dan cambang dengan senyum terlebar. Saat bahu naik, periksa ujung rambut panjang. Jika alis masih tertutup, ubah lengkung poni atau arah kepala.
- Jika kaki lurus, ikuti garis setrika ke kelim. Jika lutut menekuk, pendekkan goresan di sisi dalam tekukan. Hentikan garis kaki belakang di tepi kaki depan.
- Pakai sedikit lipatan yang panjang. Mulai garisnya dari ketiak, siku, pinggang, atau tepi baju, lalu runcingkan ke arah kain yang rata.
- Letakkan bayangan berbentuk baji di bawah garis lipatan. Letakkan garis terang hanya di tepi tubuh yang terkena cahaya.
- Tali dan kancing berada di bawah lengan yang menyilang di dada.

### Susun latar

1. Tentukan ukuran lokasi dari tinggi manusia, pintu atau benda yang dikenal. Tarik garis lantai, sisi meja dan plafon menuju titik hilang yang sesuai.
2. Jika ruang menjelaskan sebab, buat jalur yang dapat diikuti mata. Gunakan marka jalan untuk menunjukkan jalur kendaraan, pipa untuk aliran, atau kabel untuk arah turun. Sisakan bagian yang sama saat berpindah ke detail.
3. Bedakan bahan lewat respons terhadap cahaya. Gunakan serat dan sambungan searah papan, pantulan sempit pada logam, tepi ganda pada kaca dan bayangan rapat di celah batu. Batasi bekas pakai pada tempat yang terinjak, tergesek atau disentuh.
4. Tempatkan benda depan sebagai pembatas pandangan. Pisahkan lapisan yang harus menutup tangan atau kaki. Lunakkan detail jauh dengan kabut berwarna lingkungan. Pertahankan ketajaman tepi bukti.
5. Susun latar dengan [modul `latar`](../../../../scripts/aset-bersama/hypoverum/README.md#latar-dan-benda-nyata) dan pakai kamera yang sama untuk tokoh. Siapkan hanya [benda yang diperlukan narasi](../../../../scripts/aset-bersama/hypoverum/README.md#siapkan-benda-sesuai-narasi).
6. Jika lokasi tidak berubah, pertahankan arah bayangan, keausan, tulisan dan keadaan benda setelah tindakan. Periksa ejaan papan. Hilangkan detail yang menyerupai petunjuk palsu.

## Gambar wajah

Untuk melihat pilihan raut, buka [lembar dua tokoh](../../../../scripts/aset-bersama/hypoverum/README.md#coba-dua-tokoh). Jika emosi berubah di tengah bidikan, gunakan `AKTING`. Jika satu ekspresi cukup sampai potongan berikutnya, gunakan `WAJAH`.

Untuk raut tetap bawaan, mulai dengan [empat isian `WAJAH`](../../../../scripts/aset-bersama/hypoverum/README.md#akting-wajah) agar letak tinta mengikuti bidang wajah di bawah rambut. Jika tatapan harus tepat mengenai sasaran, sesuaikan pusat dan skala secara manual. Untuk `AKTING`, periksa kedua ujung gerak pada satu pusat wajah agar kepala tidak meloncat.

Kumpulkan mata, kumis dan mulut dalam satu pita. Saat tokoh menghadap kamera, sisakan bidang putih di dahi dan dagu. Saat ia mendongak, menunduk, atau menoleh, geser seluruh pita ke arah hadapnya. Ukur jarak dan lebar berikut dalam kelipatan lebar kepala yang terlihat. Periksa lagi setelah memasang rambut dan bayangan.

| Bagian | Ukuran |
|---|---|
| Garis mata saat menghadap kamera | 55 sampai 65% tinggi kepala dari atas, termasuk rambut |
| Garis mata saat mendongak atau menunduk | Naik atau turun 0,10 sampai 0,15 dari letak itu |
| Jarak kedua mata | 0,43 sampai 0,58 |
| Pusat wajah saat menoleh | Bergeser 0,15 ke arah hadap |
| Kumis | Lebar 0,38 sampai 0,50 dan tinggi 0,14 sampai 0,22. Sisakan sela ke mata dan perlihatkan mulut di bawahnya. |
| Mulut tertawa | Lebar 0,39 dan tinggi 0,31 |
| Alis | Goresan setebal 0,01 |

### Arahkan perubahan raut

Mulai hitungan frame saat raut berubah. Pertahankan bagian wajah yang tidak ikut bereaksi. Atur gerak per frame menurut [kendali mimik](../../../../scripts/aset-bersama/hypoverum/README.md#akting-wajah).

| Maksud tokoh | Pose dan raut | Bagian yang perlu terlihat |
|---|---|---|
| Menikmati kejutan | `senang`, dari `Senyum` ke `Girang` | Saat senyum pecah, lipat satu mata. Buka mulut. Arahkan kerut pipi ke sudut bibir. Tahan mata jauh dan dua kerut dahi. |
| Mengurungkan teguran | `periksa`, dari `Tegas` ke `Reda` | Pisahkan alis dari kelopak pada aksen pertama. Biarkan alis turun selama lima frame. |
| Menjawab lalu tertawa | `periksa`, dari `Bicara` ke `Tawa` | Tutup mulut pada jeda. Saat rahang membuka, angkat kumis. Periksa ruang antara bibir bawah dan kerah. |
| Mengikuti sasaran lalu membentak | `periksa` dengan `Murka`, lalu `teguran` dengan `Teriak` | Arahkan pupil lebih dulu. Jaga sela putih di antara sapuan alis. Pertahankan lidah di dalam batas bibir. |
| Menyadari kesalahan | `gugup` dengan `Panik` | Tempelkan tangan ke pipi. Tekan kelopak sebelum tetes pertama jatuh. |

Isi rongga mulut dengan abu keunguan. Beri lidah merah bata satu sisi gelap dan satu aksen terang. Saat gambar mengecil, kurangi kerut yang mulai menyatu. Pertahankan bentuk kelopak dan bukaan mulut.

### Pilih ekspresi tetap

| Keadaan | Ekspresi | Pose |
|---|---|---|
| Menjelaskan | `bicara` | `samping`, `bangga` |
| Curiga | `bisik`, `curiga` | `bisik`, `lemas` |
| Membantah | `murka` | `tuding` |
| Terkejut | `melotot`, `melongo` | `pipi` |
| Melihat bencana | `syok` | `pipi` |
| Menunggu kabar buruk | `cemas` | `lemas`, `gugup` |
| Terharu atau malu | `haru`, `tunduk` | `lemas`, `pipi` |
| Meremehkan atau sombong | `cibir`, `angkuh` | `bangga`, `samping` |
| Gugup | `panik` | `pipi`, `lemas` |
| Kedinginan | `gigil` | `gigil` |
| Berhasil | `girang`, `lega` | `hore`, `bangga` |
| Bekerja keras | `ngeden` | Buat pose sesuai letak tangan pada benda. |
| Menyerah | `pasrah` | `lemas` |
| Kalah | `tumbang` | `lemas` |

## Arahkan perhatian penonton

- Untuk menunjukkan lokasi, mulai dengan gambar lebar. Sisakan ruang di depan arah gerak tokoh dan pertahankan satu patokan saat kamera mendekat.
- Untuk memperlihatkan tindakan, gunakan gambar sedang yang memuat wajah, tangan, dan objek. Arahkan mata ke sasaran sebelum tangan bergerak. Saat tangan melepas benda, pertahankan posisi benda di tempat kontak.
- Untuk menampilkan reaksi, dekatkan kamera atau ganti pose. Ubah arah alis, bukaan mata, atau bentuk mulut sesuai dengan makna ucapan. Tahan reaksi sampai terbaca.
- Saat dua tokoh berbicara, tetapkan posisi kiri dan kanan. Pertahankan kamera di satu sisi garis yang menghubungkan mereka. Jika sisi perlu berganti, tunjukkan kembali posisi keduanya dalam gambar lebar.
- Saat menampilkan peta atau grafik, pindahkan perhatian dari tokoh ke data. Posisikan tangan, penanda, dan label berdasarkan titik yang sama. Pertahankan konteks saat tokoh keluar dari layar.

## Gerakkan tokoh

Saat maksud tokoh berubah, tukar pose utama. Jika reaksi sudah terbaca dari wajah, tahan tubuh. Untuk mengatur jeda, lihat [contoh hitungan per frame](../../../../research/hypoverum/ukur-akting/README.md).

| Gerak | Waktu dan ukuran |
|---|---|
| Ganti pose, `gepeng` | Pose lama turun 0,1 detik, gambar ditukar, lalu pose baru naik 0,1 detik |
| Kedalaman gepeng | Tinggi 0,59 (`BESAR`) untuk kejutan, 0,80 (`SEDANG`) untuk tokoh dekat, 0,90 (`RINGAN`) untuk perubahan kecil |
| Ekspresi sederhana, `dua` | Dua gambar bergantian tiap 7 frame bila gerak memang berulang, misalnya menggigil |
| Tawa dekat, `Raut::Tawa` | Puncak di frame lokal 5, 15, 25 sampai 26. Rahang menutup lebih lama sampai siklus berikutnya pada frame 40. Gerakkan bahu mengikuti aksen. |
| Teriak, `Raut::Teriak` | Dua ayunan lidah per 25 frame. Tahan rongga dan biarkan ujung lidah bergerak di dalamnya. |
| Benda atau tulisan muncul, `muncul` | Tinggi 0 ke 1 selama 0,15 detik |
| Benda mendarat, `pantul` | Melewati tujuan satu kali, lalu berhenti |

- Jika satu kata memicu perubahan pose, tukar gambar tepat pada kata itu.
- Tahan pose utama sampai niat tokoh terbaca. Gunakan 0,8 detik sebagai awal uji. Perubahan ekspresi di dalam pose dapat berlangsung satu frame.
- Saat telapak kaki menumpu, gunakan `dari_titik` dengan patokan tumit pada tiap gambar dan tahan posisinya di ruang adegan. Untuk bidikan dekat, gunakan `dari_kepala()` jika pusat wajah perlu tetap di tempat.
- Saat tokoh berbicara, ambil bukaan `Raut::Bicara` dari aksen dan jeda rekaman. Tutup mulut ketika ucapan berhenti. Biarkan tokoh pendengar bereaksi tanpa ikut mengucapkan narasi.
- Untuk memindahkan tokoh, potong ke adegan berikutnya atau geser lembarannya sambil mengganti dua pose. Gaya ini tidak memakai siklus jalan.
- Biarkan benda yang tidak dipegang tetap diam saat tokoh gepeng.
- Tempatkan tokoh sedikit ke samping di depan objek utama agar objek tetap terlihat.

### Pegang benda

Tangan harus tampak menahan benda. Jika benda bergagang, buat benda dan tangan dalam satu pose Blender. Jika benda membuka atau berputar, pisahkan jari depan dari lengan belakang. Gunakan satu titik putar untuk benda dan bagian tangan yang memegangnya.

1. Tentukan titik tengah dan arah gagang.
2. Hitung pergelangan dengan `pegang` di [`pose.py`](../../../../scripts/aset-bersama/hypoverum/alat/pose.py).
3. Pilih bentuk tangan yang menyentuh permukaan. Gagang tipis memerlukan `genggam`.
4. Arahkan benda agar mata dan mulut tokoh tetap terlihat.
5. Simpan ujung benda di `titik` jika air, cahaya, atau tali harus keluar dari sana.
6. Periksa potongan gambar tangan dengan `frame WAKTU --crop x,y,w,h`.

| Benda | Arah jari sebelum menekuk | Arah telapak |
|---|---|---|
| Koper dan tas jinjing | Ke bawah | Ke belakang tubuh |
| Pengeras suara dan kaca pembesar | Ke depan | Ke sisi gagang |
| Ponsel dan paspor yang diperlihatkan | Ke atas | Ke kamera |
| Papan catatan | Melintang di bawah papan | Ke atas |
| Pena | Serong ke bawah | Ke papan |

## Pilih sudut kamera

Pilih sudut menurut hal yang perlu dirasakan atau dipahami penonton. Satuan T adalah tinggi satu tokoh.

| Bidikan | Letak kamera | Pakai untuk |
|---|---|---|
| Seluruh badan | Jarak 2 sampai 2,6 T, tinggi 0,4 sampai 0,6 T | Tindakan dan tempat |
| Dekat | Jarak 0,9 sampai 1,3 T, tinggi 0,6 sampai 0,8 T | Ekspresi dan sindiran |
| Balik bahu | Tokoh depan 0,5 T, tokoh tengah 2 T dari kamera | Pertentangan dua pihak |
| Menunduk 30 sampai 70 derajat | Di atas kepala | Denah, peta, atau tokoh yang tidak berdaya |
| Mendongak 6 sampai 15 derajat | Tinggi 0,1 sampai 0,4 T | Tokoh yang berkuasa atau mengancam |
| Dari sela benda | Benda gelap dan kabur di 0,3 sampai 0,6 T | Mengintip dan kedalaman |
| Benda raksasa | Benda utama di 0,5 sampai 1 T, tokoh kecil di 2,5 T | Skala, tekanan, atau lelucon |

### Pilih kamera dari narasi

Tentukan dulu apa yang sudah dan belum diketahui penonton pada kalimat itu. Pakai [contoh waktunya](../../../../research/hypoverum/empat-short.md#narasi-dan-kamera) jika perlu.

| Isi kalimat | Kamera dan susunan |
|---|---|
| Sebab yang belum diketahui | Sejajarkan kamera, kepala tokoh, dan sebabnya sehingga sebab itu tertutup. Mundur sambil bergeser ke samping pada kata penentu. |
| Ancaman yang bertambah | Tahan kamera di depan tokoh. Munculkan sosok satu per satu di belakangnya sambil meredupkan ruangan. |
| Kekuasaan mutlak | Susun ruangan simetris. Letakkan tokoh di titik hilang, lalu maju pelan dari posisi rendah. |
| Hubungan dua tempat | Naikkan kamera sampai kedua tempat terlihat dalam satu bidang. |
| Skala atau kekosongan | Mundur cepat sampai tokoh tampak kecil di ruang kosong. |
| Reaksi orang lain | Letakkan wajah besar di depan dan kejadiannya kecil di belakang. |
| Daftar alasan | Tahan satu meja dari atas. Ganti bendanya pada setiap alasan. |

### Pilih lensa

Gunakan panjang fokus `Kam.f` dalam piksel kanvas. Bandingkan dua jarak dengan tinggi subjek yang sama melalui `Kam::bidik`. Pilih dari hubungan benda depan dengan latar.

| Kebutuhan | Percobaan pada sisi panjang 1920 px |
|---|---|
| Kabin, celah, lintasan dekat atau sudut pandang tokoh | Mulai dengan f = 1152. Dekatkan kamera. Jauhkan wajah dari tepi jika proporsinya berubah berlebihan. |
| Tangan dan reaksi dalam satu bidang | Mulai dengan f = 1920. Pertahankan hubungan telapak dan sasaran. |
| Memisahkan ekspresi dari keramaian | Coba f = 2400 sambil mundur. Periksa apakah latar yang membesar justru menutup siluet. |

Jika bukti ada pada pantulan, pertahankan bingkai kaca sebagai pembanding. Jika memakai `Lukis`, render pantulan terpisah di balik batas kaca. Pertahankan kontur dan bayangan bertingkat pada tokoh.

Untuk mengubah hubungan benda dekat dan jauh, pindahkan kamera dengan f tetap. Untuk memperbesar seluruh bidang tanpa membuka sisi baru, ubah f dengan posisi tetap. Jika fokus berpindah, ukur jarak ke sasaran baru. Hindari kabur pada penunjuk skala. Lihat [perbedaan gerak kamera dan objek](../../../../research/hypoverum/ruang-suara.md#kamera-nilai-terang-dan-perhatian).

### Susun kedalaman

- Pakai tiga sampai lima lapisan. Tentukan jarak benda depan, tokoh, dan latar dalam T. Biarkan benda terdepan terpotong tepi gambar.
- Arahkan garis lantai, rak, atau deretan rumah ke tokoh atau sebab kejadian.
- Untuk mencari cakrawala, pilih dua kelompok garis mendatar yang sejajar di dunia dan berbeda arah antarkelompok. Perpanjang garis setiap kelompok hingga bertemu. Hubungkan kedua titik hilang. Jika hanya satu kelompok terlihat, tentukan kemiringan kamera dari petunjuk lain.
- Saat kamera bergeser ke samping, periksa posisi ketiga lapisan di awal, tengah dan akhir. Benda dekat yang diam berpindah lebih jauh di layar daripada benda jauh yang diam.
- Jika sisi baru wajah terlihat, gambar pose dari sudut itu di Blender. Pertahankan sumbu tatapan dan letak benda yang disentuh.
- Pada bidikan balik bahu, kepala tokoh depan mengisi sekitar sepertiga lebar gambar dan tiga kali lebih besar daripada kepala tokoh tengah.
- Jika dua bidikan setinggi mata memperlihatkan reaksi berbalasan, pertahankan garis pandang. Jika potongan terasa meloncat, ubah ukuran sasaran atau potong pada gerak.
- Miringkan kamera paling banyak 5 derajat untuk keadaan yang tidak stabil. Kembalikan ke 0 saat menampilkan angka atau peta.

### Gerakkan kamera

Tentukan apa yang perlu terlihat di akhir gerak. Jika gambar awal sudah memperlihatkannya, tahan kamera. Jika lintasan menjelaskan jarak atau hubungan dua benda, pertahankan satu patokan sepanjang gerak. Pilih satu gerak utama per bidikan.

Tandai satu titik pada sasaran. Catat posisi dan ukuran sasaran di awal dan akhir gerak. Tentukan kapan kamera mulai bergerak, tiba dan boleh bergerak lagi. Jika sasaran bergerak, ikuti jalur utamanya. Misalnya, ikuti laju kendaraan sepanjang jalan. Biarkan roda naik turun terhadap badan kendaraan.

Gunakan [pengukuran lima video](../../../../research/hypoverum/kamera.md) untuk memilih bentuk gerak. Pakai nilai berikut sebagai percobaan awal pada 9:16. Untuk 16:9, pertahankan laju di [tabel format](#pilih-format).

| Yang perlu terlihat | Gerak kamera | Cara memeriksa |
|---|---|---|
| Perubahan kecil pada satu detail | Dekati detail selama 0,8 sampai 1,2 detik. Pertahankan posisinya dengan [`Kam::bidik`](../../../../scripts/aset-bersama/hypoverum/README.md#bidik-satu-patokan). Tahan kamera selama perubahan berlangsung. | Periksa titik yang dibidik terhadap tepi layar. Jika bagian yang berubah keluar layar, kurangi perbesaran. |
| Benda kecil di antara banyak benda | Mulai dekat. Mundur selama 1,3 detik dengan `halus`. Pertahankan benda pertama di layar sampai susunannya terlihat. | Jika benda pertama tertutup sebelum hubungannya jelas, geser tujuan ke sisi yang lapang. |
| Akibat di ujung lintasan | Ikuti arah perjalanan. Perlambat kamera menjelang tujuan. Saat benda tiba, tahan kamera pada tujuan. | Periksa apakah jarak benda ke tujuan masih tampak menyusut. Jika keduanya tampak diam, hentikan kamera lebih awal. |
| Perpindahan perhatian dalam satu ruang | Geser pandangan selama sekitar 0,9 detik dengan `halus`. Sisakan satu patokan ruang di antara kedua sasaran. | Jika penonton perlu melihat sisi baru, ikuti [aturan sudut gambar](#siapkan-tokoh-dan-latar). |
| Gerak relatif atau ukuran yang harus dibandingkan | Tetapkan posisi, sudut dan lensa selama perbandingan. Pertahankan patokan yang diam di ruang adegan. | Periksa patokan terhadap tepi layar. Jangan kunci kamera pada benda yang geraknya sedang diukur. |

Untuk membedakan gerak pelan dari kamera diam, periksa juga tepi latar. Jika sasaran perlu tetap di tempat saat latar bergeser, hitung posisi kamera setiap frame dari patokan. Jika kamera harus berhenti, gunakan posisi sasaran pada waktu tiba meskipun benda terus bergerak.

Jika kamera perlu melewati benda depan, tempatkan benda itu lebih dekat daripada sasaran. Majukan kamera dengan panjang fokus tetap. Periksa kapan tepi benda depan keluar layar. Jika benda itu melewati sasaran, geser lintasan kamera ke samping.

Untuk gerak berikut, gunakan nilai sesuai format.

| Tujuan | Gerak utama | Nilai awal |
|---|---|---|
| Mendekati tokoh selama penjelasan | Maju pelan dengan `campur` dan `halus` | Laju maju di [tabel format](#pilih-format) |
| Memunculkan grafik | Mundur perlahan sampai semua nilai muncul, lalu tahan | Laju mundur di [tabel format](#pilih-format) |
| Memperlihatkan ukuran objek | Mundur dari detail ke tampilan utuh | 1 sampai 1,3 detik |
| Mengungkap sebab di belakang tokoh | Mundur sambil bergeser ke samping, lalu tahan sampai sebabnya terbaca | 1,5 sampai 2 detik, menurut laju mengungkap di [tabel format](#pilih-format) |
| Menekankan satu kata | Maju mendadak dengan `cepat` | 0,2 sampai 0,4 detik |
| Menandai benturan | `getar` | 0,45 detik |
| Memindahkan perhatian antartokoh | Pindah fokus dengan `kabur` | 0,3 detik |
| Memperlihatkan tempat | Menukik dari atas ke setinggi dada | 1,5 sampai 2 detik |

- Jika kamera mulai dari diam dan berakhir diam, gunakan `halus`. Jika gerak sudah cepat saat bidikan dimulai, gunakan `cepat` untuk memperlambatnya. Jika gerak berlanjut dengan laju tetap, gunakan `u` tanpa mengulang percepatan di tengah lintasan.
- Saat penonton membandingkan angka, membaca reaksi atau mengikuti kontak, tahan kamera. Untuk menguji waktu tahan, mulai dengan 0,6 detik pada 9:16. Perpanjang sampai perbandingan atau akibatnya jelas.
- Jika jawaban tersembunyi, periksa frame pertama yang memperlihatkannya. Jika gerak membuka jawaban terlalu awal, tunda awal gerak atau ubah lintasannya.
- Selesaikan perpindahan fokus sekitar 0,1 detik sebelum tokoh berikutnya bereaksi.
- Saat memperlihatkan ukuran objek, mulai mundur pada kata yang menyebut ukurannya.
- Batasi penggunaan `getar` sesuai dengan [tabel format](#pilih-format).
- Pertahankan ketajaman label dan penggaris.

### Peralihan

Gunakan potongan langsung untuk perubahan informasi yang sudah jelas. Jika penonton perlu mengikuti arah atau melewati penghalang, pilih sambungan menurut hubungan ruang berikut.

Di ruang 3D, gunakan [`Sambungan`](../../../../scripts/aset-bersama/hypoverum/README.md#sambungkan-bidikan-3d).

| Hubungan dua bidikan | Cara masuk |
|---|---|
| Masuk ke ruang, celah, atau benda yang dituju | `Maju` |
| Keluar dari ruang untuk memperlihatkan keseluruhan | `Mundur` |
| Perhatian pindah ke kiri, kanan, atas, atau bawah | `Kibas` searah tujuan |
| Kamera menembus awan, debu, asap, atau air | `Tutup` dengan warna bahan itu |
| Cerita berbalik arah | `Putar` |
| Hantaman, kejutan, atau jawaban mendadak | Potongan langsung |

- Jika tindakan berlanjut, cocokkan arah gerak. Jika arah sengaja berbalik, perlihatkan titik baliknya.
- Periksa sambungan dalam keadaan bergerak. Lihat sedikitnya enam frame di sekitar setiap potongan.
- Jika ada benda yang melintas dekat lensa, letakkan puncak desir saat tepinya melintas. Biarkan potongan biasa tanpa aksen tambahan.
- Gunakan benda dalam adegan sebagai penutup lensa jika ceritanya memungkinkan, misalnya air, debu, atau kertas. Pakai `asap` jika adegan memuat api atau ledakan. Pakai `tutup` untuk benda besar yang melintas.
- Pada lembaran 2D, gunakan `geser` hanya jika arah geraknya menghubungkan dua tempat atau topik.
- Gunakan `putar` hanya jika perubahan orientasi memperjelas titik balik. Ikuti batasnya di [tabel format](#pilih-format).
- Jika tindakan berlanjut, cocokkan posisi tangan dan benda di kedua sisi potongan.
- Jika bentuk yang sama muncul dalam dua adegan, sejajarkan pusat dan ukurannya saat memotong gambar.
- Untuk `geser` dan `putar`, gunakan `u = waktu_video - waktu_potongan` dalam detik. Efeknya berjalan dari 0,18 detik sebelum potongan sampai 0,20 detik sesudahnya.

## Atur gambar

- Tambahkan bayangan kontak di bawah tumpuan jika belum ada pada render. Arahkan bayangan jatuh menjauhi lampu. Jangan gandakan bayangan yang sudah dibuat mesin 3D.
- Pada latar gelap, pisahkan siluet pakaian dari latar dengan cahaya tepi atau latar yang lebih pucat.
- Batasi benda yang melintas di depan tokoh utama. Wajah tidak boleh tertutup saat narator membahas reaksinya.
- Pada 9:16, letakkan telapak kaki di atas y = 1270 px atau potong tokoh di bawah area caption. Isi tanah di bagian bawah dengan benda depan yang gelap atau kabur.
- Gunakan skala yang sama untuk objek yang dibandingkan. Jika lebar atau jarak hanya berupa ilustrasi, beri keterangan pada dimensi tersebut.
- Beri label jika penonton tidak dapat mengenali nama atau nilai dari gambar saja.
- Tempatkan judul dan bukti di dalam area pada [tabel format](#pilih-format). Sisakan jarak minimal 60 px antara teks 3D dan tepi layar.
- Gambar caption di lapisan teratas, setelah semua efek warna dan peralihan.

## Tulis judul dan angka

Jika nama atau nilai perlu dibaca lebih lama daripada ucapan, tempatkan pada benda yang sesuai seperti papan, meteran atau peta. Jika tidak ada permukaan yang sesuai, gunakan [`Judul`](../../../../scripts/aset-bersama/hypoverum/README.md#judul-dan-caption). Jangan memakai kartu judul berlatar polos, garis hias, atau subjudul berhuruf renggang.

| Unsur | Nilai awal |
|---|---|
| Fon | Montserrat Black untuk angka dan pernyataan. Source Serif 4 Bold untuk tempat, tanggal, dan lembaga. |
| Isi | Paling banyak dua baris pendek, misalnya "208 dari 419" |
| Kemunculan | Satu huruf setiap 1/30 detik, mulai saat kata terkait diucapkan |
| Kemiringan | 8 sampai 16 derajat ke dalam ruang (`yaw`) dan 2 sampai 5 derajat pada bidang gambar (`roll`) |
| Warna | Putih. Kuning untuk angka penentu, merah untuk bahaya atau batas. |
| Ukuran | Angka penentu 1,2 sampai 1,8 kali teks di sebelahnya |

- Periksa judul pada awal dan akhir gerak kamera. Jauhkan judul dari lintasan kepala dan benda.
- Saat membahas korban, gunakan fon serif putih tanpa warna penekanan.

## Tulis caption

Ikuti [pilihan format](#pilih-format) dan [aturan caption bersama](../../../bersama/produksi.md#caption). Terapkan ukuran berikut untuk caption di dalam gambar.

Pisahkan teks ucapan dari tulisan yang melekat pada benda. Pertahankan caption pada koordinat layar saat kamera bergerak. Tempatkan label pada koordinat benda.

- Tampilkan paling banyak dua kata sekaligus. Kedua kata muncul bersama saat kata pertama diucapkan dan membesar dalam 0,1 detik. Jika kata kedua membocorkan jawaban, mulai kelompok baru pada waktu kata kedua.
- Gunakan Montserrat Black 900 pada 72 px untuk 9:16 atau 54 px untuk 16:9. Pakai isi putih dan sapuan hitam 12 px di belakang isi. Pertahankan spasi bawaan fon. Tulis dengan huruf besar dan kecil seperti kalimat biasa.
- Tempatkan caption dalam satu baris. Pada 9:16, gunakan area x = 110 sampai 970 px dan y = 1290 sampai 1440 px. Pada 16:9, gunakan area x = 360 sampai 1560 px dan y = 920 sampai 1010 px.
- Ukur lebar dengan fon yang sama. Sisakan 6 px untuk tinta di setiap tepi. Jika baris terbungkus atau melewati bidang, bagi kata menurut makna. Biarkan satu kata tampil sendiri jika pasangannya termasuk frasa berikutnya. Periksa waktu dalam `masalah_caption` di laporan visual video tegak.
- Untuk menonjolkan satu kata penentu, tambahkan `{"merah": true}` pada `metadata` kata itu. Untuk seruan tunggal, gunakan `{"besar": true}` hanya jika lebar pada skala 1,6 masih muat.
- Jika judul sudah menampilkan kata yang sama saat diucapkan, hilangkan kata itu dari caption. Pertahankan waktu kata lainnya.

## Susun suara

Gunakan [Profil::Hypoverum](../../../../scripts/aset-bersama/audio/README.md#campuran-episode) pada 60 fps. Ikuti [susunan trek dan pengukuran bersama](../../../bersama/audio.md). Pertahankan sasaran −15 LUFS jika proyek atau platform tidak menentukan lain.

1. Tandai bunyi yang menjelaskan sesuatu di luar gambar, misalnya mobil yang mendekat sebelum terlihat di spion. Jika pantulan membesar karena kaca bergerak, pertahankan jarak bunyi mobil dan gerakkan bunyi dudukan kaca. Jika identitas sumber merupakan jawaban, tahan ciri khas bunyinya sampai kata penentu.
2. Saat lokasi tetap, pertahankan suasana pada perpindahan sudut. Saat pandangan masuk ke kabin, redam frekuensi tinggi dari luar. Pertahankan arah kendaraan. Saat benda berubah bahan, ubah tekstur bunyi mengikuti perubahan yang terlihat.
3. Tandai gerak awal, kontak dan sisa getaran. Selaraskan aksen berkas dengan kontak melalui `p.kontak`. Jika ada rangkaian cepat, pakai satu bunyi berkelanjutan dan satu akibat yang jelas.
4. Saat niat berubah, coba hilangkan ketukan sebelum mengubah melodi. Saat penonton menunggu jawaban, sisakan ruang dan suara napas. Kembalikan musik setelah raut terbaca. Ikuti [aturan korban](../../../bersama/produksi.md#topik-sensitif-dan-korban) saat membahas korban.
5. Bandingkan cuplikan dengan dan tanpa aksen. Jika konsonan, jarak atau penyebab lebih jelas tanpa aksen, hapus aksen itu. Dengarkan dalam mono pada volume rendah.

### Pilih bunyi

Cari dengan `just aset cari --profil hypoverum`. Pilih berdasarkan fungsi dalam narasi. Jika paket lokal belum ada, pulihkan [cadangan koleksi](../../../../scripts/aset-bersama/README.md#cadangkan-dan-pulihkan) atau pilih bunyi berizin dari koleksi bersama. Gunakan satu versi utuh atau instrumen terpisah sesuai [panduan musik](../../../bersama/audio.md#atur-musik-di-sekitar-ucapan).

| ID lokal | Cara memakai |
|---|---|
| `hyp-jejak` | Gunakan petikan untuk penyelidikan. Coba posisi sumber sekitar detik 5 jika bas perlu langsung masuk. |
| `hyp-jarak` | Mulai dengan denyut rendah. Dekatkan nada tinggi sekitar detik 11 ke saat bahaya disadari. Sisakan peluruhan sesudah detik 25. |
| `hyp-ruang`, `hyp-jalan` | Pilih ventilasi ruangan atau angin dan lalu lintas jauh. Hindari pengulangan ketuk ruangan sekitar detik 7. Sambung dengan pudar silang jika perlu. |
| `hyp-kain`, `hyp-kait`, `hyp-papan`, `hyp-kerikil` | Gunakan akhir tarikan lengan, klik pengunci, pintu kayu atau butir pertama. Setelah `just aset pakai`, baca `accent` di `aset.json` episode. Nilai ini memakai detik sejak awal sumber. |
| `hyp-lintas` | Pakai saat mobil mendekat. Potong ke suara dalam kabin sebelum akhir klip. |
| `hyp-desir`, `hyp-turun` | Gunakan untuk lintasan dekat atau percepatan turun. Hindari menambah keduanya pada gerak yang sama. |

Contoh untuk kait yang menutup pada F144. Dengan aksen 0,457 detik di dalam berkas, `p.kontak("hyp-kait.wav", 144, 0.457, 1.0, 0.)` memulai trek pada 1,943 detik. Periksa posisi sumber dengan `audio at 2.4s`. Dengarkan juga bagian sebelum klik. Jika gesekan membuka jawaban terlalu dini, potong bagian awal lewat argumen terakhir tanpa melewati aksen. Atur gain sambil mendengarkan kata yang bersamaan. Jika perlu mengubah instrumen sendiri, gunakan lapisan `musik-arus-*`, `musik-detak-*` atau `musik-prisma-*`.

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

Jalankan [pemeriksaan akhir bersama](../../../bersama/produksi.md#pemeriksaan-akhir), `just audio NAMA hypoverum`, dan `just visual NAMA hypoverum --video BERKAS.mp4`. Periksa juga butir penilaian cerita dan akting berikut pada ukuran tayang. Untuk video 16:9, lanjutkan dengan [pemeriksaan video panjang](panjang.md#periksa-video-panjang).

- [ ] Periksa tiga frame di sekitar kata penentu. Cari jawaban yang bocor melalui caption dua kata, pantulan, sisa peralihan atau bunyi.
- [ ] Jika pembuka memuat bantahan, reaksi tokoh mengikuti waktu bantahan dalam rekaman.
- [ ] Setiap cara masuk sesuai dengan daftar adegan, dan arah gerak berlanjut melewati potongan.
- [ ] Periksa posisi dan ukuran patokan sepanjang gerak kamera, lalu bandingkan dengan kamera diam. Jika gerak tidak memperjelas lintasan, letak, atau perbandingan, gunakan bidikan diam.
- [ ] Tanpa suara, penonton mengenali siapa yang melihat apa, kapan reaksinya berubah, dan ke mana tatapannya mengarah.
- [ ] Gerak mulut sesuai ucapan dan berhenti saat jeda atau saat tokoh hanya bereaksi. Pada tokoh berkumis, mata dan mulut tetap terlihat.
- [ ] Semua unsur selain tokoh tampak nyata. Arah dan warna cahaya pada tokoh sama dengan latarnya, dan tubuh tokoh utuh di setiap celah perabot.
- [ ] Tangan, benda, dan pakaian tidak saling menembus; jari mengelilingi gagang dan tidak menutupi mata atau mulut.
- [ ] Saat pose berganti, tumit dan ujung sepatu penopang tetap di atas bayangannya. Posisi tangan dan benda berlanjut saat sudut kamera berganti.
- [ ] Siluet pipi, dagu di depan kerah, dan rambut tetap sesuai sudut kepala; mata dan kumis tidak meloncat saat raut berganti.
- [ ] Pada awal, tengah dan akhir gerak, pastikan patokan 3D berimpit dengan pijakan. Periksa arah cahaya pada wajah, tangan dan tanah. Pastikan tepi bawah lembaran tidak terpotong di tengah gambar.
- [ ] Pada bidikan yang mengungkap sebab, sebab tertutup sampai kata penentu.
- [ ] Judul 3D terbaca pada adegan terang dan gelap serta tidak diulang oleh caption; dokumen deskripsi memuat sumber dan kredit wajib.
