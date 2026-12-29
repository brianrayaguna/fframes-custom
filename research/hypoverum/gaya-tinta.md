# Riset gaya tinta Hypoverum

Angka untuk [panduan produksi](../../.agents/skills/hypoverum/references/panduan.md) berasal dari *The 3 WARS of Saddam Hussein [No AI]* pada 1280 × 640 dan 60 fps. [Pengukuran video panjang](video-panjang.md) membahas susunan cerita pada salinan 30 fps di [data sumber](referensi.csv).

Laporan memakai dua satuan. **T** adalah tinggi satu tokoh dan **L** adalah lebar kepala. Makna sudut dan ekspresi merupakan tafsir dari adegannya.

Untuk pengukuran per frame pada salinan 60 fps, lihat [bedah akting](bedah-akting.md) dan [hasil penerapan di pustaka](hasil-wajah.md). Angka perkiraan di bawah menggambarkan bidikan tertentu.

## Bahan dan metode

1. Sebanyak 306 gambar diambil dari 238 potongan adegan sepanjang 1.656 detik. Sekitar 60 wajah dan 24 latar diperbesar satu per satu.
2. Proporsi, letak wajah, dan tebal garis dibaca dari kisi di atas gambar. Nilainya perkiraan.
3. Titik hilang dihitung dari perpotongan garis ubin lantai.
4. Geseran tokoh dan latar diukur dengan pencocokan gambar pada detik 326 sampai 336.
5. Pergantian pose diperiksa frame demi frame.
6. Sifat gambar secara umum dihitung dari terang, kejenuhan, dan luas piksel gelap.

## Tokoh

| Bagian | Ukuran |
|---|---|
| Tinggi badan | 3,6 kali tinggi kepala, termasuk rambut atau topi |
| Lebar kepala | 27% tinggi badan, hampir bulat dengan pipi sedikit asimetris dan dagu pendek, tanpa leher |
| Bahu | Turun, tidak lebih lebar dari kepala |
| Pinggul | Bagian terlebar, 1,4 L, pada 60% tinggi dari atas |
| Kaki | 20% tinggi badan, lurus, sepatu pendek |
| Tangan | 0,35 sampai 0,45 L |
| Bayangan kaki | Elips, 1,25 kali lebar badan, tinggi 0,3 kali lebarnya |

## Garis, warna, dan tekstur

| Unsur | Pengamatan |
|---|---|
| Garis luar kepala | Sekitar 3 sampai 4% L. Pada [irisan pipi F39136](ukur-akting/tinta.csv) 22 sampai 26 px atau 4,5 sampai 5,3% L. |
| Garis mulut dan mata | 2% L |
| Alis | 1% L |
| Kerutan | 0,8% L |
| Lipatan kain | Sedikit dan panjang. Garisnya berangkat dari ketiak, siku, atau pinggang lalu meruncing, dengan bayangan berbentuk baji di sampingnya. |
| Garis terang | Hanya di tepi siluet yang terkena cahaya dan di rambut |
| Rambut | Satu bentuk mulus. Garis dahi melengkung, cambang lancip dengan 1 sampai 2 potongan, dan goresan dalam mengikuti arah sisiran. |
| Bayangan | Dua tingkat dengan tepi tegas. Wajah putih dengan sabit tipis di dagu. |
| Kejenuhan rata-rata | 21 sampai 44% pada delapan adegan |
| Garis menurut jarak | Cokelat tipis pada benda jauh, hitam tebal pada benda dekat |

Pustaka menggambar kontur dengan dua salinan model yang dibalik. Salinan tebal didorong menjauhi kamera sehingga hanya terlihat di luar siluet. Tebalnya 0,0118 T untuk tokoh pada jarak 1,4 T atau lebih, dan 0,0092 T untuk tokoh yang lebih dekat.

## Wajah

| Bagian | Ukuran |
|---|---|
| Garis mata | 55 sampai 65% tinggi kepala dari atas, termasuk rambut |
| Jarak kedua mata | 0,43 sampai 0,58 L |
| Pusat wajah saat menoleh | Bergeser 0,15 L ke arah hadap |
| Kumis | Lebar 0,42 sampai 0,50 L, tinggi 0,19 sampai 0,22 L |
| Mulut tertawa | 0,39 × 0,31 L |
| Mulut berseru | 0,20 × 0,31 L, lebih besar saat panik |

| Mata | Bentuk | Keadaan |
|---|---|---|
| Malas | Kelopak lurus yang lebih panjang dari isi hitamnya, 1 sampai 2 garis kantung | Biasa, bosan, curiga |
| Kosong | Oval putih miring dengan bingkai tidak rata | Panik, murka, berteriak |
| Pejam | Dua goresan seperti `>` | Tertawa lepas, berkedip, menahan sakit |
| Bulat hitam | Oval hitam penuh | Pasangan mata pejam |
| Binar | Lingkaran hitam berisi tiga kilap | Memohon, terharu |
| Berbiji kecil | Oval besar dengan coretan biji di tengah | Murka yang tidak terkendali, jarang |
| Silang | Dua goresan bersilang | Tumbang |

- Mata, kumis, dan mulut berkumpul dalam satu pita sempit. Bidang putih di dahi menyisakan tempat untuk dua kerutan halus pada F39136.
- Satu mata, satu alis, atau mulut sering berbeda antara kiri dan kanan.
- Alis yang naik di tengah berarti cemas. Alis yang menukik ke hidung berarti marah. Satu alis yang melengkung tinggi berarti curiga.
- Kumis memiliki 4 sampai 5 gelombang di atas, lekuk di tengah bawah, dan ujung yang turun.
- Rongga mulut berwarna `#a1898a` dan lidah `#c8705f`. Gigi terlihat saat menggeram atau menyeringai.
- Keringat berwarna `#3fe6f2` dengan bayangan hitam di bawahnya.

