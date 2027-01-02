# Panduan produksi Flofarana

Atur gerak sesuai rekaman narasi. Baca [aturan bersama](../../../bersama/produksi.md) untuk prioritas, satuan kanvas, [topik sensitif](../../../bersama/produksi.md#topik-sensitif-dan-korban), dan [setelan ekspor](../../../bersama/produksi.md#ekspor). Semua contoh di sini memakai format tegak 9:16 pada 30 fps. Rentang frame mencakup kedua ujung. F10 sampai F13 berarti empat frame. Saat merender lewat CLI, tulis rentang itu sebagai `10..14`.

## Daftar adegan

Buka adegan dengan masalah yang langsung disebut narator. Pertahankan narator di luar layar.

Untuk setiap frasa, catat waktu ucapan, gambar yang diperlukan, dan sumbernya. Tandai bagian yang bergerak, titik yang tetap, serta frame saat akibat terlihat.

| Isi narasi | Gambar yang dibutuhkan | Waktu berpindah |
| --- | --- | --- |
| Reaksi tokoh | Arahkan mata lebih dahulu. Susulkan tangan atau tubuh. | Beralih ke sasaran setelah arah tatapan jelas. |
| Ciri khas benda atau hewan | Tampilkan foto objek utuh beserta bagian yang disebut narator. | Dekatkan kamera setelah penonton tahu letak detailnya. |
| Perpindahan | Perlihatkan benda, jalur, dan penghalang dalam satu bidang. | Ikuti benda dengan kamera bila jalurnya keluar bingkai. |
| Perbandingan | Samakan sudut, skala, cahaya, dan titik tumpu pada kedua keadaan. | Ganti gambar saat narator menyebut perubahan. Tahan hasil cukup lama untuk dibandingkan. |
| Dugaan yang keliru | Tampilkan tindakan tokoh sesuai dugaannya, lalu tunjukkan detail kekeliruannya. | Tampilkan reaksi tokoh setelah detail terlihat. |
| Sebab yang belum diketahui tokoh | Tutupi sebab di balik kepala tokoh. Mundurkan kamera sambil menggeser ke samping sampai keduanya terlihat. | Perlihatkan sebab tepat saat narator menyebutnya. Susulkan reaksi tokoh sesudahnya. |
| Ancaman yang bertambah | Munculkan sosok atau benda satu per satu di belakang tokoh sambil meredupkan ruangan. | Ikuti satu kata dalam narasi untuk setiap kemunculan. |
| Daftar alasan | Tampilkan satu meja dari atas dan ganti bendanya. | Ganti benda saat narator memulai alasan berikutnya. |

Lihat [analisis empat video pendek](../../../../research/hypoverum/empat-short.md#narasi-dan-kamera) untuk contoh laju kamera. Gunakan 1,5 sampai 3,2 detik sebagai [perkiraan awal](../../../../research/flofarana/pengukuran.md#tempo-dan-bentuk-gambar-pada-sepuluh-video) lama adegan. Perpanjang adegan selama perubahan masih diikuti penonton.

Jika kalimat penutup sudah lengkap, tahan gambar sampai reaksi terakhir terlihat. Jika kalimat menyambung ke awal video, putar penutup dan pembuka secara berurutan untuk memeriksa sambungan ucapan dan gambar.

## Ilustrasi bertinta

Bentuk dan atur pose pemeran baru di Blender dengan alat Hypoverum. Ikuti gaya bentuk, warna, garis, dan bayangan Hypoverum pada tokoh. Render latar dan benda dengan [bahan serta cahaya nyata](../../../../scripts/aset-bersama/hypoverum/README.md#latar-dan-benda-nyata) di fframes. Untuk pemeran, jangan memakai tokoh siap pakai dari koleksi Hypoverum sebagai pemeran Flofarana.

| Aset | Ciri gambar | Saat bergerak |
| --- | --- | --- |
| Manusia | Kepala putih hampir bulat, pipi sedikit asimetris, dagu pendek agak ke samping. Rambut mengikuti dahi. | Siluet rambut dan pakaian tetap mudah dikenali saat tokoh berbalik. Mata, alis, dan mulut mengikuti kepala. |
| Hewan | Hewan di lingkungan tampak nyata. Hewan yang menjadi tokoh digambar bertinta. Letak sendi, jumlah kaki, dan pola tubuh mengikuti foto spesies yang sama dari beberapa sudut. | Sayap berputar di pangkal, capit membuka di sendi, dan ekor mengikuti tubuh. |
| Benda | Bahan dan pantulannya nyata. Bentuk luar dan bagian yang menjelaskan fungsinya terlihat jelas. | Tutup berputar pada engsel. Jarum berputar pada poros. Isi wadah dapat bergerak sendiri. |
| Latar | Tanah, dinding, dan tumbuhan memakai bahan serta cahaya nyata. Fokus lensa dan kontras melunak di kejauhan. | Saat kamera bergeser ke samping, benda dekat bergeser lebih jauh di layar daripada latar. |

Kontur luar tokoh berwarna cokelat kehitaman. Tebal awalnya sekitar 3 sampai 4 persen dari lebar kepala manusia. Garis di dalam bentuk lebih tipis dan meruncing. Batas antara warna dasar, bagian terang, dan bayangan tampak tegas. Sisi yang menghadap jendela, lampu, atau api mendapat garis terang berwarna. Bayangan paling gelap berada di titik sentuh, misalnya di bawah telapak kaki.

### Ruang dan kedalaman

Satu gambar biasanya memuat tiga sampai lima lapisan, misalnya surat yang terpotong tepi layar, tokoh, meja, rak, dan dinding. Garis lantai dan rak menuju titik hilang yang sama. Garis itu mengarahkan mata penonton ke tokoh atau benda yang sedang dibahas.

[Modul `latar`](../../../../scripts/aset-bersama/hypoverum/README.md#latar-dan-benda-nyata) merender ruangan, alam, perabot, dan efek dengan kamera yang sama seperti pemeran. Siapkan hanya [benda yang diperlukan narasi](../../../../scripts/aset-bersama/hypoverum/README.md#siapkan-benda-sesuai-narasi). Kamera, api, air, dan asap tetap bergerak pada 30 fps saat pose tokoh ditahan. Tentukan batas gambar tubuh per bidikan. Setengah badan cukup jika potongannya di luar bingkai atau tertutup benda. Gambar sampai sepatu jika kaki terlihat, misalnya di kolong meja yang terbuka. Untuk benda yang dipegang, ikuti [cara memasang benda di tangan](../../../../scripts/aset-bersama/hypoverum/README.md#benda-di-tangan).

### Dari Blender ke fframes

Untuk proyek baru di Mac, [siapkan alat gambar](../../../../scripts/aset-bersama/hypoverum/README.md#siapkan-alat). Jalankan perintah berikut dari akar repositori.

```sh
just new video-saya --profil flofarana --backend skia-metal
```

Tambahkan pustaka berikut ke bagian `[dependencies]` di `projects/video-saya/Cargo.toml`.

```toml
hypoverum = { path = "../../scripts/aset-bersama/hypoverum", features = ["latar"] }
pustaka_bersama = { path = "../../scripts/aset-bersama/pustaka" }
```

Tambahkan juga `"3d"` dan `"wgpu"` pada `fframes`, serta `"metal-wgpu"` pada `fframes_skia_renderer`.

Siapkan [aset episode](../../../../scripts/aset-bersama/hypoverum/README.md#tambah-gambar-untuk-episode) di dalam proyek.

| Berkas | Isi |
| --- | --- |
| `gambar/tokoh_baru.py` | Kostum dan pose baru untuk Blender, termasuk titik dan sumbu gagang pada tiap genggaman. |
| `gambar/kain_baru.py` | Tekstur pakaian untuk badan, lengan, dan kaki. |
| `gambar/wajah_baru.py` | Ekspresi bertinta. Untuk mata yang bergerak, akhiran `:tanpa_mata` pada nama ekspresi mengosongkan tempat mata. |
| `gambar/benda_baru.py` | Gambar Skia untuk mata goyang dan tanda grafis. |
| `gambar/daftar.py` | [Daftar kain, kamera, pose, dan keluaran](../../../../scripts/aset-bersama/hypoverum/README.md#daftar-gambar). `AKTING` menghasilkan kepala polos untuk ekspresi bergerak. `WAJAH` menghasilkan ekspresi tetap. |

Sebelum membuat semua pose, bandingkan gambar wajah dari dekat dan gambar seluruh tubuh dengan acuan gaya. Periksa bentuk pipi, letak mata, dagu, garis luar, lipatan pakaian, dan bayangan pada ukuran tayang.

Setelah daftar gambar terisi, jalankan [tahap pembuatan gambar](../../../../scripts/aset-bersama/hypoverum/README.md#buat-gambar) dari akar repositori.

```sh
scripts/aset-bersama/hypoverum/alat/gambar.sh projects/video-saya semua
```

Blender merender tubuh dengan latar transparan. Tahap `wajah` menulis gambar ke `film/` dan patokan kepala serta kaki ke `src/daftar.rs`. Jika mata bergerak terpisah, cantumkan `mata_goyang` di `BENDA`. Tahap `benda` lalu membuat bidang putih, pupil, dan garis kelopak. Pusat serta jari-jari kedua mata tercatat di `src/daftar.rs`. Lihat [contoh kodenya](../../../../scripts/aset-bersama/hypoverum/README.md#pisahkan-mata) di README pustaka.

Jika proyek memakai templat fframes, [muat gambar di `film/`](../../../../scripts/aset-bersama/hypoverum/README.md#susun-adegan) sekali di `src/main.rs`. Gabungkan gambar dengan fon dan suara di `media/` melalui `CombinedMediaProvider`, lalu pakai gabungan itu sebagai `RenderOptions.media`. Deklarasikan `mod daftar;` di `src/lib.rs` untuk mengakses patokan tiap pose. Pilih `Kanvas::TEGAK` jika memakai kamera pustaka, dan pertahankan laju 30 fps.

Susun gambar dan teks lewat makro `svgr!`. Jangan menggambar ulang tubuh, tangan, atau wajah dengan bentuk SVG.

Jika jari perlu menutupi foto atau wajah, render tangan secara terpisah dengan kamera dan resolusi yang sama. Selaraskan lapisan tangan dengan patokan kaki pada kedua gambar karena tahap `wajah` memangkas tepi transparan tubuh. Lihat [contoh genggaman](contoh.md#genggaman-dan-ekspresi) untuk urutan lapisannya.

### Sambungan tubuh

| Bagian | Hal yang diperiksa |
| --- | --- |
| Bahu dan siku | Lengan baju menyatu dengan badan baju di bahu. Saat lengan menyilang, jaga jarak siku dari dada dan aktifkan `silang=True` agar peleburan terbatas di bahu. Pertahankan penampang sebelum dan sesudah siku. |
| Pergelangan dan jari | Temukan manset dan pangkal telapak di pergelangan. Satukan pangkal jari ke telapak. Pastikan posisi ibu jari dan arah ruas sesuai dengan sisi telapak yang terlihat. |
| Genggaman | Jika kedua tangan menggenggam satu gagang, hitung posisi pergelangan lewat fungsi `pegang` dari titik dan arah gagang. Proyeksikan pusat dan tepi benda serta letak telapak dengan kamera yang sama. Letakkan jari yang terdekat dengan kamera di depan benda. |
| Tumpuan | Tahan kaki tetap menapak sampai tokoh mengangkatnya. Pastikan telapak tidak bergeser atau menembus lantai saat lutut menekuk. |

Pada tekukan paling tajam, periksa model dari samping dan dari sudut kamera. Bandingkan frame sebelum, saat, dan sesudah kontak. Jalankan [uji sambungan di Blender](../../../../research/flofarana/sambungan.md) untuk memeriksa topologi 3D. Periksa siluet PNG dengan `just visual NAMA flofarana`. Pada gambar akhir, pastikan jari di depan gagang tetap menutupinya selama kontak.

## Foto asli

Gunakan foto bila penonton perlu melihat ciri asli objek atau mengenali tempat dan peristiwa tertentu. Untuk reaksi tokoh, gunakan ilustrasi.

1. Tentukan ciri yang harus tampak. Untuk membahas pola di sisi atas sayap kupu-kupu, misalnya, cari foto dengan sayap terbuka.
2. Periksa [koleksi bersama](../../../bersama/produksi.md#aset) lebih dahulu, lalu telusuri foto di internet dengan kata kunci nama ilmiah, lokasi, waktu, atau sudut pengambilan gambar.
3. Cocokkan keterangan foto dengan narasi dan periksa izin pakainya di halaman sumber. Simpan berkas asli di proyek serta catat judul, pembuat, tautan sumber, lisensi, perubahan, dan kredit.
4. Jika sumber atau izin pakai meragukan, cari foto lain. Jika tidak ada foto yang dapat diverifikasi, pakai model 3D atau ilustrasi sesuai [aturan label rekaan](../../../bersama/produksi.md#label-rekaan). Jangan memakai gambar sintetis sebagai bukti.

### Perpaduan foto dan ilustrasi

| Peran foto | Cara menyusun gambar |
| --- | --- |
| Latar | Arah cahaya, cakrawala, skala, dan bayangan tokoh mengikuti foto. Ilustrator memilih [cahaya tokoh](../../../../scripts/aset-bersama/hypoverum/README.md#daftar-gambar) yang paling dekat dengan foto, misalnya `senja` untuk sinar kuning dari samping. Jika tokoh lewat di belakang daun, daun menutupi bagian tubuh yang melintas. Detail di belakang tokoh bisa diredupkan. |
| Bukti | Bentuk, warna, ukuran relatif, dan isi dokumen tetap terlihat. Mata kartun dan efek komedi tidak menutupi detail yang sedang dibahas. Jika foto hanya menunjukkan contoh sejenis, keterangannya menyebut batas itu. |
| Peralihan | Satu patokan, misalnya bintik pada sayap, berada di posisi, arah, dan ukuran yang sama pada ilustrasi dan foto. Panah muncul setelah bintik terlihat. |
| Penjelasan | Ujung panah berhenti di tepi detail. Untuk menjelaskan mekanisme kunci, foto lubang kunci bisa beralih ke penampang 3D berbahan nyata saat anak kunci berputar. |
| Perbandingan | Setiap foto dari peristiwa berbeda memiliki keterangan sendiri. Untuk membandingkan ukuran sebenarnya, penyunting menyertakan skala dan satuannya. |

## Gerak patah-patah

Tahan satu pose, lalu ganti dengan pose yang siluetnya berbeda. Pertahankan laju 30 fps. Saat tubuh diam, biarkan kamera mendekat, tetes air jatuh, atau jejak aroma naik dengan waktu masing-masing.

### Waktu aksi

Tandai kata yang mendapat tekanan, lalu tentukan frame kontak. Hitung mundur dari sana untuk menempatkan ancang-ancang. Dalam contoh ini, pengait kotak berbunyi pada F90.

| Frame | Yang terlihat |
| --- | --- |
| F78 sampai F83 | Pupil beralih ke pengait. Tangan masih di atas tutup. |
| F84 sampai F85 | Tangan menekan ujung tutup. Engsel tetap di tempat. |
| F86 sampai F87 | Tutup turun separuh jalan. Telapak mengikuti tepinya. |
| F88 sampai F89 | Masih ada celah antara tutup dan pengait. |
| F90 | Tutup menyentuh pengait. Terdengar satu klik. |
| F91 sampai F98 | Kedua tangan diam di atas kotak yang tertutup. |
| Mulai F99 | Pengait bergerak dari dalam. Mata tokoh menyusul. |

Dalam [contoh ayunan durian](contoh.md#gerak-yang-dapat-dipakai-ulang), empat pose pertama bertahan dua frame per pose dan pose kelima bertahan empat frame (12 frame atau 0,4 detik per putaran). Mulai hitungan pada frame pertama ayunan, termasuk bila nomornya ganjil.

Untuk kejutan, ubah gambar dalam satu frame. Jika lintasan perlu terlihat jelas, ubah posisi benda setiap frame. Saat kecepatan asli menjadi bukti, pertahankan waktu rekaman. Tempatkan kontak tepat pada frame yang ditentukan meskipun jatuh di tengah pose yang ditahan.

### Mata goyang

Gunakan mata goyang untuk mengarahkan perhatian ke sasaran. Kelompokkan mata, alis, dan mulut agar mengikuti pusat, ukuran, dan kemiringan kepala.

| Bagian | Gerak dan bentuk |
| --- | --- |
| Mata terbuka | Kontur tinta mengelilingi bidang putih. Beri bayangan tipis di tepi bawah dan titik kilau pada pupil gelap. Gunakan diameter awal pupil sekitar 55 persen dari diameter mata. |
| Tatapan | Arahkan kedua pupil ke sasaran yang sama. Saat kepala atau sasaran berhenti mendadak, biarkan pupil melewati sasaran sedikit lalu kembali sekali tanpa keluar bidang putih. |
| Kedipan | Gunakan tujuh frame dengan tinggi bukaan berturut-turut 100, 70, 38, 0, 38, 70, dan 100 persen. Pertahankan lebar mata. Ganti bidang putih dan pupil dengan garis kelopak saat bukaan nol. |
| Sudut dan kedalaman | Pada tampak samping, gambar hanya mata di sisi yang menghadap kamera. Pertahankan tangan atau tetes air di depan mata saat tokoh berkedip. |
| Reaksi | Gerakkan benda lebih dahulu, susulkan tatapan, lalu naikkan satu alis atau hentikan tangan. |

Jika narasi membahas mata hewan, ikuti anatomi spesiesnya. Ikuti [aturan topik sensitif](../../../bersama/produksi.md#topik-sensitif-dan-korban) saat membahas penderitaan atau korban.

### Kamera dan potongan

Gunakan potongan langsung sebagai pilihan awal. Jika letak detail belum jelas, ikuti tangan atau penunjuk lalu dekatkan kamera selama 6 sampai 10 frame. Mundurkan kamera sampai kedua objek terlihat untuk perbandingan ukuran atau jarak. Untuk mengungkap sebab di belakang tokoh, mundurkan kamera selama 45 sampai 60 frame dengan tokoh mengecil 18 sampai 30 persen per detik.

Saat sudut berganti, lanjutkan gerak dari posisi terakhir dan gunakan bagian yang tetap sebagai patokan. Hentikan kamera dan kembalikan ketajaman gambar sebelum penonton perlu membaca, membandingkan, atau melihat kontak.

## Caption dan label

### Gaya caption

Posisi dan ukuran berikut memakai [kanvas tegak](../../../bersama/produksi.md#istilah-dan-satuan). Pilihan awalnya teks putih bergaris tepi. Jika pengguna atau seri menetapkan kotak hitam, pakai gaya itu sepanjang video. Salin berkas fon dari `projects/aset-bersama/fonts/` ke `media/`.

| Pengaturan | Garis tepi | Kotak hitam |
| --- | --- | --- |
| Fon | `Inter-Bold.ttf` (bobot 700) atau `Inter-ExtraBold.ttf` (bobot 800), 66 px | `Inter-Bold.ttf` (bobot 700), 54 px |
| Titik tengah | x = 540 | x = 540 |
| Garis dasar | y = 1396 | y = 1367 |
| Latar huruf | Garis hitam setebal 10 px dengan sudut bulat | Kotak setinggi 84 px dengan ruang 18 px di kiri dan kanan |
| Jika teks menutupi aksi | y = 1565 | y = 1467 atau 1550 |

Samakan `font-family` dengan metadata berkas fon. Jika posisi teks bergeser, pertahankan posisi baru selama satu kelompok frasa. Jaga caption tetap tajam dan diam saat kamera bergerak.

### Pergantian caption

Gunakan dua atau tiga kata per baris. Jika satu kata membawa penekanan, tampilkan sendiri. Gunakan huruf kecil kecuali awal kalimat, nama, dan singkatan. Jika ucapan melewati potongan gambar, pertahankan caption sampai frasa selesai. Hilangkan caption yang seluruh isinya sudah tampil pada label atau balon ucapan. Jangan memberi caption untuk tawa tanpa ucapan.

Sebelum waktu kata tersedia, gunakan [perkiraan durasi](../../../../research/flofarana/pengukuran.md#narasi-dan-caption) 0,5 detik untuk satu kata, 0,8 detik untuk dua kata, atau 1,1 detik untuk tiga kata. Pecah frasa yang lebih panjang pada batas makna. Ikuti [rekaman dan batas lebar teks](../../../bersama/produksi.md#caption) untuk waktu akhir.

### Label, angka, dan penunjuk

Gunakan huruf kapital putih `Inter-ExtraBold.ttf` berbobot 800 di atas bidang merah `#FC0000` dengan jarak antarhuruf berkurang 1 px dan tinggi huruf kapital sekitar 40 sampai 46 persen dari tinggi bidang. Samakan tinggi bidang untuk dua label berdampingan. Gerakkan label mengikuti benda tempat ia melekat.

Gunakan panah melengkung untuk menunjuk satu detail, garis putus-putus untuk lintasan, dan panah lurus merah untuk arah gaya. Bentuk silang merah selama 10 sampai 18 frame hingga selesai saat kata penolakan terdengar. Tahan nilai akhir dan satuannya selama satu detik setelah angka berhenti berubah.

## Suara

Gunakan [Profil::Flofarana](../../../../scripts/aset-bersama/audio/README.md#campuran-episode) pada 30 fps. Ikuti [panduan audio bersama](../../../bersama/audio.md) sejak menyunting narasi dan selaraskan [waktu aksen](../../../bersama/produksi.md#suara) dengan kejadian di layar. Gunakan target [−14 LUFS terintegrasi](../../../../skills/fframes-video/references/audio.md#check-the-mix) jika proyek atau platform tidak menetapkan target lain.

| Kejadian | Bunyi |
| --- | --- |
| Satu ayunan terdiri atas beberapa pose. | Arahkan puncak satu bunyi sapuan saat gerak paling cepat. |
| Benda bergesekan dengan permukaan. | Hentikan gesekan tepat saat benda terangkat. |
| Beberapa benda muncul berurutan. | Beri satu aksen per kelompok untuk membedakan urutan. |
| Tokoh menyadari sesuatu. | Redakan musik selama jeda. Biarkan kedipan berjalan tanpa bunyi. |
| Narator membandingkan bunyi dua bahan. | Samakan kenyaringan kedua contoh kecuali selisihnya menjadi bukti. |

Sesuaikan irama bunyi dengan pergantian pose dan reaksi tokoh. Kecilkan efek pendukung jika ketukan atau gesekan menjadi petunjuk bahan benda. Jalankan `just audio NAMA flofarana` untuk mengecek letupan narasi, gesekan tersisa setelah benda terangkat, atau ketukan yang menutupi kata.

## Pemeriksaan hasil

Terapkan [ukuran berkas dan setelan enkode](../../../bersama/produksi.md#ekspor) sambil mempertahankan ukuran kanvas. Jalankan [pemeriksaan akhir](../../../bersama/produksi.md#pemeriksaan-akhir) pada berkas ekspor. Tinjau butir berikut pada ukuran tayang.

- [ ] Tanpa suara, penyebab kejadian, arah tatapan, dan reaksi tokoh terbaca jelas.
- [ ] Tokoh tetap dikenali saat ukuran atau sudut gambar berganti.
- [ ] Tumpuan, engsel, dan genggaman tidak bergeser saat pose berganti; pupil mengikuti kepala dan hilang saat kelopak tertutup.
- [ ] Saat pose ditahan, kamera, tetesan, asap, dan rekaman asli tetap bergerak sesuai waktunya.
- [ ] Ciri hewan dan benda sesuai sumber; saat beralih ke foto, patokan yang sama langsung terlihat.
- [ ] Semua unsur selain tokoh tampak nyata, dan tubuh tokoh utuh di setiap celah perabot.
- [ ] Sisi terang tokoh menghadap sumber cahaya di latar atau foto; garis lantai dan dinding bertemu di titik hilang yang sama.
- [ ] Foto, ilustrasi, dan rekonstruksi mudah dibedakan; catatan proyek memuat sumber, lisensi, dan kredit foto.
- [ ] Pergantian pose dalam satu ayunan tidak memicu bunyi sapuan tambahan.
