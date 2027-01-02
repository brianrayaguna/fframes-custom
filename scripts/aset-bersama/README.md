# Aset bersama dan aset profil

Buka `projects/aset-bersama/katalog.html` untuk melihat koleksi tanpa server. Pilih **Bersama**, **Flofarana**, **Geoverum**, **Hypoverum** atau **Inverium** pada filter **Koleksi**. Panduan [aset](../../.agents/bersama/aset.md) dan [suara](../../.agents/bersama/audio.md) menjelaskan cara memilih dan menempatkan bahan. Lihat [musik dan efek](audio/README.md) serta [properti CC0](visual/README.md) untuk membuat ulang paket masing-masing.

## Folder profil

Simpan sumber di `projects/aset-bersama/`. Jalankan `just aset profil` untuk membuat atau memperbarui tautan relatif di `projects/aset-profil/<profil>/`. Folder ini berisi pilihan khusus. Peta dasar, ikon, tekstur dan bahan umum tersedia di koleksi bersama. Salin berkas ke episode sebelum menyuntingnya.

Gunakan `just aset cari --profil geoverum` untuk melihat ID khusus Geoverum. Tambahkan kata pencarian jika perlu. Gunakan `--profil bersama` untuk mencari ID lintas profil. Katalog juga memuat bahan tanpa ID. Ikon yang identik tampil sekali. Cari dengan salah satu namanya.

