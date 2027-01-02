# Dari rancangan adegan ke lukisan bergerak

## Buktikan perubahan sebelum melukis satu bab

Ambil bagian yang paling berisiko. Catat kata pemicu dan hal yang perlu disimpulkan penonton. Gambar dugaan awal, bukti dan reaksi dalam tiga gambar kecil. Pakai tiga nilai abu-abu. Tandai bagian yang pertama harus dilihat pada setiap gambar. Putar berurutan tanpa suara dan teks. Jika sebab dan akibat rancu, ubah pose, jarak atau potongan dahulu.

Contoh untuk kalimat "Ia mengira petinya penuh. Yang berbunyi cuma satu koin."

| Saat | Rancangan gambar | Gerak dan bunyi |
|---|---|---|
| Mengira penuh | Dari samping setinggi pinggang. Punggung condong, tumit menahan, jari menegang di gagang. Tutup menyembunyikan isi. | Bahu turun sebelum mengangkat. Gesekan mendahului lepasnya peti. |
| Terlalu ringan | Kaki bertahan. Peti melampaui tinggi yang diharapkan. Tampakkan celah terang antara peti dan tubuh. | Peti naik mendahului siku. Lengan mengerem, kain menyusul. Hentikan gesekan ketika alas terangkat. |
| Satu koin | Potong mengikuti tatapan ke dalam peti. Goresan kayu mengarah ke satu sudut. Tahan saat kilau menyempit. | Bunyi pendek saat koin membentur dinding. Sisakan ruang untuk ekornya. Kembali ke wajah jika tafsir tokoh penting. |

Setelah urutan terbaca, pilih satu gambar penentu warna dan satu gambar dari sisi lain potongan. Uji pada lebar 360 piksel, ukuran ekspor dan kecepatan tayang. Simpan poros, palet dan gambar kerja di proyek.

## Pemeran yang tetap dikenali

1. Gambar kepala, tubuh dan siluet dari sudut yang dipakai. Tandai garis mata, pangkal hidung, rahang, bahu, panggul dan tumpuan. Bedakan pemeran lewat proporsi, kontur dan cara berdiri. Tutup aksesori untuk melihat apakah keduanya masih dapat dibedakan.
2. Buat pose netral, antisipasi, kontak dan akibat. Tarik garis dari kepala lewat dada ke kaki penumpu. Dalam siluet, cari celah antara lengan dan dada. Geser siku bila tangan hilang. Cek sisi ibu jari, ruas yang menekan, bagian gagang yang tertutup dan bayangan kontak.
3. Tetapkan sasaran pandang. Coba mata bergerak dahulu, baru alis, rahang atau kepala. Tahan pose yang mengungkap pikiran. Dari belakang gunakan leher, bahu atau potong ke arah yang dilihat. Lewati kedip selama pengenalan bukti.
4. Tulis `bahu`, `siku`, `jari` dan `telapak` untuk kedua lengan di setiap pose. Lengan yang dibiarkan kosong tetap terentang dari pose awal. Gambar ulang bagian yang siluetnya belum jelas dari kamera akhir. Saat berganti ke tinta, tumpangkan garis mata, bahu dan titik kontak kedua versi.

### Rancang pemeran yang berbeda

Pelajari [empat pemeran contoh](../../../../scripts/aset-bersama/inverium/contoh/pemeran.py). Tentukan satu bentuk dasar per orang, misalnya bulat, menyudut, persegi atau lonjong. Terapkan bentuk itu pada kepala, badan dan pakaian.

| Bagian | Pilihan di JSON tokoh |
|---|---|
| Kepala dan muka | `target` mengatur tengkorak, pipi, hidung, dagu, telinga dan mata. Untuk orang dewasa coba `kepala` 1,15 sampai 1,35. Gunakan nilai berbeda untuk usia dan wibawa. |
| Rambut | `rambut`, `tebal_rambut`, `garis_rambut`, `jenggot`. Di `Cat` atur `uban`, `alis`, `kumis`, `kerut`. |
| Penutup kepala | `sorban`, `topi`, `iket`, `caping`. Pastikan alis masih terlihat dari kamera akhir. |
| Kain atas | `lengan` panjang lengan, `lengan_lebar` lebar mulut lengan, `longgar`, `bawah` batas bawah, `kerah`, `pita` lebar pelipit. |
| Kain bawah | `sarung` atau `celana` dengan `panjang`, `lebar` dan `longgar`. |
| Lipatan | `lebih` menambah luas kain dan jumlah lipatan. `kaku` memperbesar lipatan. Mulai dari nilai baku. |

Tata akting dari tiga arah yang tidak sama: badan, kepala, mata. Dahulukan mata. Naikkan satu bahu lebih tinggi. Campur dua ekspresi dengan `["tenang", "takut", .3]` bila perasaan belum pasti.

### Tangan dan pergelangan

