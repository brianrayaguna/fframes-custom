# Gaya gambar dan tulisan

## Siapkan alat

Tambahkan `inverium = { path = "../../scripts/aset-bersama/inverium" }` ke bagian `[dependencies]` proyek. Gunakan Skia untuk shader. Dari akar repositori, buat tekstur dengan bilangan benih khusus episode. Simpan benih di catatan proyek.

```sh
projects/aset-bersama/.venv/bin/python scripts/aset-bersama/inverium/kuas/derau.py projects/NAMA/media --benih 397
```

Ganti 397 untuk setiap episode. Pastikan penyedia media memuat `derau.png`. Jika berkas hilang, `Kuas::rembes` langsung menampilkan isi dan `Kuas::penyatu` tidak memberi efek. Buat tekstur sekali sebelum kompilasi. Simpan pose dan latar terpisah. Pakai `INVERIUM_OUT` untuk memilih folder keluaran [kuas.py](../../../../scripts/aset-bersama/inverium/kuas/kuas.py).

Lihat hasil yang dituju pada [pasar pelabuhan](../../../../scripts/aset-bersama/inverium/contoh/pelabuhan.py) serta [malam, tinta dan reaksi](../../../../scripts/aset-bersama/inverium/contoh/adegan_lain.py). [Langkah Blender](bengkel.md#blender-untuk-pose-dan-kuas-untuk-hasil-akhir) memuat perintahnya. Buat pemeran, tempat dan palet baru untuk setiap episode.

## Kenali tata gambarnya

Angka di bawah berasal dari [pengukuran tiga film](../../../../research/inverium/produksi.md#tata-gambar). Periksa gambar terhadap daftar ini sebelum menambah detail.

| Unsur | Gouache | Tinta |
|---|---|---|
| Isi bidang | Warna rata. Tiga atau empat nada per bahan dengan batas tegas. Tanpa gradien halus dan tanpa bercak awan. | Kertas kosong sebagai terang. Hitam penuh sebagai gelap. |
| Nada | Teduh kulit sekitar 0,86 dan gelap 0,66 dari terang dasar di OKLab. Rona kulit bergeser ke merah. Kain turun lebih jauh. | Arsiran atau titik cetak mengisi nada tengah. Pilih satu per tokoh. |
| Tepi | Butir kertas menggigit 2 sampai 4 piksel pada 1080p. Satu sisi bentuk bersih, sisi lain kering. | Garis tebal di sisi teduh, tipis di sisi terang. Ujung runcing dan lewat sedikit di pertemuan. |
| Lengkung | Gabungkan lengkung panjang dengan beberapa pojok tajam. Sederhanakan bentuk bayangan. | Putus garis di belokan tajam. Satu potong adalah satu tarikan. |
| Lipatan kain | Baji yang lahir di bahu, siku dan ikat pinggang, lalu melebar. | Garis pendek dari titik tarikan dan bidang hitam di lekuk dalam. |
| Cahaya belakang | Pita kuning atau putih pada sisi sumber. Lebarnya berubah mengikuti bentuk. | Sisakan celah kertas antara garis dan basuhan. |
| Warna tambahan | Merah di hidung, pipi, telinga, buku jari. Kuku pucat. | Satu atau dua bahan berwarna. Basuhan bergeser dari garis dan menumpuk di tepinya. |
| Bidang besar | Gosokan kering berselisih satu nada, berkumpul di sebagian tempat. | Basuhan beberapa tarikan lebar di belakang tokoh. |

## Pilih perlakuan sesuai fungsi

| Kebutuhan | Keputusan | Contoh teknik |
|---|---|---|
| Mengalami kejadian | Susun bidang gouache besar. Pisahkan pelaku dengan kontras terang dan gelap. Beri goresan kering pada kain, pohon dan rambut. | `pelabuhan` |
| Membedakan sumber, cerita lisan atau dugaan | Sisakan kertas putih atau krem. Pakai garis tebal tipis. Biarkan pigmen bertumpuk di tepi sapuan. Bedakan status klaim lewat narasi atau label. | `tinta` |
| Menyederhanakan ancaman atau kerumunan | Pisahkan anggota badan dengan ruang negatif. Sisakan satu bidang terang di belakang siluet. | `malam` |
| Menjelaskan jalur | Pakai garis pantai terverifikasi dan batas sesuai zaman. Bedakan wilayah dengan nilai terang dan pola. Jaga nama tetap melekat pada lokasinya. | `Latar.isi` dan `basuh` |
| Menjelaskan perubahan | Buat garis, isi dan akibat sebagai lapisan terpisah. Pertahankan penanda awal ketika keadaan kedua perlu dibandingkan. | `Cat` yang sama dengan `gaya` berbeda |
| Memperlihatkan keputusan | Dekatkan wajah atau tangan. Sisakan ruang ke arah tatapan. Tahan satu perubahan ekspresi sampai akibatnya terbaca. | `dekat` |

Gabungkan teknik bila fungsi berubah di dalam bidikan. Jika penonton masih mengikuti orang yang sama, pertahankan bentuk kepala, proporsi, arah hadap, rambut, pakaian dan satu aksen warna. Bedakan pemeran lewat siluet dan cara membawa beban. Pilih atau campur `EKSPRESI` di [manusia.py](../../../../scripts/aset-bersama/inverium/blender/manusia.py). Ubah alis, kelopak, pipi, rahang dan mulut bersama. Kurangi rincian menurut ukuran di layar.

Susun tubuh, kain dan kontak di Blender supaya bahu, pergelangan dan jari mengikuti sudut kamera. Gunakan [lukis_tokoh.py](../../../../scripts/aset-bersama/inverium/kuas/lukis_tokoh.py) untuk bidang cahaya dan gambar wajah secara 2D. Letakkan gagang di antara telapak dan jari depan. Tandai PNG utuh satu tokoh dengan awalan `tokoh_` di `film/` agar pemeriksa menguji sambungannya.

## Cahaya dan emosi

1. Lukis sketsa abu-abu dengan bidang terang, tengah dan gelap. Tempatkan kontras paling jelas pada bukti. Kurangi kontras dan detail latar jauh. Periksa siluet pada lebar 360 piksel.
2. Tentukan letak sumber, luasnya dan benda yang menghalanginya. Arahkan bayangan jatuh menjauhi sumber. Buat bayangan kontak paling rapat di telapak atau alas. Lunakkan tepi bayangan sesuai jarak dari permukaan. Pertahankan arah cahaya saat memotong ke detail.
3. Tentukan warna dominan ruang, warna penyeimbang dan aksen kecil. Jika tokoh keluar dari tempat aman, sempitkan bidang terang atau tinggalkan warna hangat di belakangnya. Jika situasi terasa nyaman tetapi keliru, pertahankan kehangatan sambil mengaburkan tepi ruang. Jika bukti baru memperjelas keadaan, pulihkan tepi dan kontras lokal.
4. Jika gagasan berubah tanpa pindah tempat, pertahankan satu warna atau bentuk. Misalnya, kembangkan lingkaran kecil berwarna hangat di bidang ungu dingin menjadi sumber cahaya. Gunakan perubahan luas dan terang untuk memindahkan perhatian. Jangan mengandalkan merah dan hijau saja untuk membedakan pihak.
5. Pilih `Nada` dari [warna.rs](../../../../scripts/aset-bersama/inverium/src/warna.rs) sebagai titik awal. Atur `sumber` dalam koordinat layar. Gunakan `Panggung::titik` bila sumber melekat pada dunia. Untuk beberapa suasana, isi `nada_pada` dengan keadaan awal lalu waktu mulai, durasi dan tujuan setiap perubahan. `Tampilan::lukis` sudah memakai `Kuas::penyatu_kamera`. Untuk komposisi manual, panggil sekali di atas lukisan, di luar grup bertopeng, dengan kamera frame itu. `Kuas::penyatu` mengasumsikan zum 1. Tempatkan teks informasi di atasnya. Periksa ulang mata, warna kulit, detail siluet dan putih kertas setelah enkode.

## Tipografi

Gunakan ukuran kanvas 1920 × 1080. Ukur kotak tinta yang terlihat, termasuk tanda baca. Pakai [contoh ukuran](../../../../research/inverium/README.md#huruf-dan-ruang) untuk percobaan pertama.

- Untuk judul bab, cari permukaan kosong di dalam adegan. Coba dua baris dengan lebar keseluruhan 50 sampai 74 persen kanvas. Pecah pada batas makna. Kecilkan kata sambung jika perlu. Pertahankan ruang bersih antara baris sekitar sepersepuluh tinggi huruf utama. Periksa bagian huruf yang naik dan turun.
- Untuk judul tegas, coba `PermanentMarker-Regular.ttf`. Untuk nama singkat, coba `label` dengan tinta terang di atas sapuan gelap. Untuk pita peta, coba `pita` dengan `RockSalt-Regular.ttf`. Untuk angka atau sumber yang rapat, coba `SourceSerif4-Bold.ttf`. Periksa semua glif. Gunakan fon berizin dari koleksi proyek dan arahkan `INVERIUM_FON` ke folder fon yang disalin.
- Untuk judul lukis, panggil `judul` dengan daftar teks, ukuran dan posisi garis dasar. Coba `jarak` nol dahulu. Naikkan jarak jika dua huruf menyatu saat gambar diperkecil. Jika judul melampaui kanvas, pecah baris atau ubah tata letak. Hindari tetesan pada huruf kecil dan angka.
- Untuk nama, tempatkan label di sisi kosong yang dekat dengan subjek. Sisakan ruang setidaknya setinggi satu huruf dari mata, tangan atau jalur. Jika latar bergerak, ikuti posisi subjek dan uji kembali jaraknya pada awal, tengah dan akhir.
- Jika arti bergantung pada satuan, sumber, rekonstruksi atau tanggal, pertahankan keterangannya selama bukti terlihat. Hitung waktu baca setelah kemunculan selesai. Perpendek gerak masuk dahulu jika pembacaan tergesa.
