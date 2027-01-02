# Aset profil dan aset bersama

## Pilih koleksi

1. Buka `projects/aset-bersama/katalog.html`. Pilih nama profil pada filter **Koleksi**.
2. Untuk bahan lintas profil, pilih **Bersama**. Gunakan peta dasar, ikon, model umum, tekstur dan bunyi sesuai cerita.
3. Periksa **Mutu teknis** dan **Status** secara terpisah. Hasil uji teknis tidak menentukan izin penggunaan. Cocokkan gaya, skala dan ketajaman pada ukuran tayang.
4. Untuk mencari ID, jalankan `just aset cari --profil flofarana`. Ganti nama profil atau gunakan `bersama`.
5. Untuk membuka berkas khusus, gunakan tautan di `projects/aset-profil/<profil>/`. Salin berkas ke episode sebelum menyuntingnya. Perubahan langsung melalui tautan mengubah sumber.

| Koleksi | Bahan khusus |
|---|---|
| Flofarana | Inter Bold dan ExtraBold, efek mata dan pantulan, musik ringan. Buat pemeran baru untuk setiap episode. |
| Geoverum | Inter SemiBold, karakter bendera, efek kartografi dan musik ekspedisi. |
| Hypoverum | Montserrat Black, lembar raut, kostum, latar, properti dan pose bertinta. |
| Inverium | Rock Salt, Permanent Marker, model dasar MakeHuman, efek halaman dan musik reflektif. |

## Lokasi sumber

| Kebutuhan | Tempat |
|---|---|
| Musik, efek suara, gambar, ikon, fon, peta, dan model | `projects/aset-bersama/katalog.html`. Jika koleksi belum ada, ikuti [petunjuk pemulihan](../../scripts/aset-bersama/README.md). |
| Model 3D, tokoh dan gerakannya, bahan, cahaya, cuaca, dan alat bunyi | [Pustaka bersama](../../scripts/aset-bersama/pustaka/README.md) |
| Model Blender dan tinta Skia untuk Flofarana dan Hypoverum | [Alat gambar untuk episode baru](../../scripts/aset-bersama/hypoverum/README.md#tambah-gambar-untuk-episode) dan [pengaturan kamera](../../scripts/aset-bersama/hypoverum/README.md#daftar-gambar) |
| Lisensi dan kredit | [Daftar sumber](../../scripts/aset-bersama/credits.md) dan `projects/aset-bersama/licenses/` |

1. Cari di koleksi dan pustaka sebelum membuat atau mengunduh aset baru.
2. Periksa lisensi setiap aset sebelum memakainya.
3. Salin hanya berkas yang dipakai ke folder proyek. Model, tekstur, dan panorama yang dimuat lewat [pustaka bersama](../../scripts/aset-bersama/pustaka/README.md#model-dari-berkas) dibaca langsung dari koleksi. Untuk aset dengan ID, ikuti langkah di bawah.
4. Sesuaikan warna, ukuran, dan bagian model dengan cerita episode.
5. Jika kamera mengitari objek, periksa sisi samping dan belakangnya sebelum memilih model.
6. Jika aset baru dapat dipakai di episode lain, usulkan penambahannya ke koleksi atau pustaka.

## Proyek mandiri

Setiap episode memiliki adegan, tokoh, tekstur, musik, dan susunan bunyi yang dirancang dari narasinya sendiri.

1. Untuk episode baru, jalankan `just new NAMA --profil PROFIL`. Jangan menggandakan folder episode lain.
2. Ambil alat dari pustaka dan aset dari koleksi. Baca episode lain hanya untuk memahami cara kerjanya.
3. Jika alat di episode lain dibutuhkan lagi, pindahkan dulu ke pustaka. Panggil modulnya dari episode baru.
4. Pilih bunyi dan musik dari daftar adegan, bukan dari isi folder `media/` episode lain.
5. Jalankan `just mandiri NAMA` setelah aset awal terkumpul dan sebelum render akhir. Ganti atau tulis ulang setiap berkas yang dilaporkan.
6. Jika berkas yang sama memang diperlukan, tulis alasannya di `mandiri.json` pada folder proyek. Gunakan path berkas sebagai kunci, misalnya `{"media/logo.png": "Logo kanal."}`. Untuk susunan bunyi yang mirip, gunakan kunci `bunyi:NAMA-PROYEK`.

Pemeriksa membandingkan isi berkas yang sama persis dan baris kode yang sama. Bandingkan sendiri gambar atau bunyi yang sudah diedit, dipotong, atau dienkode ulang.

## Memilih dan mencatat aset

1. Buka katalog luring atau jalankan `just aset cari petikan` dari akar repositori. Periksa pratinjau dan halaman sumber masing-masing aset.
2. Pilih aset orisinal atau aset dengan izin bebas yang sesuai penggunaan. Periksa atribusi, izin perubahan dan penggunaan komersial. Periksa merek, wajah orang, serta materi pihak lain secara terpisah. Jika asal atau izinnya tidak dapat dibuktikan, cari pengganti.
3. Untuk aset berstatus **Siap**, salin ID dari katalog. Jalankan `just aset pakai nama-video musik-jejak-utuh properti-kaca-pembesar`. Tambahkan `--folder film` jika proyek membaca media saat dijalankan. Catat perubahan lewat `--perubahan` pada saat memilih aset.
4. Untuk aset lama tanpa ID, periksa catatan lisensi kelompok dan halaman sumber. Salin berkas secara manual bila izinnya jelas. Catat sumber dan perubahan di README episode. Status **Tinjau** memerlukan pemeriksaan terpisah.
5. Jalankan `just aset kredit nama-video`. Cocokkan draf dengan aset yang benar-benar muncul di hasil akhir. Lengkapi perubahan, sumber narasi dan bahan di luar daftar sebelum publikasi.

## Perawatan

- Gunakan [alat koleksi](../../scripts/aset-bersama/README.md) untuk menambah aset. Periksa izin sebelum mengimpor. Keterangan lisensi yang diisi sendiri tetap perlu bukti.
- Simpan catatan asal pada satu sumber per aset. Setelah mengubah aset, jalankan [audit koleksi](../../scripts/aset-bersama/README.md#pemeliharaan). Bangun ulang katalog dengan `just aset katalog`. Perbarui tautan dengan `just aset profil`.
- Jalankan `just aset cek --ketat`. Buat cadangan sesudah perubahan dan uji pemulihannya di folder kosong. Cadangkan episode dan `PROJECTS.md` secara terpisah.
