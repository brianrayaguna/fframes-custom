# Pulihkan koleksi aset bersama

Koleksi ini dipakai oleh semua profil video. Cara memakainya ada di [aturan produksi bersama](../../.agents/bersama/produksi.md#aset). Jalankan pemulihan bila memerlukan peta, font, bendera, ikon, karakter, ilustrasi, tekstur, musik, atau efek suara.

## Instalasi

Siapkan Bash, curl, uv, Rust (rustc), Cairo, FFmpeg dan ImageMagick 7. Skrip memakai Python 3.12 dan [versi pustaka yang dikunci](requirements.txt). Sediakan sekitar 8 GB ruang kosong untuk koleksi dan lingkungan kerja. Unduhan sumber berjumlah 6,11 GB, termasuk arsip GEBCO 2026 sekitar 4,25 GB. Arsip ini tetap terkompresi.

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

Skrip pemulihan tidak mengunduh `models/`, `langit/`, `textures/polyhaven/`, `audio/tambahan/`, dan musik Selat. Cadangkan folder `projects/aset-bersama/` agar bahan itu tidak hilang.

[Pustaka Hypoverum](hypoverum/README.md) memuat kostum, pose, raut, latar dan benda bertinta. [Contoh dua tokoh](hypoverum/README.md#coba-dua-tokoh) menghasilkan lembar raut bergerak dan ekspresi tetap. Di katalog lokal, kategori Hypoverum memuat kedua lembar dan [empat tubuh siap pakai](hypoverum/README.md#pakai-gambar-dari-koleksi). Gunakan Montserrat Black untuk caption dan lembar ekspresi. Untuk nama tempat, tanggal dan lembaga, gunakan Source Serif 4 Bold.

### Masukkan gambar Hypoverum ke katalog

Katalog Hypoverum menampilkan dua lembar ekspresi dan empat pose di bawah ini. Simpan gambar lain di proyek masing-masing.

Jika koleksi belum memuat gambar Hypoverum, jalankan [contoh dua tokoh](hypoverum/README.md#coba-dua-tokoh) di proyek baru. Dari akar repositori, salin hasilnya bersama patokan yang sesuai. Jalankan pembuat katalog dari folder koleksi.

```sh
proyek=projects/loket
koleksi=projects/aset-bersama/hypoverum
mkdir -p "$koleksi/film"
cp "$proyek"/film/{kurir,atasan,teguran,gugup}.png "$koleksi/film/"
cp "$proyek/src/daftar.rs" "$koleksi/"
cp "$proyek/gambar/raut/45.png" "$koleksi/raut.png"
cp "$proyek/gambar/ekspresi.png" "$koleksi/"
(cd projects/aset-bersama && python3 ../../scripts/aset-bersama/catalog.py)
```

## Pemeriksaan

[Manifest](sources.json) mengunci alamat, ukuran dan SHA-256 untuk 79 unduhan termasuk teks lisensi. [Metadata regional](metadata/) mengidentifikasi citra dan batas yang dipilih. Untuk menguji sumber yang ada tanpa membangun ulang koleksi, jalankan dari akar repositori.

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