Jalur gambar tetap `WAJAH` membesarkan wajah 1,12 kali untuk tokoh dekat dan 1,22 kali untuk tokoh yang lebih jauh agar ekspresi terbaca di layar kecil. Pada `AKTING`, skala lokal dan ketampakan kerut diatur terpisah.

## Kamera dan ruang

Bidikan balik bahu pada detik 330 menjadi contoh perspektif.

| Unsur | Nilai |
|---|---|
| Titik hilang | [Empat nat lantai di F19800](ukur-akting/nat.csv) bertemu dekat (531, 175) pada 1280 × 640, sekitar 41,5% dari kiri dan 27,3% dari atas |
| Kepala tokoh depan | 32% lebar gambar, puncaknya terpotong |
| Tokoh tengah | 63% tinggi gambar |
| Perbandingan kepala depan dan tengah | 3,2 banding 1 |
| Batas lantai dan dinding | 51% dari atas |

| Sudut | Kesan |
|---|---|
| Balik bahu | Penonton berada di pihak tokoh depan. Ruang kosong di antara keduanya terasa sebagai konflik. |
| Menunduk | Tokoh kecil atau tidak berdaya, atau penjelasan denah |
| Mendongak | Tokoh berkuasa atau mengancam |
| Miring sekitar 5 derajat | Keadaan tidak stabil |
| Benda raksasa di depan | Tekanan atau lelucon |
| Benda gelap di tepi | Bingkai yang mengarahkan mata ke tokoh |

Pada gambar tubuh datar yang diproyeksikan di fframes, perubahan sudut sekitar 8 derajat mulai memperlihatkan keterbatasan sudut asal. Angka ini perkiraan visual. Perubahan sisi yang tampak bisa memerlukan pose baru meskipun sudutnya lebih kecil.

## Gerak

| Gerak | Nilai pada 60 fps |
|---|---|
| Ganti pose | 6 frame turun, tukar gambar, 6 frame naik |
| Titik terendah | 0,59 pada tokoh tengah dan 0,80 pada tokoh depan |
| Mulut | Dua gambar tiap 7 frame hanya pendekatan. Di F66662 sampai F66701 tiga aksen tawa muncul pada frame lokal 5, 15, dan 25 sampai 26. Untuk bicara ikuti rekaman. |
| Tubuh saat tertawa | Fungsi `guncang` mengulang gerak tubuh 4,6 kali per detik. Sesuaikan bahu dengan aksen tawa dan jeda di bidikan masing-masing. |
| Pindah fokus | 18 frame |
| Benda muncul | 9 frame |
| Geseran latar | 0 sampai 6 px dalam 3,3 detik pada lebar 1280 px |

## Sambungan bentuk

Metode kontur dengan model terbalik tidak menggambar garis di pertemuan dua model. Lengan yang ditusukkan ke badan juga memutus bayangan. Pustaka mengubah badan dan lengan menjadi medan jarak, lalu meleburnya dengan *smooth minimum* selebar 0,014 sampai 0,018 T. Hasilnya satu permukaan, sehingga garis bahu mengalir dari leher.

Dasarnya adalah [Guilty Gear Toon Line Control Techniques](https://www.docswell.com/s/ASW_Academy/5LVY67-GG-Toonline-Eng) dari Arc System Works dan [Smooth minimum](https://iquilezles.org/articles/smin/) dari Inigo Quilez.

## Terang dan kontras

Tabel ini membandingkan nilai tengah 77 gambar acuan dengan 30 gambar uji pencahayaan. Untuk ukuran wajah pada adegan kantor pos, lihat [Kiriman Bersayap](hasil-wajah.md).

| Ukuran | Acuan | Uji pencahayaan |
|---|---:|---:|
| Terang median, 0 sampai 255 | 129 | 121 |
| Bagian tergelap 10% | 40 | 41 |
| Bagian terterang 10% | 215 | 216 |
| Luas piksel sangat gelap | 12% | 11% |
| Kejenuhan warna | 40% | 39% |

Bagian tergelap dan terterang adalah batas persentil ke-10 dan ke-90. Piksel sangat gelap memiliki terang di bawah 45.

Gambar uji memakai [kurva terang `nada`](../../scripts/aset-bersama/hypoverum/src/nada.sksl). Titik tengahnya 0,38 pada skala 0 sampai 1. Bagian di bawahnya digelapkan dengan pangkat 1,62 dan bagian di atasnya dicerahkan dengan pangkat 1,40. Tanpa kurva ini, bagian tergelap bernilai 57, bagian terterang 198, dan piksel sangat gelap 7%.

Dalam pengujian pada Mac M1 dengan memori 8 GB, Blender memerlukan sekitar 60 sampai 90 detik untuk 11 pose. Pembuatan wajah dan latar memerlukan sekitar 20 detik. Render akhir berdurasi 15 detik memerlukan sekitar 2,5 menit.

## Batas

- Semua ukuran berasal dari satu video.
- Angka yang sama tidak membuktikan bahwa gambarnya identik.
- Jari buatan pustaka lebih sederhana daripada acuan. Pakaiannya memiliki lebih sedikit detail, misalnya saku dan jahitan.
- Pustaka memiliki empat gaya rambut. Sudut baru masih membutuhkan satu gambar tubuh baru.
- Gambar tubuh, kostum dan latar dibuat tersendiri untuk Hypoverum.
- Perangkat lunak yang dipakai pembuat video tidak diketahui.