| Keperluan | `bentuk` | Periksa |
|---|---|---|
| Menadah benda | `tadah` dan `telapak` berisi profil benda | Benda menempel di tengah telapak. Ujung jari tetap terlihat di depannya. |
| Memegang pena atau benang | `cubit` dan `benda` dengan `arah` | Benda melewati celah ibu jari dan telunjuk. |
| Mencengkeram kain atau dada | `cengkeram` | Ruas jari menghadap kamera, telapak menghadap badan. |
| Menunjuk | `tunjuk` | Arah `jari` tegak lurus pandangan kamera. Telunjuk yang mengarah ke lensa terbaca sebagai kepalan. |
| Menahan atau memerintah | `buka` dengan `renggang` 4 sampai 9 | Ada celah di antara jari. Telapak menghadap lawan bicara. |
| Mengangkat, mendayung | `genggam` dan `benda` | Jari depan menutup gagang. |

Arahkan `jari` dan `telapak` dalam kerangka tokoh, sebelum `hadap`. Perbesar hasil sampai 200 persen. Cari lengkung di pergelangan, mulut lengan baju yang menutup pangkal tangan dan nada pemisah di sela jari.

## Blender untuk pose dan kuas untuk hasil akhir

Gunakan manusia dasar CC0 lokal. Jika belum tersedia, lihat [pengambil aset](../../../../scripts/aset-bersama/inverium/blender/ambil_manusia.py). Satu bidikan memerlukan sekitar 20 sampai 40 detik di M1 karena kain disimulasikan. Jalankan paling banyak dua Blender bersamaan pada memori 8 GB. Pengecatan ulang dari umpan yang sama hanya beberapa detik.

```sh
alat=scripts/aset-bersama/inverium
py=projects/aset-bersama/.venv/bin/python
uji=$(mktemp -d)
"$py" "$alat/contoh/pelabuhan.py" bidikan "$uji/bidikan.json"
blender -b -t 4 --factory-startup --python-exit-code 1 -P "$alat/blender/manusia.py" -- "$uji/bidikan.json" "$uji/umpan"
"$py" "$alat/kuas/periksa_tokoh.py" "$uji/umpan"
"$py" "$alat/contoh/pelabuhan.py" lukis "$uji/umpan" "$uji/hasil"
echo '{"gaya":"tinta","basuh":{"atasan":"#d8504a"}}' > "$uji/cat.json"
"$py" "$alat/kuas/lukis_tokoh.py" "$uji/umpan" "$uji/hasil" pel_saudagar --cat "$uji/cat.json"
echo "$uji/hasil"
```

Ganti `pelabuhan.py` dengan `adegan_lain.py` untuk malam, tinta dan tiga reaksi. Untuk gerak, pelajari [contoh klip](../../../../scripts/aset-bersama/inverium/contoh/klip_gerak.py) dan [rangka](../../../../scripts/aset-bersama/inverium/blender/rangka.py).

- Di [manusia.py](../../../../scripts/aset-bersama/inverium/blender/manusia.py), `tuju` adalah sasaran, `dongak` positif menaikkan kamera, `jarak` mengatur perspektif, `skala` menentukan piksel per satuan di bidang sasaran. Sensor horizontal 36 mm memberi `lensa = 36 × jarak × skala / lebar`. Untuk tangan lebih besar di depan wajah, kurangi jarak sambil menjaga skala. Atur `lirik` dalam sumbu layar, `kedip` untuk kelopak dan `matahari` untuk arah sumber.
- Simpan empat PNG RGBA 16 bit Raw dan JSON proyeksi. ID memisahkan bahan, normal memberi arah permukaan, jarak memisahkan lengan dari tubuh, cahaya membawa bayangan. Lindungi data ini dari kurva warna dan kompresi JPEG.
- Ubah isi [Cat](../../../../scripts/aset-bersama/inverium/kuas/lukis_tokoh.py) untuk mengecat ulang umpan yang sama. `batas` menggeser luas teduh dan terang. `hitam` menyatukan sisi teduh menjadi satu massa. `titik` memberi titik cetak di batas teduh. `tepi` menyalakan cahaya belakang. `rinci` di bawah 0,6 membuang lipatan kecil untuk tokoh yang tampil kecil. Render ulang Blender bila bentuk, kamera, pose atau bayangan berubah.
- Simpan satu PNG per pose unik dan tahan dengan `Urutan`. Kain disimulasikan ulang setiap pose, jadi lipatan berubah di antara pose yang berbeda. Untuk kedipan dan lirikan, ambil hanya wajahnya dengan `ganti_wajah`. Pakai `potong=True` hanya untuk gambar tetap.
- Sesudah tes sendi, periksa apakah iris keluar kelopak, gagang menembus telapak, atau tutup kepala menutupi mata.

## Bangun latar

Gunakan satu [Kamera](../../../../scripts/aset-bersama/inverium/kuas/latar.py) untuk latar dan tokoh. `Kamera.bidikan(nama, tokoh, letak)` menulis masukan Blender dengan perspektif yang sama, lalu `Latar.tempel` meletakkan hasilnya tanpa digeser.

