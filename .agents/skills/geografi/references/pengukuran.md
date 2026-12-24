# Catatan pengukuran Geografi

Berkas ini memuat metode dan angka referensi. Aturan produksi ada di [panduan](panduan.md). Angka di sini menggambarkan video yang diukur dan bukan target.

## Konvensi

- Frame pertama bernomor F0. Pada 30 fps, satu frame berlangsung 1/30 detik.
- Titik (0, 0) berada di sudut kiri atas gambar 1080 × 1920 piksel.
- Interval `[awal, akhir)` mencakup frame awal dan mengecualikan frame akhir. Kolom `akhir_eksklusif` memakai aturan yang sama.
- Tulisan "F31 sampai F48" mencakup kedua ujungnya.

| Nomor | Video | Laporan |
|---|---|---|
| V1 sampai V5 | Nauru, Britania, Great Lakes, Belanda, Falkland | [Lima referensi awal](../../../../research/geografi/README.md#cakupan) |
| V6 sampai V9 | Tristan da Cunha, Laut Kaspia, Zona Waktu, Virginia | [Empat referensi tambahan](../../../../research/geografi/penyutradaraan/README.md) |
| V10 | Jungholz v01, produksi sendiri sebagai pembanding | [Laporan yang sama](../../../../research/geografi/penyutradaraan/README.md) |
| V11 sampai V13 | Florida, Dingo Fence, Halifax | [Analisis gerak dan suara](../../../../research/geografi/penyutradaraan/analisis.md) |

Video baru mulai dari V14.

## Audit lokasi dan akibat

1. Catat interval setiap adegan. Jika dua adegan bertumpang tindih, pakai frame saat fokus berpindah sebagai batas. Jumlah semua interval harus sama dengan jumlah frame video.
2. Tandai adegan sebagai peta jika bentuk wilayah atau jaringan rute terlihat dan lokasinya memengaruhi tindakan. Catat foto, diagram, dan dokumen secara terpisah.
3. Bagi jumlah frame peta dengan jumlah seluruh frame. Angka ini membandingkan dua versi. Angka ini tidak menilai kejelasan.
4. Matikan suara dan sembunyikan caption. Catat frame yang menunjukkan asal, perjalanan, kedatangan, dan akibatnya.
5. Pada setiap pergantian sudut, bandingkan arah gerak dengan satu patokan di kedua sisi potongan.
6. Untuk [perbandingan dua masa](panduan.md#bandingkan-dua-masa), catat tahun, proyeksi, dan sumber tiap peta. Ukur selisih posisi patokan. Jika selisihnya sebesar perubahan yang dijelaskan, jangan simpulkan jarak dari gambar itu.

Lihat [hasil audit antarversi](../../../../research/geografi/penyutradaraan/uji-versi.md) untuk contoh pengisian.

### Waktu trek dan gerak peta

Catat saat jalur langsung dikenali, kendaraan menyimpang, penghalang terlihat, kendaraan tiba, bunyi mesin mereda, dan penerima mendapat barang. Periksa letak kendaraan terhadap tujuan, bukan terhadap layar. Kendaraan yang tetap di tengah layar dapat terus bergerak di peta.

`audio at` menunjukkan waktu aktif trek dan pengaturan volumenya. Periksa puncak bunyi pada rekaman hasil render. Lihat [contoh uji sintetis](../../../../research/editing-decisions/README.md#pemeriksaan-di-fframes).

## Audit episode baru

Siapkan Python, NumPy, OpenCV, FFmpeg, dan ffprobe. Video harus berukuran 1080 × 1920 pada 30 fps dan memiliki audio. Jalankan dari akar repositori.

```sh
set -e
a=.agents/skills/geografi/scripts/audit
out=$(mktemp -d)
video=/jalur/ke/video-uji.mp4
nomor=14
python3 "$a/banding.py" "$out/banding" "$video" --start "$nomor"
python3 "$a/perspektif.py" "$nomor" "$video" > "$out/perspektif.csv"
```

`banding.py` mencatat perubahan gambar dan suara tiap frame serta kandidat caption. `perspektif.py` menguji perubahan perspektif setiap enam frame.

Jika jumlah kandidat jauh berbeda dari jumlah caption yang terlihat, periksa cuplikan PNG. Geser area pencarian dengan `--offset` sesuai posisi caption. Contohnya, median tepi atas caption V9 berada di y = 1339 dan memerlukan geseran delapan piksel ke atas. Koordinat dalam [tabel frasa](../../../../research/geografi/penyutradaraan/frasa.csv) tetap mengacu pada layar penuh. Awan, bayangan, kompresi, dan gerak dapat memecah satu caption menjadi beberapa kandidat.

### Kamera dan huruf

Dari `perspektif.py`, ambil median `gerak_px` dan median nilai absolut `beda_skala_pp`. Kolom pertama mengukur perpindahan titik selama enam frame. Kolom kedua mengukur selisih perubahan skala antara bagian bawah dan atas gambar dalam poin persentase. Laporkan juga jumlah pasangan yang terlacak.

| Video | Pasangan terlacak | Gerak median (px) | Median selisih skala absolut (poin persentase) |
|---|---:|---:|---:|
| V11 Florida | 389 | 12,59 | 0,171 |
| V12 Dingo Fence | 235 | 6,97 | 0,044 |
| V13 Halifax | 245 | 22,07 | 0,040 |

Gerak objek memengaruhi hasil. Laut yang seragam dan potongan cepat mengurangi jumlah pasangan. Jangan gabungkan angka ini dengan perpindahan antarframe dari `banding.py`.

Pada V9, angka tahun membesar saat kamera mendekat. Pengukuran memakai piksel bernilai minimal 170 pada setiap kanal di x = 240 sampai 889 dan y = 0 sampai 649. Pada F600, bagian atas angka sudah terpotong.

| Frame | 570 | 576 | 582 | 588 | 594 | 600 |
|---|---:|---:|---:|---:|---:|---:|
| Lebar tinta, px | 217 | 249 | 300 | 374 | 470 | 583 |
| Tepi atas, px | 563 | 510 | 418 | 286 | 118 | 0 |

[Tabel perspektif](../../../../research/geografi/penyutradaraan/perspektif.csv) memuat V6 sampai V10. Video tidak menyimpan kedalaman huruf, panjang fokus lensa, atau posisi kamera asli.

## Pemeriksaan lima video awal pada 30 fps

Video Understanding mengembalikan 12.488 gambar pada 72 × 128 piksel. Seluruh waktu dan gambar cocok dengan hasil dekode sumber pada ukuran yang sama. [Data tiap frame](../../../../research/geografi/video-understanding.csv) merujuk ke [324 rentang aksi](../../../../research/geografi/gerak.csv) dan [89 bagian cerita](../../../../research/geografi/adegan.csv). Pembagian aksi merupakan interpretasi urutan gambar. Periksa benda kecil pada sumber 1080 × 1920.

| Sumber | Urutan yang diperiksa | Penggunaan |
|---|---|---|
| Nauru | F324 jawaban sudah terbaca. F330 kunci biru terlihat di antara tangan. F358 kunci masih terlihat. | Saat ucapan menjanjikan benda, sisakan waktu untuk melihat perpindahan benda. |
| Britania | F2447 empat angka. F2451 siluet putih. F2459 angka satu tegak. F2470 label satuan terlihat. | Saat mengganti satuan hitung, pertahankan garis pantai dan munculkan satuan sesudah angka. |
| Great Lakes | F954 lingkaran kecil. F962 tubuh orang terlihat utuh. F975 ukuran di kaki terbaca. | Perkenalkan pembanding sebelum tinggi air. |
| Belanda | Sorotan merah tampak pada F141 sampai F144, F149 sampai F151, lalu menetap sejak F155. | Pisahkan gerak coretan dari sorotan agar koreksi tetap jelas tanpa kedipan. |
| Falkland | F686 roti mengenai bendera Inggris. F704 bendera Prancis mulai tampak di kanan. | Tunda kemunculan pelaku selama gerak benda masih menjelaskan arah asalnya. |

Lelucon lempar telur muncul pada dua video. Irlandia melempar ke Inggris sekitar F1912 dan percikan muncul pada F1917 di video 2. Di video 5, Argentina mengangkat tangan lalu melempar telur ke pulau. Percikan muncul di F3047 dan telur utuh hilang di F3050. Pada kedua adegan, arah pandangan tokoh mendahului gerak benda. Tahan sasaran pada layar hingga akibatnya terbaca.

## Gerak dan suara yang bisa diperiksa

| Video | Waktu dan frame | Pengamatan | Arahan |
|---|---|---|---|
| 1. Nauru | 21,000 detik, F630 | Simbol jeda muncul sesudah penekanan jumlah pesawat. Piksel putih di area uji naik dari 34 menjadi 11.127. Level RMS naik dari -56,92 di F630 ke -30,17 dBFS di F631. | Biarkan pose akhir terbaca. Sisipkan bunyi setelah gambar berhenti. |
| 2. Britania | 11,767 sampai 11,900 detik, F353 sampai F357 | Siluet berubah pucat sebelum hitungan satu. Area putih mencapai 164.182 piksel pada F355 lalu tinggal 10.661 pada F357. | Pakai sorotan singkat untuk mengubah cara menghitung pada peta tetap. |
| 3. Great Lakes | 47,700 sampai 48,100 detik, F1431 sampai F1443 | Tepi atas lensa naik cepat, melambat lalu turun sedikit. Horizon menjadi fokus. | Masukkan sudut pandang baru lewat bingkai yang menghalangi peta. |
| 4. Belanda | 1,033 sampai 1,600 detik, F31 sampai F48 | Garis putih bergerak dari sisi kanan ke tengah. Tepi kiri berhenti di x 533. | Bandingkan dua cakupan sebelum menjelaskan mana yang lebih luas. |
| 5. Falkland | 71,200 sampai 71,300 detik, F2136 sampai F2139 | Caption bawah lenyap di F2136. Teks reaksi muncul di F2137. RMS melampaui -45 dBFS pada F2139 sesudah enam frame tenang. | Arahkan mata ke pembicara sebelum suaranya naik. |

[Detail 80 frame](../../../../research/geografi/detail.csv) menyimpan hasil pelacakan. [Semua frame](../../../../research/geografi/frames.csv) menyimpan level audio campuran. Kenaikan level tidak mengidentifikasi sumber bunyi. Posisi bunyi terhadap gambar mengikuti berkas akhir, termasuk kemungkinan selisih enkode.

### Dua lintasan terukur

| Video | Frame | Posisi dalam piksel |
|---|---|---|
| Great Lakes, tepi atas lensa | 1431, 1432, 1433, 1434, 1435, 1436, 1437, 1438, 1439, 1440, 1443 | y 1147, 858, 651, 518, 424, 362, 322, 301, 294, 294, 306 |
| Belanda, tepi kiri pembagi | 31, 33, 35, 37, 38, 39, 41, 43, 45, 48, 52 | x 1078, 1054, 995, 859, 767, 694, 608, 564, 543, 533, 533 |

Gunakan perpindahan relatif terhadap tinggi atau lebar kanvas. Pada video 4, langkah terlebar terjadi antara F37 dan F38, sebesar 92 piksel. Pada video 3, pergeseran pertama sebesar 289 piksel. Kurva ini mengukur tepi objek yang terlihat. Berkas akhir tidak mengungkap fungsi easing, jalur kamera asli atau pengaturan aplikasi penyunting.

## Caption

Periksa [15 frasa pembuka](../../../../research/geografi/caption.csv). Tiga frasa pertama tiap video berlangsung 16 sampai 44 frame per frasa dengan median 21 frame atau 0,70 detik. Hitungan memakai awal huruf samar sampai awal frasa berikutnya. Ketidakpastian sekitar satu frame saat huruf menyatu dengan latar. Kemunculan bertahap pada pembuka Nauru terlihat di F1 sampai F5.

| Video dan frame | Rentang x | Rentang y |
|---|---|---|
| Nauru F14 | 255 sampai 826 | 1347 sampai 1385 |
| Britania F909 | 392 sampai 686 | 1347 sampai 1385 |
| Great Lakes F222 | 400 sampai 678 | 1347 sampai 1385 |
| Belanda F867 | 348 sampai 725 | 1347 sampai 1396 |
| Falkland F162 | 314 sampai 765 | 1347 sampai 1395 |

Kotak ini membatasi piksel abu-abu bernilai minimal 232 pada area x 40 sampai 1039 dan y 1320 sampai 1409. Contoh dipilih saat latar tidak menghasilkan titik terang lain. Baris tanpa huruf berekor setinggi 39 piksel. Baris dengan huruf berekor setinggi 49 atau 50 piksel. Keduanya memakai ukuran font yang sama dan garis dasar di sekitar y = 1386. Perbedaan ini bukan rentang ukuran font. Nilai ini tidak mengidentifikasi nama atau ukuran font. Saat dialog di kantor Nauru, teks berpindah ke atas kepala. Saat dialog bendera di Falkland, teks berada di atas pulau.

Rentang antarkuartil (Q1 sampai Q3) lebar kandidat caption adalah 245 sampai 416 piksel pada V1 sampai V5, 262 sampai 429 piksel pada V6 sampai V9, dan 540 sampai 799 piksel pada V10. Median durasi stabil V1 sampai V5 adalah 19 frame. Durasi stabil lebih pendek daripada waktu tayang karena tidak mencakup saat huruf masih memudar.

V1 sampai V9 berbahasa Inggris. Jangan pakai jumlah kata atau durasinya sebagai target narasi Indonesia. Waktu caption Indonesia ada di [pengukuran Geoverum](../../geoverum/references/pengukuran.md#caption-berkotak-dan-hubungannya-dengan-aksi).

## Ukuran unsur gambar

| Contoh | Ukuran |
|---|---|
| V5 F725, menunjuk tempat kecil | Garis 3 px, titik 16 px, bendera 181 px |
| V1 F1015, menghitung layanan | Rumah 116 px dalam lingkaran 213 px |
| V5 F2180, percakapan | Dua badan selebar 360 dan 371 px, papan 218 × 78 px |
| V4 F48, dua peta | Pembagi 14 px di tengah |
| V4 F1540, koreksi | Tiga balon selebar 242, 292, dan 374 px. Teks biasa 27 px, koreksi 50 px |
| Judul pada V1, V3, dan V4 | Empat contoh setinggi 72, 79, 119, dan 121 px |
| Persentase pada V3 dan V5 | Dua contoh setinggi 80 dan 111 px |

Lihat [fokus](../../../../research/geografi/fokus.csv), [rincian](../../../../research/geografi/rincian.csv), [huruf](../../../../research/geografi/huruf.csv), dan [warna](../../../../research/geografi/warna.csv). Identitas font asli tidak diketahui.

## Campuran audio

| Video | LUFS terintegrasi | Puncak sejati, dBTP | Contoh jeda dengan RMS di bawah -45 dBFS |
|---|---:|---:|---|
| 1 | -14,1 | +0,2 | 11,700 sampai 12,367 detik, sebelum permintaan berikutnya |
| 2 | -14,5 | 0,0 | 45,133 sampai 45,500 detik, di sela komentar Wales |
| 3 | -14,7 | -0,8 | 34,300 sampai 34,767 detik, sesudah ilustrasi kedalaman |
| 4 | -14,5 | -0,8 | 49,600 sampai 49,967 detik, sebelum pertanyaan tentang Dutch |
| 5 | -14,6 | +0,2 | 37,267 sampai 37,900 detik, sebelum bantahan di kelas |

FFmpeg 7.1.6 mengukur trek AAC utuh dengan filter `ebur128=peak=true`. Median kelima video adalah −14,5 LUFS. Panduan memakai angka ini sebagai target awal. Tiga video mencapai 0 dBTP atau lebih, sehingga panduan meminta puncak di bawah −1 dBTP. RMS di bawah ambang berarti campuran pelan. Musik yang terdengar surut belum tentu berhenti total. Tanpa trek terpisah, pengaturan gain tiap sumber tetap tidak diketahui.

## Ulangi pengukuran lokal dari video sumber

Tiga CSV di bawah mengukur sumber lokal. Untuk mengulang pemeriksaan Video Understanding, ikuti [metode di laporan](../../../../research/geografi/README.md).

Pakai [ukur.py](../scripts/ukur.py) dan [detail.py](../scripts/detail.py) hanya untuk kelima sumber asli dalam urutan yang sama. Jalankan dari akar repositori dengan Python 3.12, PyAV 19.1.0 dan NumPy 2.5.5. Contoh ini mengasumsikan salinan lokal bernama 1.mp4 sampai 5.mp4 di direktori kerja. Ganti parameter dengan jalur sumber bila perlu.

```sh
dir=$(mktemp -d)
set -- 1.mp4 2.mp4 3.mp4 4.mp4 5.mp4
python .agents/skills/geografi/scripts/ukur.py "$dir" "$@"
python .agents/skills/geografi/scripts/detail.py "$@" > "$dir/detail.csv"
for file in frames.csv sumber.csv detail.csv
do
    diff -q "research/geografi/$file" "$dir/$file"
done
for file in "$@"
do
    ffmpeg -nostats -i "$file" -vn -af ebur128=peak=true:framelog=verbose -f null -
done
```

Skrip detail memakai jendela tetap sesuai adegan. Video 1, 2 dan 5 menghitung piksel terang pada kotak masing-masing. Video 3 melacak piksel biru paling atas di jalur tengah. Video 4 melacak piksel putih paling kiri di bawah caption. Periksa gambar ketika memakai sumber berbeda. Ukur ulang kotak sebelum menarik kesimpulan.

## Ulangi audit resolusi asli

[Audit 15 aspek](../../../../research/geografi/audit.md) memuat metode, keterbatasan dan contoh. Dua tabel tambahan mengukur seluruh frame asli 1080 × 1920 pada 30 fps. [Piksel](../../../../research/geografi/piksel.csv) mencatat perubahan gambar dan gerak tampak. [Pita](../../../../research/geografi/pita.csv) mendeteksi kandidat teks di area caption. Keduanya mengikuti indeks waktu Video Understanding. Tinjauan visual terperinci di resolusi asli menggunakan frame pilihan.

Jalankan dari akar repositori sesuai urutan V1 sampai V5. Pengukuran ini menggunakan Python 3.12, NumPy 2.5.5, opencv-python-headless 5.1.0.95, FFmpeg 7.1.6 dan faster-whisper 1.2.1. Langkah ucapan menggunakan model multibahasa small yang sudah tersedia di cache lokal, transkripsi bahasa Inggris, CPU int8 dan beam 3. Perubahan pustaka, decoder atau model dapat menggeser hasil. Skrip memeriksa puncak perubahan dan kecocokan kata pembuka sebelum memakai anotasi.

```sh
set -e
set -- 1.mp4 2.mp4 3.mp4 4.mp4 5.mp4
a=.agents/skills/geografi/scripts/audit
r=research/geografi
out=$(mktemp -d)
export PYTHONDONTWRITEBYTECODE=1
python "$a/piksel.py" "$out" "$@"
python "$a/pita.py" "$out" "$@"
python "$a/kandidat.py" "$out"
python "$a/scene.py" "$r" "$out"
python "$a/change.py" "$out"
python "$a/jenis.py" "$out" "$@"
python "$a/warna.py" "$out" "$@"
python "$a/bunyi.py" "$r" "$out" "$@"
for name in piksel pita kandidat tempo perubahan huruf warna ucapan sinkron
do
    diff -q "$r/$name.csv" "$out/$name.csv"
done
python "$a/bukti.py" "$r" "$@"
```

Simpan transkrip sementara `words*.csv` di luar Git. [Fokus](../../../../research/geografi/fokus.csv) dan [rincian](../../../../research/geografi/rincian.csv) merupakan anotasi visual dan irisan yang dipilih manual. Skrip tidak menebak ulang isi gambar. [Galeri](../scripts/audit/bukti.py) membaca tabel dalam repositori dan menyimpan PNG sumber beserta `research/geografi/bukti/index.html` secara lokal. Buka berkas HTML itu untuk menelusuri 221 gambar. Pilih ukuran untuk menampilkan kotak. Gunakan PNG asli untuk mengecek piksel di balik garis. Panah berpindah antargambar pilihan sehingga jarak waktunya bervariasi.