Untuk mengelompokkan audio saat impor, sertakan satu nama profil dalam huruf kecil, misalnya `--tag flofarana`. Beberapa tag profil menandai bahan bersama. [Aturan pilihan](katalog/profil.py) juga mengenali fon, gambar, dan efek khas. Lihat [isi masing-masing koleksi](../../.agents/bersama/aset.md#pilih-koleksi).

## Gunakan dalam episode

Jalankan dari akar repositori. Perintah berikut memerlukan Python 3.11 atau lebih baru serta FFmpeg dengan ffprobe. Pilih nama proyek yang belum ada.

```sh
just new nama-video --format portrait --fps 30 --backend skia-metal
just aset cari petikan
just aset pakai nama-video musik-jejak-utuh sfx-baru-cangkir properti-kaca-pembesar
just aset kredit nama-video
```

- `just new` memanggil generator standar lalu menyiapkan `media/` untuk aset yang disematkan, `film/` untuk media yang dibaca saat dijalankan, `gambar/`, `suara/`, `sumber/`, `tinjauan/`, `output/` dan daftar `aset.json`. Gunakan `just aset siapkan nama-video` untuk menambah folder yang belum ada di proyek lama.
- `pakai` menyalin berkas ke `media/` dan menyimpan ID, asal, izin, kredit dan SHA-256 dalam `aset.json` episode. Jika tersedia, kolom `accent` memuat waktu aksen dalam detik sejak awal berkas sumber. Pilih `--folder film` jika proyek membaca folder ini. Tambahkan `--perubahan "Dipotong dan disesuaikan volumenya"` untuk menjelaskan perubahan yang dilakukan. Perintah ini memperbarui katalog. Atur pemakaian, waktu, dan volume di kode episode.
- `kredit` memeriksa salinan dan menulis draf ke terminal. Cocokkan dengan hasil akhir sebelum publikasi. Tambahkan sendiri kredit narasi, gambar dan bahan yang tidak masuk daftar. Teks kredit CC0 bersifat opsional. Lagu lama Scott Buckley memerlukan atribusi sesuai [ketentuan pencipta](https://www.scottbuckley.com.au/library/using-this-music/).
- Katalog menandai proyek dengan salinan yang cocok tepat di `media/` atau `film/`, termasuk file yang berganti nama. Kecocokan ini tidak membuktikan pemakaian dalam ekspor akhir. Cuplikan yang ditranskode memiliki checksum berbeda.

## Tambah audio

Periksa izin di halaman pembuat untuk setiap bahan. Terima karya sendiri dengan asal jelas, [CC0](https://creativecommons.org/publicdomain/zero/1.0/) atau [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) dengan kredit lengkap. Periksa hak merek dan izin orang yang terdengar atau terlihat. Jangan masukkan berkas tanpa bukti sumber, termasuk bahan berlabel gratis tanpa syarat tertulis. Simpan bukti izin, misalnya di `licenses/bukti/`. Alat hanya memeriksa kelengkapan data dan isi berkas. Alat tidak menetapkan kepemilikan.

Untuk rekaman sendiri, ganti nama berkas dan catatan asal pada contoh berikut.

```sh
just aset tambah /lokasi/ketukan.wav --id ketuk-jati-01 --jenis sfx \
  --guna "Ketukan ringan pada pintu" --tag kayu --tag pintu --aksen 0.035 \
  --lisensi Orisinal --sumber "Rekaman sendiri, pintu ruang kerja"
```

Pilih `music`, `sfx` atau `ambience`. Terima MP3 atau WAV PCM 16/24 bit 48 kHz mono/stereo. Gunakan `--bpm` untuk tempo, `--aksen` dalam detik, dan `--loop` setelah mendengarkan sambungan. Untuk bahan eksternal, gunakan `--lisensi "CC0 1.0"` atau `--lisensi "CC BY 4.0"`, URL HTTPS halaman karya untuk `--sumber`, serta `--kredit` untuk atribusi. Simpan berkas sumber di luar folder audio sebelum impor. ID atau isi yang sama akan ditolak.

## Pemeliharaan

| Kebutuhan | Perintah atau lokasi |
|---|---|
| Cari dan pratinjau | `katalog.html` di dalam koleksi. Saring menurut koleksi, mutu teknis, kategori, izin, status, BPM dan durasi. |
| Bangun ulang katalog dan tautan profil setelah audit | `just aset katalog`, lalu `just aset profil` |
| Periksa audio dan properti terdaftar | `just aset cek --ketat` |
| Periksa format seluruh koleksi dan bangun inventaris | `(cd projects/aset-bersama && .venv/bin/python ../../scripts/aset-bersama/audit.py)` |
| Uji alat dalam folder sementara | `projects/aset-bersama/.venv/bin/python -m unittest discover -s scripts/aset-bersama/tests` |
| Bantuan | `just aset --help` atau `just aset tambah --help` |

**Siap** berarti informasi sumber dan checksum tersedia dan cocok. **Tinjau** memerlukan pemeriksaan manual. Foto, video, model, peta, font, bendera, ikon dan visual lama di luar paket properti tetap mengikuti [daftar kredit](credits.md). Pemeriksaan ketat mencakup audio dan PNG dalam `ready/properti/`. Audit berkas yang lebih luas memeriksa integritas teknis.

Lihat `licenses/inventory.csv` untuk ukuran, SHA-256, profil, sumber dan hasil uji. Setelah mengubah aset, jalankan audit sebelum membangun katalog. **Belum diuji** juga muncul bila ukuran atau waktu perubahan berbeda dari inventaris. Lakukan pemeriksaan visual dan dengarkan suara di dalam adegan.

- Periksa ulang PNG kosong atau selebar kurang dari 1.024 piksel di `ready/`. Untuk properti Bioicons, periksa sisi terpanjang terhadap ukuran ekspor 1.536 piksel. Buat ulang gambar dari sumber vektor.
- Periksa berkas audio yang hening seluruhnya atau memiliki puncak sampel mencapai 0 dBFS sesudah dekode. Ukur puncak sejati pada campuran episode.
- Untuk GLB, periksa struktur, rentang buffer dan geometri. Klip di `models/gerak/` memerlukan saluran animasi. Periksa pose dan bahan dari kamera adegan.

Simpan informasi per berkas di satu tempat sesuai asalnya.

- [sources.json](sources.json) mengunci sumber unduhan. [metadata/audio.json](metadata/audio.json) mencatat sintesis lama, Selat, dan rekaman yang diolah.
- Generator paket mengelola `licenses/packs/` di koleksi. Impor tambahan masuk ke `impor.json`. Daftar berkas yang perlu dicadangkan mencakup media, bukti, dan data ini.
- [catalog.py](catalog.py) menghasilkan katalog, `licenses/aset.json` dan `licenses/audio.md`. Jangan mengedit hasil turunan. Folder `audio/tambahan/` tetap dipertahankan supaya referensi lama dapat digunakan. Kategori tampilan mengikuti metadata.
- Skrip `tools/catalog.py` dan `tools/audit.py` pada koleksi lama di Mac meneruskan perintah ke kode di repositori. Pakai perintah dari akar repo untuk instalasi baru.

## Cadangkan dan pulihkan

Gunakan nama cadangan baru pada setiap pengambilan. Tempatkan cadangan penting pada media lain. Contoh berikut membuat salinan lokal dan menguji pemulihannya.

```sh
just aset cadangkan projects/_cadangan/aset-baru
just aset periksa-cadangan projects/_cadangan/aset-baru --bandingkan
just aset pulihkan projects/_cadangan/aset-baru projects/_uji-pulih
just aset --root projects/_uji-pulih cek --ketat
```

Cadangan berisi `isi/` dan `manifest.json`. SHA-256 diperiksa saat menyalin dan memulihkan. `periksa-cadangan` memeriksa keutuhan salinan. Tambahkan `--bandingkan` untuk mendeteksi berkas yang telah berubah, bertambah, atau hilang sejak pencadangan. Gunakan tujuan kosong di luar sumber. Perintah `scripts/aset-bersama/restore.sh --cadangan LOKASI TUJUAN` memakai mekanisme yang sama.

Setelah memulihkan koleksi utama, jalankan `just aset profil` untuk membuat ulang tautan. Cadangan meliputi koleksi bersama, catatan lisensi, impor lokal, sumber Selat, dan arsip sumber pilihan. Lingkungan Python, cache lain, hasil kompilasi dan dependensi perlu dibuat ulang. Simpan kode repositori, proyek setiap episode dan `PROJECTS.md` secara terpisah. Untuk menyiapkan ulang lingkungan setelah pemulihan, jalankan dari akar repositori.

```sh
uv venv --python 3.12 projects/aset-bersama/.venv
uv pip install --python projects/aset-bersama/.venv/bin/python -r scripts/aset-bersama/requirements.txt
```

## Instalasi dari sumber

Siapkan Bash, curl, uv, Rust (rustc), Cairo, FFmpeg dan ImageMagick 7. Skrip memakai Python 3.12 dan [versi pustaka yang dikunci](requirements.txt). Sediakan sekitar 9 GB ruang kosong untuk koleksi dan lingkungan kerja. Unduhan sumber berjumlah sekitar 6,12 GB, termasuk arsip GEBCO 2026 sekitar 4,25 GB. Arsip ini tetap terkompresi.

Jalankan dari akar repositori.

```sh
scripts/aset-bersama/restore.sh
```

Skrip membangun koleksi di `projects/aset-bersama/`. Buka `katalog.html` di folder tersebut untuk mencari aset. Salin PNG dari `ready/`, TTF statis dari `fonts/`, dan suara dari `audio/` sesuai kebutuhan episode. Cari audio menurut kegunaan seperti "sejarah", "pesisir" atau "data". Buka `licenses/audio.md` untuk menyalin kredit lagu. Tinjau `licenses/README.md` sebelum publikasi. Folder lokal ini juga berisi `licenses/inventory.csv` dengan ukuran dan SHA-256 setiap berkas hasil audit.

Untuk memakai salinan cache lengkap tanpa mengambil ulang aset, berikan folder keluaran baru lalu lokasi koleksi lama. Pertahankan folder tersembunyi `.cache/` di dalam koleksi sumber. uv tetap memerlukan akses ke Python dan pustaka, baik dari cache uv maupun dari jaringan.

```sh
scripts/aset-bersama/restore.sh projects/aset-uji projects/aset-bersama
```

Tujuan harus kosong saat pertama kali dipakai. Bila proses terhenti, ulangi perintah yang sama. Penanda `.aset-incomplete` mengizinkan proses melanjutkan pemulihan di folder itu. Koleksi yang sudah selesai tetap utuh bila perintah dijalankan kembali.

## Pustaka model

[Pustaka bersama](pustaka/README.md) berisi model 3D, bahan, awan, dan alat bunyi dalam kode Rust. Alat tekstur, tokoh, dan model dari berkas memerlukan koleksi.

Instalasi dari sumber membuat paket orisinal dan mengambil properti CC0. Dengan cache lokal lengkap, skrip juga memeriksa dan menyalin 34 WAV yang tersimpan lokal, termasuk musik Selat dan studio netral. Properti dipulihkan dari `licenses/properti/` bila cache memuat sumbernya. Gunakan cadangan untuk mendapatkan seluruh model, langit, tekstur Poly Haven, gambar Hypoverum, impor pribadi dan bahan yang hanya ada di Mac.

[Pustaka Hypoverum](hypoverum/README.md) memuat kostum, pose, raut, latar dan benda bertinta. [Contoh dua tokoh](hypoverum/README.md#coba-dua-tokoh) menghasilkan lembar raut bergerak dan ekspresi tetap. Di katalog lokal, kategori Hypoverum memuat kedua lembar dan [empat tubuh siap pakai](hypoverum/README.md#pakai-gambar-dari-koleksi). Gunakan Montserrat Black untuk caption dan lembar ekspresi. Untuk nama tempat, tanggal dan lembaga, gunakan Source Serif 4 Bold.

### Masukkan gambar Hypoverum ke katalog

Katalog Hypoverum memuat PNG di folder `hypoverum/` dan `hypoverum/film/`, termasuk lembar kostum, ruang dan benda jika tersedia. Simpan gambar lain di proyek masing-masing.

Jika koleksi belum memuat gambar Hypoverum, jalankan [contoh dua tokoh](hypoverum/README.md#coba-dua-tokoh) di proyek baru. Dari akar repositori, salin hasilnya bersama patokan yang sesuai. Bangun ulang katalog dari akar repositori.

```sh
proyek=projects/loket
koleksi=projects/aset-bersama/hypoverum
mkdir -p "$koleksi/film"
cp "$proyek"/film/{kurir,atasan,teguran,gugup}.png "$koleksi/film/"
cp "$proyek/src/daftar.rs" "$koleksi/"
cp "$proyek/gambar/raut/45.png" "$koleksi/raut.png"
cp "$proyek/gambar/ekspresi.png" "$koleksi/"
(cd projects/aset-bersama && .venv/bin/python ../../scripts/aset-bersama/audit.py)
just aset katalog
just aset profil
```

## Pemeriksaan

[Manifest](sources.json) mengunci alamat, ukuran dan SHA-256 untuk 94 unduhan termasuk teks lisensi. [Metadata regional](metadata/) mengidentifikasi citra dan batas yang dipilih. Untuk menguji sumber yang ada tanpa membangun ulang koleksi, jalankan dari akar repositori.

```sh
cd projects/aset-bersama
.venv/bin/python ../../scripts/aset-bersama/fetch.py --check
```

Jika unduhan berubah, skrip berhenti sebelum mengekstrak berkas. Gunakan salinan sumber yang cocok atau periksa perubahan dan lisensi penerbit sebelum memperbarui manifest. Jika berkas yang sudah ada rusak, pindahkan berkas itu dari folder pemulihan yang belum selesai lalu jalankan pemulihan lagi.

[Audit](audit.py) memeriksa isi arsip, format font, pemuatan gambar dan data geospasial, XML pada SVG, serta format dan dekode audio. [Generator ilustrasi](art.py) dan [sintesis bunyi](sound.rs) menghasilkan aset lokal. Hash berkas hasil olahan dapat berbeda antarversi pustaka sistem. Video referensi, proyek produksi dan ekspor demo tetap lokal.

## Cakupan

- Blue Marble Agustus 2004 dan Natural Earth mencakup dunia. Label 10m dari Natural Earth berarti skala satu banding sepuluh juta.
- Citra Sentinel-2, relief Skadi dan foto udara merupakan contoh untuk sebagian Bali. Periksa lisensi per citra untuk lokasi baru.
- Batas provinsi Indonesia dari geoBoundaries berasal dari 2017. Periksa sumber terbaru sebelum menggambarkan kondisi sekarang.
- Kredit dan perubahan yang perlu dijelaskan untuk tiap sumber tercantum di [panduan atribusi](credits.md). Berkas lisensi lokal tersedia setelah pemulihan.
