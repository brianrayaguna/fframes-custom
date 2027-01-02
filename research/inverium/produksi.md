# Bagaimana lukisan mengarahkan perhatian

Ketiga film memakai banyak teknik di dalam satu episode. Pengikatnya adalah informasi yang masih harus diikuti mata saat teknik berubah. [Analisis waktu dan bunyi](README.md) mencatat perubahan makna. Di sini yang diperiksa ialah cara membangun gambar di kedua sisi perubahan itu.

## Membaca ulang adegan

Waktu dalam detik sejak awal berkas pengguna. Setiap baris menggabungkan beberapa cuplikan. Tafsir penyutradaraan di kolom terakhir adalah hipotesis yang dapat dicoba di Inverium.

| Film dan detik | Yang terlihat | Keputusan yang bisa diuji |
|---|---|---|
| Ninja 14, 26 | Wajah mengintip di kiri, sebagian besar bidang tertutup hitam. Merah membentuk baji. Asap kemudian membatasi apa yang bisa dilihat. | Mulai dari bentuk ruang negatif dan satu celah terang. Dengan wajah sekecil ini, perubahan alis lebih berguna daripada tekstur pada seluruh pakaian. |
| Ninja 43, 50,8, 52,8 | Latar kuning lapang. Kain gelap punya lipatan besar, tepi ungu dan pita yang memanjang ke kanan. Posisi mata menjadi pembanding ketika identitas berganti. | Pisahkan gerak yang mengidentifikasi orang dari gerak sisa kain. Cek perpindahan mata pada gambar tumpang tindih. |
| Ninja 82, 457, 792, 855 | Kelompok duduk terbaca sebagai massa segitiga. Dalam tinta, garis berhenti dan kertas mengambil alih. Bilah memberi arah diagonal. | Uji siluet kelompok dahulu. Sisakan bidang kertas tanpa arsiran. Gunakan sumbu benda sebagai jalur baca berikutnya. |
| Zero 4, 10 | Gajah pusat tampak besar dan gelap. Prajurit di samping bertumpuk dalam debu hangat. Potret berikutnya memisahkan wajah, hiasan emas dan nama. | Kekuatan gambar lebar datang dari ukuran dan susunan massa. Simpan rincian kecil untuk potret. Tempatkan debu antara barisan agar gading depan tetap utuh. |
| Zero 64, 70, 496 | Aliran ungu menyisakan ruang terbuka. Roda mengunci pusat. Deret angka hitam di kayu mengarahkan mata secara diagonal. | Ganti sudut gambar untuk mengubah cara membaca. Pada peragaan hitung, pertahankan arah deret dan kontras tinta terhadap papan. |
| Zero 514, 857, 870 | Badan gelap di depan cahaya terang. Tangan dan alat tulis membesar di muka. Pandangan melewati bahu menuju ruang lain. | Gunakan tepi terang hanya pada sisi yang berhadapan dengan sumber. Bayangan tangan harus menempel pada kertas saat kontak. |
| Opium 17, 20, 32,6, 36 | Dari atas, telapak jingga menonjol di tengah lengan ungu. Perhatian turun ke baki. Koin kemudian memberi arti baru pada telapak, disusul wajah. | Gambar telapak kosong dan terisi dengan pergelangan pada koordinat sama. Ubah bayangan kontak koin. Kembalikan perhatian ke pemilik setelah transaksi. |
| Opium 58, 377 | Potret terang di tengah ruang gelap dengan peti di depan. Di ruang lain, berkas cahaya terpotong kisi dan terlihat dalam udara. | Pisahkan pemotong cahaya, bidang penerima dan kabut. Pastikan peti dapat menutupi tubuh tanpa memotong mata atau nama. |
| Opium 465, 473, 550 | Wajah besar dalam gelap, mata kecil bercahaya. Sosok kecil dipisahkan tepi kuning. Mata terpejam di atas peta. | Untuk ancaman, ubah perbandingan ukuran dan arah pandang. Pertahankan hitam sampai ke hasil akhir. |
| Dua Cahaya 2,37, 3,70, 11,30 | Garis topi menuju dua lampu. Lingkaran terang di samping kepala adalah anting. Kepala hampir tidak berubah. Api kemudian menguasai bidang. | Jika memakai sudut belakang, naikkan dagu atau putar bahu saat lampu kedua muncul. Untuk lirikan, pindah ke tiga perempat yang menampakkan kedua mata. Kurangi guratan awan di belakang nyala kecil. |