1. Pilih tinggi kamera dari hubungan kuasa. Turunkan `dongak` ke bawah nol untuk orang yang menjulang. Naikkan untuk tempat yang sempit atau kerumunan. Dekatkan `jarak` bila benda depan harus terasa besar.
2. Tentukan `matahari`, `teduh` dan `hangat` sekali. Nada setiap bidang mengikuti arahnya.
3. Lukis dari jauh: `langit`, `awan`, `laut`, `kapal`, `lantai`, `rumah`, `palem`, `orang`, `tenda`, `balok`, `putaran`. Panggil `bayangan` untuk semua benda dan tokoh sebelum tokoh ditempel.
4. Isi `udara` dan `kabut` supaya kerumunan dan rumah lebih pucat daripada pelaku. Jika latar masih bersaing, mulai kabut lebih dekat.
5. Bingkai gambar dengan `depan`. Fungsi ini mengambil bentuk luar tenda, guci atau orang dekat lalu menghitamkannya. Pilih benda yang dikenali dari siluetnya. Jauhkan dari wajah dan tangan.
6. Beri setiap tempat tiga ukuran benda: satu massa besar, beberapa perabot dan segelintir barang kecil yang dipakai pelaku. Cari bentuk bangunan, perahu, pakaian dan barang dari tempat serta zaman cerita. Tambahkan fungsi baru dari `isi`, `bidang` dan `putaran` bila bentuknya belum tersedia.
7. Untuk paralaks, buat satu `Latar` tanpa `warna` per kedalaman dan simpan masing-masing sebagai PNG transparan. Lebarkan `ukuran` kamera sesuai lintasan dan pertahankan `skala`.

## Kuas, lapisan dan warna

| Bahan | Bentuk utama | Sentuhan terakhir |
|---|---|---|
| Kulit | Satukan terang pipi dan dahi. Kelompokkan bayang alis, mata jauh dan bawah rahang. | Tegaskan mata yang memimpin dan jari yang menekan. Singkirkan bercak yang tampak seperti luka. |
| Rambut dan kain | Ikuti lengkung kepala. Mulai lipatan di simpul, siku atau titik tarikan. | Sisakan helai di tepi. Kuas kering memecah cahaya sepanjang lipatan. Beri bidang tenang di antaranya. |
| Logam, kayu, air | Tegaskan batas pantulan logam. Arahkan serat kayu mengikuti perspektif. Pecah pantulan air sesuai gelombang. | Gerakkan kilau mengikuti sudut. Kurangi serpihan terang dekat bukti kecil. |
| Tinta dan cat air | Tekan garis di sisi berat, angkat di sisi terang. Sisakan kertas sebagai sorotan. | Genangkan pigmen di ujung sapuan. Jauhkan bercak dari angka dan mata. |

Dengan Krita, pisahkan warna dasar, bayang dalam siluet, cahaya tepi dan koreksi. Uji tekstur ujung kuas pada tekanan rendah dan tinggi. Ekspor PNG transparan sRGB dengan poros tetap. Dengan [Kanvas](../../../../scripts/aset-bersama/inverium/kuas/kuas.py), pakai `topeng_halus` untuk bentuk, `serat.tepi` untuk tepi berbutir, `isi_rata` untuk warna dan `goresan` untuk sapuan runcing. Ambil nada dari `serat.tangga`. Uji latar terang dan gelap untuk mencari pinggir putih.

Susun dari belakang menurut benda yang saling menutupi. Contohnya langit, barisan jauh, debu, dinding penerima bayang, tubuh, telapak belakang, benda, jari depan, lalu kusen dekat. Kunci bayangan kontak ke penerima. Pecah kabut di belakang dan depan bila subjek menembusnya. Setelah koreksi gabungkan bagian yang selalu bergerak bersama.

Lukis warna lokal dahulu. Tentukan sumber utama dan benda yang menahannya. Bandingkan luas bidang terang sebelum dan sesudah perubahan emosi. Saat rasa aman hilang, jaga identitas warna kulit sambil menyusutkan bidang hangat ke tepi. Saat bukti terbaca, buka tepi atau perluas sorotan. Cek ulang dalam abu-abu. Bila aksen hanya mengandalkan rona, bantu dengan bentuk atau gerak. Matikan [penyatu warna](gaya.md#cahaya-dan-emosi) sementara untuk memastikan bayangan lokal sudah menjelaskan volume. Letakkan label informasi di atas penyatu.

Tempelkan motif besar pada lukisan benda atau titik permukaan. Butir penyatu mengikuti kedalaman 1. Hindari pola kuat di penyatu ketika latar dan depan bergerak jauh berbeda. Uji [batas lapisan](gerak.md#kunci-sasaran) serta [perbandingan wilayah](periksa.md#bandingkan-dua-wilayah) sebelum mengulang teknik satu bab.
