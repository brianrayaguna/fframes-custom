# Panduan produksi Flofarana

Penyunting mengatur gerak sesuai dengan rekaman narasi. Di [Durian di Hotel](contoh.md), tamu melirik ke kanan saat caption "Kalian bakal didenda." muncul. Tiga frame kemudian, tagihan masuk dari kanan. Caption tetap terlihat selama tamu bereaksi.

[Aturan bersama](../../../bersama/produksi.md) memuat prioritas, satuan kanvas, dan [setelan ekspor](../../../bersama/produksi.md#ekspor). Contoh di sini memakai format tegak 9:16 pada 30 fps. Rentang frame mencakup kedua ujung. F10 sampai F13 berarti empat frame.

## Daftar adegan

Adegan pembuka langsung memperlihatkan masalah yang disebut narator. Dalam contoh durian, tamu sudah membawa buah ketika narasi dimulai. Narator tetap di luar layar.

Untuk setiap frasa, penyunting mencatat waktu ucapan, gambar yang diperlukan, dan sumbernya. Ia menandai bagian yang bergerak, titik yang tetap, serta kapan penonton bisa melihat akibatnya.

| Isi narasi | Gambar yang dibutuhkan | Waktu berpindah |
| --- | --- | --- |
| Reaksi tokoh | Mata melirik lebih dahulu. Tangan atau tubuh menyusul. | Setelah arah tatapan jelas, gambar beralih ke sasaran. |
| Ciri khas benda atau hewan | Foto menunjukkan objek utuh beserta bagian yang disebut narator. | Setelah penonton tahu letak detail, kamera mendekat. |
| Perpindahan | Benda, jalur, dan penghalang terlihat dalam satu bidang. | Kamera mengikuti benda bila jalurnya keluar dari bingkai. |
| Perbandingan | Kedua keadaan memakai sudut, skala, cahaya, dan titik tumpu yang sama. | Gambar berganti saat narator menyebut perubahan. Hasilnya bertahan cukup lama untuk dibandingkan. |
| Dugaan yang keliru | Tokoh bertindak sesuai dugaannya. Detail berikutnya menunjukkan letak kekeliruannya. | Tokoh bereaksi setelah detail itu terlihat. |

| Sebab yang belum diketahui tokoh | Kepala tokoh menutupi sebab itu. Kamera mundur sambil bergeser ke samping sampai keduanya terlihat. | Sebab terlihat tepat saat narator menyebutnya. Tokoh menyadarinya sesudah penonton. |
| Ancaman yang bertambah | Sosok atau benda muncul satu per satu di belakang tokoh. Ruangan meredup. | Setiap kemunculan mengikuti satu kata dalam narasi. |
| Daftar alasan | Satu meja terlihat dari atas dan bendanya berganti. | Benda berganti saat narator memulai alasan berikutnya. |

[Analisis empat video pendek](../../../../research/hypoverum/empat-short.md#narasi-dan-kamera) mencatat contoh dan laju kameranya.

Sebagai [perkiraan awal](../../../../research/flofarana/pengukuran.md#tempo-dan-bentuk-gambar-pada-sepuluh-video), satu adegan berlangsung 1,5 sampai 3,2 detik. Adegan bisa lebih panjang selama penonton masih mengikuti perubahan, misalnya retakan yang melebar hingga bilah patah.

Jika kalimat penutup sudah lengkap, gambar bertahan sampai reaksi terakhir terlihat. Jika kalimatnya menyambung ke awal video, penyunting memutar penutup dan pembuka secara berurutan untuk memeriksa sambungan ucapan dan gambar.

## Ilustrasi bertinta

Ilustrator membentuk dan mengatur pose pemeran baru di Blender. Ia juga memodelkan benda yang ikut berputar atau berpindah dalam genggaman. Hypoverum menjadi acuan bentuk, warna, garis, dan bayangan. Tokoh siap pakai dari koleksi Hypoverum tidak digunakan sebagai pemeran Flofarana.

| Aset | Ciri gambar | Saat bergerak |
| --- | --- | --- |
| Manusia | Kepala putih hampir bulat, pipi sedikit asimetris, dagu pendek agak ke samping. Rambut mengikuti dahi. | Siluet rambut dan pakaian tetap mudah dikenali saat tokoh berbalik. Mata, alis, dan mulut mengikuti kepala. |
| Hewan | Letak sendi, jumlah kaki, dan pola tubuh mengikuti foto spesies yang sama dari beberapa sudut. | Sayap berputar di pangkal, capit membuka di sendi, dan ekor mengikuti tubuh. |
| Benda | Bentuk luar dan bagian yang menjelaskan fungsinya terlihat jelas. | Tutup berputar pada engsel. Jarum berputar pada poros. Isi wadah dapat bergerak sendiri. |
| Latar | Sapuan cat memberi tekstur pada tanah, dinding, dan tumbuhan. Garis menipis dan kontras berkurang di kejauhan. | Saat kamera bergeser ke samping, benda dekat bergeser lebih jauh di layar daripada latar. |

Kontur luar berwarna cokelat kehitaman. Tebal awalnya sekitar 3 sampai 4 persen dari lebar kepala manusia. Garis di dalam bentuk lebih tipis dan meruncing. Batas antara warna dasar, bagian terang, dan bayangan tampak tegas. Sisi yang menghadap jendela, lampu, atau api mendapat garis terang berwarna. Bayangan paling gelap berada di titik sentuh, misalnya di bawah telapak kaki.

### Ruang dan kedalaman

Satu gambar biasanya memuat tiga sampai lima lapisan, misalnya surat yang terpotong tepi layar, tokoh, meja, rak, dan dinding. Garis lantai dan rak menuju titik hilang yang sama. Garis itu mengarahkan mata penonton ke tokoh atau benda yang sedang dibahas.

[Alat ruang](../../../../scripts/aset-bersama/hypoverum/README.md#susun-ruangan) menyediakan lantai, dinding, langit-langit, fasad rumah, dan perabot. Ilustrator bisa memakai latar dan benda itu bersama pemeran baru Flofarana.

### Dari Blender ke fframes

Untuk proyek baru di Mac, penyunting [menyiapkan alat gambar](../../../../scripts/aset-bersama/hypoverum/README.md#siapkan-alat). Contoh ini memakai nama proyek `video-saya`. Perintah dijalankan dari akar repositori.

```sh
just new video-saya --format portrait --fps 30 --backend skia-metal
```

Penyunting menambahkan pustaka berikut ke bagian `[dependencies]` di `projects/video-saya/Cargo.toml`.

```toml
hypoverum = { path = "../../scripts/aset-bersama/hypoverum" }
```

Ilustrator menyiapkan [aset episode](../../../../scripts/aset-bersama/hypoverum/README.md#tambah-gambar-untuk-episode) di dalam proyek.

| Berkas | Isi |
| --- | --- |
| `gambar/tokoh_baru.py` | Kostum dan pose baru untuk Blender. Benda yang ikut berputar dalam genggaman memakai sumbu yang sama dengan tangan. |
| `gambar/kain_baru.py` | Tekstur pakaian untuk badan, lengan, dan kaki. |
| `gambar/wajah_baru.py` | Ekspresi bertinta. Untuk mata yang bergerak, akhiran `:tanpa_mata` pada nama ekspresi mengosongkan tempat mata. |
| `gambar/benda_baru.py` | Gambar Skia untuk properti, latar, dan efek. |
| `gambar/daftar.py` | [Daftar kain, kamera, pose, dan keluaran](../../../../scripts/aset-bersama/hypoverum/README.md#daftar-gambar). `AKTING` menghasilkan kepala polos untuk ekspresi bergerak. `WAJAH` menghasilkan ekspresi tetap. |

Sebelum membuat semua pose, ilustrator membandingkan gambar wajah dari dekat dan gambar seluruh tubuh dengan acuan gaya. Ia memeriksa bentuk pipi, letak mata, dagu, garis luar, lipatan pakaian, dan bayangan pada ukuran tayang.

Setelah daftar gambar terisi, perintah berikut menjalankan [tahap pembuatan gambar](../../../../scripts/aset-bersama/hypoverum/README.md#buat-gambar) dari akar repositori.

```sh
scripts/aset-bersama/hypoverum/alat/gambar.sh projects/video-saya semua
```

Blender merender tubuh dengan latar transparan. Tahap `wajah` menulis gambar ke `film/` dan patokan kepala serta kaki ke `src/daftar.rs`. Jika mata bergerak terpisah, ilustrator mencantumkan `mata_goyang` di `BENDA`. Tahap `benda` lalu membuat bidang putih, pupil, dan garis kelopak. Pusat serta jari-jari kedua mata tercatat di `src/daftar.rs`. [Contoh kodenya](../../../../scripts/aset-bersama/hypoverum/README.md#pisahkan-mata) ada di README pustaka.

Jika proyek memakai templat fframes, penyunting [memuat gambar di `film/`](../../../../scripts/aset-bersama/hypoverum/README.md#susun-adegan) sekali di `src/main.rs`. Ia menggabungkan gambar dengan fon dan suara di `media/` melalui `CombinedMediaProvider`, lalu memakai gabungan itu sebagai `RenderOptions.media`. Di `src/lib.rs`, deklarasi `mod daftar;` memberi akses ke patokan tiap pose. Jika memakai kamera pustaka, penyunting memilih `Kanvas::TEGAK`. Laju video tetap 30 fps.

Makro `svgr!` menyusun gambar dan teks. Ilustrator tidak menggambar ulang tubuh, tangan, atau wajah dengan bentuk SVG.

Jika jari perlu menutupi foto atau wajah, ilustrator merender tangan secara terpisah dengan kamera dan resolusi yang sama. Karena tahap `wajah` memangkas tepi transparan tubuh, penyunting menyelaraskan lapisan tangan dengan patokan kaki pada kedua gambar. [Contoh genggaman](contoh.md#genggaman-dan-ekspresi) menunjukkan urutan lapisannya.

### Sambungan tubuh

| Bagian | Hal yang diperiksa ilustrator |
| --- | --- |
| Bahu dan siku | Lengan baju menyatu dengan badan baju di bahu. Saat lengan menyilang, siku tetap berjarak dari dada. Jika lengan menyentuh baju, `silang=True` membatasi peleburan di bahu. Penampang sebelum dan sesudah siku menjaga bentuk tekukan. |
| Pergelangan dan jari | Manset dan pangkal telapak bertemu di pergelangan. Pangkal jari menyatu dengan telapak. Saat tangan berputar, posisi ibu jari dan arah ruas sesuai dengan sisi telapak yang terlihat. |
| Genggaman | Jika kedua tangan menggenggam satu gagang, fungsi `pegang` menghitung posisi pergelangan dari titik dan arah gagang. Kamera yang sama memproyeksikan pusat dan tepi benda serta letak telapak. Jari yang paling dekat dengan kamera menutupi bagian depan benda. |
| Tumpuan | Kaki tetap menapak sampai tokoh mengangkatnya. Saat lutut menekuk, telapak tidak bergeser atau menembus lantai. |

Pada tekukan paling tajam, ilustrator memeriksa model dari samping dan dari sudut kamera. Penyunting lalu membandingkan frame sebelum, saat, dan sesudah kontak. [Uji sambungan di Blender](../../../../research/flofarana/sambungan.md) membantu menemukan celah. Bentuk genggaman dan garis jari tetap perlu diperiksa pada gambar akhir.

## Foto asli

Foto dipakai bila penonton perlu melihat ciri asli objek atau mengenali tempat dan peristiwa tertentu. Untuk reaksi tokoh, ilustrasi saja biasanya cukup.

1. Penyunting menentukan ciri yang harus tampak. Untuk membahas pola di sisi atas sayap kupu-kupu, misalnya, ia mencari foto dengan sayap terbuka.
2. Setelah memeriksa [koleksi bersama](../../../bersama/produksi.md#aset), penyunting menelusuri foto di internet. Kata pencarian bisa mencakup nama ilmiah, lokasi, waktu, dan sudut pengambilan gambar.
3. Di halaman sumber, penyunting mencocokkan keterangan foto dengan narasi dan memeriksa izin pakai. Ia menyimpan berkas asli di proyek serta mencatat judul, pembuat, tautan sumber, lisensi, perubahan, dan kredit.
4. Jika sumber atau izin pakai meragukan, penyunting mencari foto lain. Jika tidak ada foto yang dapat diverifikasi, ia memakai ilustrasi sesuai [aturan label rekaan](../../../bersama/produksi.md#label-rekaan). Gambar sintetis tidak dipakai sebagai bukti.

### Perpaduan foto dan ilustrasi

| Peran foto | Cara menyusun gambar |
| --- | --- |
| Latar | Arah cahaya, cakrawala, skala, dan bayangan tokoh mengikuti foto. Ilustrator memilih [cahaya tokoh](../../../../scripts/aset-bersama/hypoverum/README.md#daftar-gambar) yang paling dekat dengan foto, misalnya `senja` untuk sinar kuning dari samping. Jika tokoh lewat di belakang daun, daun menutupi bagian tubuh yang melintas. Detail di belakang tokoh bisa diredupkan. |
| Bukti | Bentuk, warna, ukuran relatif, dan isi dokumen tetap terlihat. Mata kartun dan efek komedi tidak menutupi detail yang sedang dibahas. Jika foto hanya menunjukkan contoh sejenis, keterangannya menyebut batas itu. |
| Peralihan | Satu patokan, misalnya bintik pada sayap, berada di posisi, arah, dan ukuran yang sama pada ilustrasi dan foto. Panah muncul setelah bintik terlihat. |
| Penjelasan | Ujung panah berhenti di tepi detail. Untuk menjelaskan mekanisme kunci, foto lubang kunci bisa beralih ke penampang bertinta saat anak kunci berputar. |
| Perbandingan | Setiap foto dari peristiwa berbeda memiliki keterangan sendiri. Untuk membandingkan ukuran sebenarnya, penyunting menyertakan skala dan satuannya. |

## Gerak patah-patah

Penyunting menahan satu pose, lalu menggantinya dengan pose yang siluetnya berbeda. Video tetap berjalan pada 30 fps. Ketika tubuh diam, kamera masih bisa mendekat, tetes air bisa jatuh, dan jejak aroma bisa naik. Setiap lapisan punya waktu sendiri.

### Waktu aksi

Penyunting menandai kata yang mendapat tekanan, lalu menentukan frame kontak. Dari sana ia menghitung mundur untuk menempatkan ancang-ancang. Dalam contoh ini, pengait kotak berbunyi pada F90.

| Frame | Yang terlihat |
| --- | --- |
| F78 sampai F83 | Pupil beralih ke pengait. Tangan masih di atas tutup. |
| F84 sampai F85 | Tangan menekan ujung tutup. Engsel tetap di tempat. |
| F86 sampai F87 | Tutup turun separuh jalan. Telapak mengikuti tepinya. |
| F88 sampai F89 | Masih ada celah antara tutup dan pengait. |
| F90 | Tutup menyentuh pengait. Terdengar satu klik. |
| F91 sampai F98 | Kedua tangan diam di atas kotak yang tertutup. |
| Mulai F99 | Pengait bergerak dari dalam. Mata tokoh menyusul. |

Dalam [contoh ayunan durian](contoh.md#gerak-yang-dapat-dipakai-ulang), empat pose pertama bertahan dua frame per pose. Pose kelima bertahan empat frame. Satu putaran memakan 12 frame atau 0,4 detik. Hitungan dimulai pada frame pertama ayunan, termasuk bila nomornya ganjil.

Kejutan bisa terjadi dalam satu frame. Jika lintasan perlu terlihat jelas, posisi benda bisa berubah setiap frame. Saat kecepatan asli menjadi bukti, penyunting mempertahankan waktu rekaman. Kontak tetap terjadi pada frame yang ditentukan meskipun jatuh di tengah pose yang sedang ditahan.

### Mata goyang

Mata goyang atau *googly eyes* mengarahkan perhatian ke benda yang dilihat tokoh. Ilustrator menempatkan mata, alis, dan mulut dalam satu kelompok yang mengikuti pusat, ukuran, dan kemiringan kepala.

| Bagian | Gerak dan bentuk |
| --- | --- |
| Mata terbuka | Kontur tinta mengelilingi bidang putih. Ada bayangan tipis di tepi bawah dan titik kilau pada pupil gelap. Diameter awal pupil sekitar 55 persen dari diameter mata. |
| Tatapan | Kedua pupil mengarah ke sasaran yang sama. Jika kepala atau sasaran berhenti mendadak, pupil bisa melewati sasaran sedikit lalu kembali sekali. Pupil tetap di dalam bidang putih. |
| Kedipan | Selama tujuh frame, tinggi bukaan berturut-turut 100, 70, 38, 0, 38, 70, dan 100 persen. Lebar mata tetap. Pada nol, garis kelopak menggantikan bidang putih dan pupil. |
| Sudut dan kedalaman | Pada tampak samping, ilustrator hanya menggambar mata di sisi yang menghadap kamera. Tangan atau tetes air di depan mata tetap terlihat saat tokoh berkedip. |
| Reaksi | Ketika tokoh menyadari sesuatu, benda bergerak lebih dahulu. Tatapan menyusul, lalu satu alis terangkat atau tangan berhenti. |

Jika narasi membahas mata hewan, bentuk dan letak mata mengikuti anatomi spesies itu. Tokoh pengamat bisa memberi reaksi lucu. Adegan tentang penderitaan atau korban berfokus pada kejadian dan bukti.

### Kamera dan potongan

Penyunting biasanya langsung memotong ke gambar berikutnya. Jika letak detail belum jelas, kamera mengikuti tangan atau penunjuk lalu mendekat selama 6 sampai 10 frame. Untuk menunjukkan perbandingan ukuran atau jarak, kamera mundur hingga kedua objek terlihat. Untuk mengungkap sebab di belakang tokoh, kamera mundur selama 45 sampai 60 frame dan tokoh mengecil 18 sampai 30 persen per detik.

Saat sudut berganti, gerak berlanjut dari posisi terakhir. Misalnya, aliran udara yang keluar ke kanan tetap bergerak ke kanan di ruangan berikutnya. Jika bentuk benda berubah, penyunting memakai bagian yang tetap sebagai patokan. Kamera berhenti dan gambar kembali tajam sebelum penonton perlu membaca, membandingkan, atau melihat kontak.

## Caption dan label

### Gaya caption

Posisi dan ukuran berikut memakai [kanvas tegak](../../../bersama/produksi.md#istilah-dan-satuan). Pilihan awalnya teks putih bergaris tepi. Jika pengguna atau seri menetapkan kotak hitam, penyunting memakai gaya itu sepanjang video.

| Pengaturan | Garis tepi | Kotak hitam |
| --- | --- | --- |
| Fon | Inter Bold 66 px, bobot 700 | Arial Bold 53 px atau Inter Bold 54 px, bobot 700 |
| Titik tengah | x = 540 | x = 540 |
| Garis dasar | y = 1396 | y = 1367 |
| Latar huruf | Garis hitam setebal 10 px dengan sudut bulat | Kotak setinggi 84 px dengan ruang 18 px di kiri dan kanan |
| Jika teks menutupi aksi | y = 1565 | y = 1467 atau 1550 |

Nama `font-family` mengikuti metadata berkas fon. Jika posisi teks perlu bergeser, posisi baru bertahan selama satu kelompok frasa. Caption tetap tajam dan tidak ikut bergeser saat kamera bergerak.

### Pergantian caption

Satu baris biasanya memuat dua atau tiga kata. Huruf kecil dipakai kecuali pada awal kalimat, nama, dan singkatan. Jika ucapan melewati potongan gambar, caption tetap tampil sampai frasa selesai. Penyunting menghilangkan caption yang seluruh isinya sudah muncul pada label atau balon ucapan. Tawa tanpa ucapan tidak memerlukan caption.

Sebelum waktu kata tersedia, [perkiraan durasi](../../../../research/flofarana/pengukuran.md#narasi-dan-caption) untuk satu sampai lima kata berturut-turut adalah 0,5, 0,8, 1,1, 1,4, dan 1,6 detik. Waktu akhir mengikuti [rekaman dan batas lebar teks](../../../bersama/produksi.md#caption).

### Label, angka, dan penunjuk

Setelan awal label memakai huruf kapital putih Inter ExtraBold berbobot 800 di atas bidang merah `#FC0000`. Jarak antarhuruf berkurang 1 px. Tinggi huruf kapital sekitar 40 sampai 46 persen dari tinggi bidang. Dua label yang berdampingan memakai bidang sama tinggi. Label yang melekat pada benda mengikuti geraknya.

Panah melengkung menunjuk satu detail. Garis putus-putus menunjukkan lintasan. Panah lurus merah menunjukkan arah gaya. Untuk menandai dugaan keliru, silang merah bisa terbentuk selama 10 sampai 18 frame dan selesai saat kata penolakan terdengar. Begitu angka berhenti berubah, nilai akhir dan satuannya tetap terlihat selama satu detik.

## Suara

Penyunting memakai [Profil::Flofarana](../../../../scripts/aset-bersama/audio/README.md#campuran-episode) pada 30 fps. Sejak menyunting narasi, ia mengikuti [panduan audio bersama](../../../bersama/audio.md). Sebelum memilih musik, ia mendengarkan narasi bersama bunyi tindakan. [Waktu aksen](../../../bersama/produksi.md#suara) mengikuti kejadian di layar. Jika proyek atau platform tidak menetapkan target lain, sasaran campuran akhir Flofarana adalah [−14 LUFS terintegrasi](../../../../skills/fframes-video/references/audio.md#check-the-mix).

| Kejadian | Bunyi |
| --- | --- |
| Satu ayunan terdiri atas beberapa pose. | Satu bunyi sapuan mencapai puncak saat gerak paling cepat. |
| Benda bergesekan dengan permukaan. | Gesekan berakhir saat benda terangkat. |
| Beberapa benda muncul berurutan. | Tiap kelompok bisa mendapat satu aksen untuk membedakan urutannya. |
| Tokoh menyadari sesuatu. | Musik mereda selama jeda. Kedipan bisa berlangsung tanpa bunyi. |
| Narator membandingkan bunyi dua bahan. | Kedua contoh terdengar sama nyaring, kecuali jika selisih kenyaringan menjadi bukti. |

Penyunting menyesuaikan irama bunyi dengan pergantian pose dan reaksi tokoh. Jika ketukan kayu atau gesekan memberi petunjuk tentang bahan benda, ia mengecilkan efek pendukung. Ia memastikan bunyi bahan itu tetap bisa dikenali dan akhir kata narator masih terdengar.

Penyunting menjalankan `just audio NAMA flofarana` untuk mencari bagian yang perlu didengar ulang. Ia memeriksa apakah ada letupan pada narasi, gesekan yang masih terdengar setelah benda terangkat atau ketukan yang menutupi kata.

## Pemeriksaan hasil

Sebelum ekspor, penyunting menerapkan [ukuran berkas dan setelan enkode](../../../bersama/produksi.md#ekspor) sambil mempertahankan ukuran kanvas. Saat menjalankan [pemeriksaan akhir](../../../bersama/produksi.md#pemeriksaan-akhir), ia meninjau bagian berikut pada ukuran tayang.

- [ ] Tanpa suara, penyebab kejadian, arah tatapan, dan reaksi tokoh masih bisa diikuti.
- [ ] Tokoh tetap dikenali saat ukuran atau sudut gambar berganti.
- [ ] Bahu, siku, pergelangan, dan jari tampak tersambung. Tumpuan, engsel, dan genggaman tidak bergeser saat pose berganti.
- [ ] Pupil mengikuti kepala, tetap di dalam mata, dan hilang saat kelopak tertutup.
- [ ] Saat pose ditahan, kamera, tetesan, asap, dan rekaman asli tetap bergerak sesuai waktunya.
- [ ] Ciri hewan dan benda sesuai dengan sumber. Saat gambar beralih ke foto, patokan yang sama langsung terlihat.
- [ ] Sisi terang tokoh menghadap sumber cahaya di latar atau foto. Garis lantai dan dinding bertemu di titik hilang yang sama.
- [ ] Foto, ilustrasi, dan rekonstruksi bisa dibedakan. Catatan proyek memuat sumber, lisensi, dan kredit foto.
- [ ] Label dan caption tidak menutupi tindakan. Pergantian pose dalam satu ayunan tidak memicu bunyi sapuan tambahan.