## Apa yang dapat diukur

[Data 12 pasangan wilayah](produksi.csv) mencatat dua kotak sama besar per gambar. Penulis memilih keduanya secara manual sebelum menghitung. Kotak 1 meliputi detail cerita, kotak 2 meliputi pembanding setempat. Koordinat kiri atas serta lebar dan tinggi dalam pratinjau 384 × 216. FFmpeg mengambil gambar pada atau sesudah waktu yang diminta, diperkecil ke 768 × 432 dengan penapis area. Luma dihitung pada RGB hasil dekode, `0,2126 R + 0,7152 G + 0,0722 B`, skala 0 sampai 255. Rentang adalah P90 dikurangi P10. Detail adalah rata-rata selisih absolut luma dengan versi kabur Gaussian σ 1,5 piksel. Angka bergantung pada ukuran, dekoder, batas objek dan pilihan kotak. Angka ini tidak mengukur keindahan atau arah pandang penonton.

- Ninja 50,8 memberi rentang 168,77 pada mata dan 4,72 di langit. Pada 457, tinta dan kertas kosong bahkan bisa memiliki median hampir sama. Karena itu lihat rentang dan bentuk garis bersama.
- Zero 4 memberi rentang 31,35 pada kepala gajah dan 165,24 pada pasukan kiri yang melawan langit. Skala, simetri dan arah gerak masih menempatkan gajah di pusat. Menambah kontras di semua wajah akan merusak pengelompokan.
- Opium 17 memberi rentang 97,31 pada telapak dan 107,26 pada lengan. Perbedaan suhu warna, telapak terbuka dan arah lengan ikut bekerja. Pada 58 detail wajah 7,07 dan dada 2,33.
- Dua Cahaya 3,70 memberi detail 1,79 pada lampu kiri dan 2,22 pada awan pembanding. Cahaya kecil tetap terbaca lewat warna. Untuk menguji apakah awan bersaing, bandingkan render dengan sapuan pendek di sekeliling cahaya dimatikan. Itu usul uji berikutnya untuk episode tersebut.

Untuk mengulang, beri nama lokal `ninja.mp4`, `zero.mp4`, `opium.mp4` dan `dua.mp4` di satu folder, misalnya dengan tautan simbolik. CSV dapat menjadi masukan untuk pengukuran ulang. Pilih berkas keluaran berbeda.

```sh
projects/aset-bersama/.venv/bin/python scripts/aset-bersama/inverium/kuas/ukur_fokus.py research/inverium/produksi.csv FOLDER_VIDEO > /tmp/ukur-inverium.csv
```

## Tata gambar

Pembacaan ini memakai potongan 1920 × 1080 dari ketiga film yang diperbesar dua sampai empat kali. Nada kulit dan kain diambil dengan pengelompokan warna k-means pada kotak yang dipilih manual, lalu dibaca di OKLab.

| Contoh | Terang bidang, dari cahaya ke gelap | Rasio terhadap nada dasar |
|---|---|---|
| Kulit | 0,70, 0,60, lalu 0,49 atau 0,40 | 0,85, lalu 0,6 sampai 0,7 |
| Jaket kain | 0,46, 0,40, 0,27 | 0,87, 0,59 |
| Jubah hijau kebiruan | 0,63, 0,52, 0,35, 0,28 | 0,67, 0,54 dari nada 0,52 |
| Lengan baju terang | 0,68, 0,43, 0,33 | 0,63, 0,49 |
| Kain biru tua | 0,26, 0,14 | 0,54 |

Pada kulit, kejenuhan naik sekitar 5 sampai 10 persen di nada teduh pertama dan rona bergeser sekitar 8 derajat ke merah. Butir menggigit tepi 2 sampai 4 piksel. Lebarnya berubah di sepanjang satu kontur.

[Ukuran 11 cuplikan dan 3 gambar uji](gaya.csv) memakai [ukur_gaya.py](../../scripts/aset-bersama/inverium/kuas/ukur_gaya.py). Delapan cuplikan gouache memiliki 59 sampai 84 persen bidang rata dan 2,2 sampai 5,6 persen tepi kuat. Cuplikan tinta ialah Opium 664, Ninja 118 dan Zero 704, dengan tepi 7,2 sampai 23,4 persen. Gambar uji pertama pasar pelabuhan memiliki 10,5 persen tepi. Mengurangi gosokan dan memucatkan latar jauh menurunkannya ke 8,9. Nilainya masih di atas acuan karena kerumunan, lapak dan rumah tampil bersama. Adegan malam mencapai 69,8 persen rata dan 5,1 persen tepi. Adegan tinta mencapai 70,1 dan 14,2 persen.

