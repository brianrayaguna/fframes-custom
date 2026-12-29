# Sambungan tubuh dan genggaman di Blender

Dalam [Durian di Hotel](../../.agents/skills/flofarana/references/contoh.md#genggaman-dan-ekspresi), kedua tangan tamu menggenggam satu tangkai. Saat ia mengayun durian, siku menyilang dan jari harus tetap menempel pada tangkai. Pemeriksaan di Blender menguji pertemuan permukaan. Hasil komposisi di fframes memperlihatkan apakah jari berada di depan kulit durian atau pipi pada saat yang tepat.

## Rujukan teknik

- Dalam [Sculpting Multiple Objects](https://studio.blender.org/training/blender-fundamentals-45-lts/using-multiple-objects/), Julien Kaspar membentuk pergelangan, ibu jari, dan jari lain dari telapak. Jarak awal antarjari memudahkan pengerjaan bentuknya. Pada pose menggenggam, ibu jari biasanya berada di sisi gagang yang berseberangan dengan keempat jari lainnya.
- [Blender Manual tentang Bridge Edge Loops](https://docs.blender.org/manual/en/5.2/modeling/meshes/editing/edge/bridge_edge_loops.html) menjelaskan cara menyambungkan dua deret tepi terbuka. Urutan pasangan titik dan pengaturan *Twist* menentukan apakah sambungannya terpuntir. Teknik ini berguna untuk penyuntingan manual. Pada model tamu hotel, sambungan dibuat dengan peleburan volume. [Panduan topologi CG Cookie](https://blog.cgcookie.com/posts/the-art-of-good-topology-blender/) menjelaskan risiko lipatan tajam ketika banyak rusuk bertemu di bagian yang berubah bentuk.
- Untuk bentuk yang dilebur, [panduan resolusi Blender](https://docs.blender.org/manual/id/5.2/sculpt_paint/sculpting/introduction/adaptive.html) menjelaskan pengaruh ukuran voxel terhadap detail. Jika celah sempit di antara jari hilang, pemeriksaan dimulai dari jarak ruas dan ukuran voxel. Peleburan juga bisa menyatukan dua bagian yang seharusnya bebas bergerak.

## Penerapan pada sepuluh pose

Berkas Blender memuat sepuluh pose terpisah. Tiap pose memiliki kamera sendiri. Blender 5.2.6 LTS merendernya dengan EEVEE. Kode [penempatan tangan dan lengan](../../scripts/aset-bersama/hypoverum/alat/tokoh.py) memakai dua fungsi [pembentuk permukaan](../../scripts/aset-bersama/hypoverum/alat/bentuk.py). Keduanya memakai OpenVDB. Fungsi `sambung` menyatukan bagian baju, sedangkan `lebur` membentuk tangan dari telapak dan ruas jari.

| Bagian | Penerapan | Pemeriksaan |
| --- | --- | --- |
| Bahu dan ketiak | Saat lengan menyilang, penghalusan sambungan hanya mencakup daerah bahu. | Jarak siku dari dada ditambah pada pose ayunan ke bawah dan saat tamu membungkuk. Permukaan baju diperiksa kembali sesudah kedua perubahan. |
| Siku | Penampang lengan diletakkan sebelum, pada, dan sesudah tekukan. Lipatan mengikuti sisi dalam siku. | Siluet lengan tetap terbaca saat berpindah dari atas ke bawah. |
| Pergelangan | Ujung lintasan lengan menjadi pangkal telapak dan ujung manset. Kain dan kulit tetap berupa objek terpisah. | Skrip membandingkan permukaan manset dan telapak dalam sistem koordinat yang sama. |
| Jari | Ukuran voxel untuk telapak dan ruas jari sebesar 0,022 kali skala tangan. | Telunjuk dan ibu jari menutup hidung. Posisi pergelangan diturunkan agar tepian jari tidak menutupi mata. |
| Tangkai dan buah | Kedua genggaman mengikuti satu sumbu tangkai. Posisi foto buah mengikuti proyeksi pusat dan tepinya. | Tangkai bersentuhan dengan kedua telapak sepanjang lima pose ayunan. Posisi foto diperiksa di hasil gabungan. |
| Tangan depan | Tangan dirender ulang dengan kamera tubuh pada pose membawa durian, melirik, dan menutup hidung. | Lapisan tangan berada di atas foto atau tinta wajah. Jari diperiksa ketika mata terbuka, menyipit, dan tertutup. |

## Hasil dan batas pemeriksaan

| Pemeriksaan | Hasil |
| --- | --- |
| Satu baju dan dua tangan pada setiap pose | Masing-masing dari 30 objek terdiri atas satu bagian yang tersambung, tanpa rusuk terbuka atau bercabang. Karakteristik Euler setiap objek bernilai 2. |
| Pertemuan tangan dan manset pada sepuluh pose | Permukaan berpotongan pada 20 dari 20 pasangan. |
| Genggaman pada lima pose ayunan | Permukaan tangan dan tangkai berpotongan pada 10 dari 10 pasangan. |

Karakteristik Euler dihitung dari jumlah titik dikurangi jumlah rusuk ditambah jumlah bidang. Setelah berkas Blender dibuka kembali, skrip memakai `BVHTree.overlap` untuk mencari perpotongan permukaan. Hasilnya menunjukkan ada atau tidaknya perpotongan. Kedalaman genggaman, arah ibu jari, dan bentuk ruas tetap perlu dilihat dari kamera adegan.

Uji ini hanya mencakup sepuluh pose tetap. Model tidak memiliki kerangka animasi, sehingga pengujian tidak mencakup pengaruh bobot tulang saat siku menekuk di antara dua pose.
