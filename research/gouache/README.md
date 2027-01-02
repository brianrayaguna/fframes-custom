# Gaya gouache: hasil bedah dan uji

Acuan adalah video sejarah 2D berdurasi 17 menit, 1280 × 720, 24 fps. Uji dilakukan pada video Krakatau 30 detik. Kajian ini mendahului [tata gambar Inverium](../inverium/produksi.md#tata-gambar), yang memakai film 1080p dan menjadi dasar alat sekarang. Ukuran piksel di bawah memakai skala 720p.

## Ciri acuan

| Unsur | Temuan |
|---|---|
| Bentuk | Bidang warna besar tanpa garis luar. Adegan cerita memakai garis tinta di atas cat air krem. |
| Tepi | Sebagian tajam, sebagian pecah seperti pastel. Lebar peralihan 2,5 sampai 2,9 px. |
| Bayangan | Bertepi keras dan bergeser ke ungu atau merah tua, bukan hitam. |
| Cahaya | Tepi kuning pucat pada sisi yang menghadap matahari atau api. |
| Tekstur | Butir sangat halus (0,3 sampai 0,4), bercak warna lebar (7 sampai 13). |
| Kamera | Satu ambilan panjang melewati beberapa lapisan paralaks. |
| Gerak | Potongan gambar digerakkan pada 24 fps. Anggota badan berputar di sendinya. |
| Peralihan | Gambar baru merembes seperti tinta basah. |
| Label | Pita cerah terbuka dari tengah dengan tulisan tangan hitam. |

## Uji goresan

| Cara | Butir | Kekasaran tepi | Penilaian |
|---|---:|---:|---|
| Acuan siang | 0,31 | 1,41 | |
| Bentuk datar | 0,12 | 1,02 | Terlihat seperti SVG. |
| Datar dengan derau seluruh layar | tidak terukur | 2,15 | Derau mengambang di atas gambar. |
| Tepi kering dan gradien | 0,85 | 1,23 | Tepi berhasil, bidang masih kosong. |
| Banyak sapuan berserat | 0,83 | 1,32 | Terlalu ramai. |
| Bidang besar, sedikit sapuan, ujung pastel | 0,66 | 1,20 | Terpilih. Butir lalu diturunkan. |

Kunci ujung pastel adalah pigmen yang hanya menempel di puncak serat kertas. Alfa sapuan diturunkan ke arah ujung, lalu dipotong dengan derau kertas.

## Uji model Blender

Umpan dari Blender terdiri atas warna dasar, normal kamera, dan cahaya matahari keras berbayang.

| Cara | Penilaian |
|---|---|
| Ramp dua nada | Bayangan tegas, tetapi permukaan licin. |
| Kuwahara klasik | Tekstur kotak merata dan bayangan kabur. |
| Lukisan dari umpan | Terpilih. |

Urutan cara terpilih:

1. Geser semua umpan dengan derau yang sama agar garis bergetar seperti tangan.
2. Tambahkan derau serat pada nilai cahaya, lalu potong menjadi tiga nada.
3. Cat tiap warna dasar secara terpisah. Arahkan sapuan menurut normal permukaan.
4. Campurkan ungu ke bayangan dan kuning ke bagian terang.
5. Beri tepi cahaya dari selisih siluet dengan salinannya yang digeser.

## Menyatukan elemen

- Gambar 2D dan 3D memakai mesin kuas, arah cahaya, dan warna tepi yang sama.
- Satu shader di atas seluruh gambar memberi cahaya, warna teduh, saturasi, dan kertas yang sama.
- Pasang shader itu di luar topeng peralihan. Di dalam topeng, shader membaca adegan lama.

## Hasil akhir

| Suasana | Butir acuan / hasil | Bercak | Kekasaran tepi | Saturasi | Kecerahan |
|---|---|---|---|---|---|
| Siang | 0,31 / 0,48 | 8,3 / 8,3 | 1,41 / 1,56 | 0,61 / 0,60 | 0,82 / 0,83 |
| Peta | 0,40 / 0,48 | 9,3 / 8,2 | 1,25 / 1,63 | 0,62 / 0,70 | 0,80 / 0,69 |
| Malam | 0,37 / 0,37 | 13,0 / 13,0 | 1,48 / 1,89 | 0,60 / 0,69 | 0,35 / 0,33 |
| Mendung | 0,40 / 0,46 | 7,4 / 9,4 | 1,34 / 1,42 | 0,39 / 0,26 | 0,63 / 0,64 |

Angka ini membandingkan satu bingkai per suasana, sehingga hanya menjadi petunjuk. Acuan sudah terkompresi 720p, jadi butir aslinya bisa lebih tinggi.

## Sumber teknik

- [Shader to RGB, manual Blender](https://www.blender.org/manual/en/render/shader_nodes/converter/shader_to_rgb.html)
- [Membuat shader NPR di Blender](https://typhomnt.github.io/post/blender_npr)
- [Node Kuwahara, manual Blender](https://docs.blender.org/manual/en/dev/compositing/types/creative/kuwahara.html)
- [Art-directed Watercolor Rendered Animation](https://diglib.eg.org/handle/10.2312/exp20161063)