Angka ini mengukur kepadatan. Kemiripan bentuk, akting dan komposisi tetap dinilai dengan mata.

## Dasar teknik dan batas kesimpulan

[Catatan Kurzgesagt tentang proyek Louis XIV](https://www.linkedin.com/posts/in-a-nutshell-kurzgesagt-gmbh_for-our-recent-video-about-louis-xiv-weve-activity-7436063204356595712-xeIp) menyebut percobaan garis kasar dan bercak cat air. Itu proyek lain. Dari tiga MP4 kita dapat mengamati susunan gambar, gerak dan hasil warna. Nama alat studio, jenis kuas, panjang fokus, jumlah lapisan asli dan setelan warna tidak dapat dipastikan. Berikut alasan memilih teknik produksi lokal.

- [Pengembangan visual Disney](https://www.disneyanimation.com/process/visual-development/) dan [layout](https://www.disneyanimation.com/process/layout/) menghubungkan gagasan visual, pementasan dan kamera. Di sini uji tiga gambar kecil sebelum melukis detail. [Panduan pose Animation Mentor](https://www.animationmentor.com/blog/tutorial-building-appealing-character-poses-for-animation/) memberi alasan memeriksa arah tubuh, tangan dan siluet. [Latihan mata](https://www.animationmentor.com/blog/tutorial-animate-blinks-eye-movement/) mendasari pemisahan saat mata menemukan sesuatu dan saat kepala bereaksi.
- [Kamera Blender](https://docs.blender.org/manual/en/latest/render/cameras.html) dan [multiplane Toon Boom](https://learn.toonboom.com/modules/staging/topic/about-multiplane) membedakan perubahan sudut pandang dari gerak relatif bidang datar. Saat sisi lain jari harus terlihat, buat proyeksi baru. Untuk penelusuran lukisan, proyeksi bidang di fframes cukup.
- [Barbara Meier, Painterly Rendering for Animation](https://media.disneyanimation.com/uploads/production/publication_asset/47/asset/p477-meier_1996.pdf) membahas koherensi sapuan pada permukaan bergerak. Inverium memakai titik permukaan untuk sebagian sapuan Blender, benih per bagian untuk gambar tetap dan transformasi balik untuk butir di bidang tokoh. Ketiganya punya batas berbeda. Butir global tidak dapat mengikuti semua kedalaman sekaligus.
- [Tekstur kuas Krita](https://docs.krita.org/en/reference_manual/brushes/brush_settings/texture.html) memberi pilihan mengatur pengaruh tekstur saat menyapu. Di sini uji per bahan, lalu bandingkan setelah pengecilan. Butir pada `serat.tepi` mengikuti gagasan yang sama: tekanan dibandingkan dengan tinggi gigi kertas, seperti dijelaskan [Corel Painter](https://product.corel.com/help/Painter/540229932/Main/EN/Documentation/Corel-Painter-Brush-controls-Grain-controls.html). [Tata cahaya Disney](https://www.disneyanimation.com/process/lighting/) mendasari penggunaan cahaya untuk mengarahkan perhatian. [Pengelolaan warna Blender](https://docs.blender.org/manual/en/4.5/render/color_management.html) menjelaskan pemisahan data dari gambar tayang. Empat PNG masukan pelukis lokal menyimpan data mentah.
- [Hudon dan Pagés, 2018](https://diglib.eg.org/bitstreams/1643bafe-5652-45ac-a16c-2d9705c11fec/download) membahas bayangan dua dimensi untuk animasi sel. Inverium menghitung cahaya dari normal, lalu menyederhanakan batasnya menjadi titik sesedikit mungkin. Cara ini memberi bidang yang tampak diputuskan pelukis.
- [Tujuh lipatan di Proko](https://www.proko.com/course-lesson/a-review-of-the-7-folds) menempatkan asal lipatan di titik tarikan. Simulasi kain di `manusia.py` menahan kain di bahu, ikat pinggang dan pergelangan celana, lalu menambah luasnya.
- Penipisan garis memakai algoritme [Zhang dan Suen, 1984](https://doi.org/10.1145/357994.358023).

## Uji produksi lokal

- Kedipan dari umpan Blender 900 × 900 mengubah 1,3 persen piksel gambar dan 0 piksel di bawah leher, dengan ambang selisih kanal 0,06. Menoleh 3 derajat mengubah 6,7 persen piksel di bawah leher karena kain disimulasikan ulang. Gunakan pose tertahan.
- Klip uji gerak 10 detik memakai 27 pose dalam dua aksi bertahap, sebelas lapisan paralaks di dermaga dan dua peralihan. Semua pose lulus `periksa_tokoh.py`.
- Dua umpan dengan pose badan dan ekspresi sama dapat menghasilkan kain berbeda. Pada pose menunjuk, kedipan mengubah 20.010 piksel lukisan sampai ke kaki. `ganti_wajah` menurunkannya menjadi 703 piksel di sekitar mata. Pada wajah tinta, angkanya turun dari 24.749 menjadi 5.247.
- Target kelopak MakeHuman berhenti di tengah iris walau bobotnya 1,45. Pelukis kini menggambar kelopak tertutup sendiri saat `kedip` paling sedikit 0,9.
- Saat kamera bergeser mendatar, `letak_tanah` memiringkan gambar tanah terhadap garis cakrawala. Rasio dari baris dan dari jarak kamera sama sampai tiga desimal pada z −45, −21 dan 13.
- Dua Blender bersamaan pada kanvas 2560 × 1440 memerlukan sekitar 35 sampai 40 detik per pose di M1 8 GB.
- Sebelas umpan dengan pose dan kamera berbeda lulus `periksa_tokoh.py`. Selisih panjang lengan paling besar 0,017 persen. Tiga sampai enam sendi terukur per umpan. Sendi yang tertutup kain tidak ikut terukur.
- Normal kamera dari Cycles memiliki sumbu z menjauhi penonton. Sebelum dibalik, hampir semua permukaan dibaca sebagai teduh. [Uji bola](../../scripts/aset-bersama/inverium/tests/test_alat.py) menjaga sisi yang menghadap matahari tetap lebih terang.
- Pada gerak kamera yang mengunci mata di (640, 360) dari zum 1 ke 2, interpolasi pusat dan zum secara terpisah dapat menggeser mata. Pada separuh perjalanan geometris hasil lama (600, 337,5). [Uji 96 frame](../../scripts/aset-bersama/inverium/tests/adegan.rs) memeriksa seluruh lintasan baru, termasuk delapan frame tambahan sesudah tiba dan empat kedalaman untuk batas lukisan.
- Pembaca umpan mempertahankan nilai pada piksel beralfa parsial. Salah satu nilai cahaya 0,68 pada alfa 0,167 dahulu naik menjadi sekitar 4,08.
- [Uji Skia](../../scripts/aset-bersama/inverium/tests/produksi.rs) memeriksa hitam murni dan bidang abu-abu di bawah sumber yang sama. [Contoh reaksi](../../scripts/aset-bersama/inverium/contoh/reaksi.rs) merender 144 frame tanpa suara. Pemeriksaan struktur Dua Cahaya mencakup 384 frame. Ekspor lama tetap utuh. Uji ini belum menilai konsistensi penyutradaraan sepanjang satu episode baru.
- [Alat episode](../../scripts/aset-bersama/inverium/README.md) diuji dari proyek kosong di M1 8 GB. Tiga pose dan empat lapisan selesai dalam 83 detik. Jalan kedua tanpa perubahan memerlukan 13 detik karena Blender dan lukisan tokoh dilewati. Mengganti warna satu pose memerlukan 7 detik.
- Menambah 46 PNG yang tidak tampil menaikkan puncak memori render satu detik dari 641 menjadi 918 MB bila semuanya diurai di awal. `Film` mengurai saat tampil dan puncaknya 662 MB. Angka ini dari satu kali ukur.
- Film uji 72 frame yang dirakit dari tiga potongan sama dengan render utuh pada semua frame, dengan dan tanpa suara. Uji pertama dengan suara memperlihatkan gambar mundur 21 ms karena 1024 sampel pembuka AAC. `rakit.py` kini memajukan gambar dan memeriksa waktu mulai. Film sepanjang satu episode belum dicoba.
