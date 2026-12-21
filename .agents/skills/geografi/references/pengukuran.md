# Catatan pengukuran Geografi

Nomor V1 sampai V5 mengikuti urutan [lima referensi awal](../../../../research/geografi/README.md#cakupan). Frame pertama bernomor 0. Pada 30 fps, setiap frame berlangsung 1/30 detik. Titik (0, 0) berada di sudut kiri atas gambar berukuran 1080 × 1920 piksel. [Laporan lengkap](../../../../research/geografi/README.md) menjelaskan cerita dan metode pengukuran.

## Audit lokasi dan akibat

Catat frame awal setiap adegan dan frame pertama adegan berikutnya. Misalnya, interval `[0, 37)` mencakup F0 sampai F36. Saat dua adegan bertumpang tindih, gunakan saat fokus berpindah sebagai batas. Hitung setiap frame sekali dan cocokkan jumlahnya dengan jumlah frame dalam video.

Masukkan adegan ke kategori peta jika bentuk wilayah atau jaringan rute terlihat dan lokasi memengaruhi tindakan. Peta lama yang masih bisa dikenali juga termasuk. Catat sisipan bukti, diagram, dan foto latar secara terpisah. Bagi jumlah frame peta dengan jumlah seluruh frame. Gunakan persentase ini untuk membandingkan versi. Nilai kejelasan perjalanan secara terpisah.

Untuk [perbandingan dua masa](panduan.md#bandingkan-dua-masa), catat tahun yang digambarkan, tahun penerbitan, proyeksi, dan sumber tiap peta jika diketahui. Pada sudut dan skala yang sama, ukur selisih posisi patokan tetap di beberapa sisi batas. Bila selisihnya sebanding dengan pergeseran yang hendak dijelaskan, hindari kesimpulan tentang jarak dari gambar itu. Periksa kapan tahun, batas, dan tempat yang terdampak terlihat bersama.

Matikan suara dan sembunyikan caption. Periksa pembuka, setiap perpindahan, dan penutup. Tandai frame yang menunjukkan asal, perjalanan, kedatangan, dan akibatnya. Jika penonton sulit mengenali penerima barang, perbaiki adegan meskipun peta sudah mendominasi layar. Saat sudut berganti, periksa arah gerak terhadap satu patokan medan di kedua sisi potongan. Periksa posisi objek dan arah bayangannya. Saat cahaya berubah, bandingkan titik daratan yang sama sebelum dan sesudahnya dengan warna pada legenda. Sembunyikan nama wilayah. Jika bayangan tampak seperti batas baru, kurangi kontras relief atau pertegas garis batas. Tandai rute atau simbol yang hanya berfungsi sebagai ilustrasi. Lihat [indeks adegan referensi](../../../../research/geografi/penyutradaraan/adegan.csv).

[Catatan adegan Iquitos](../../../../research/geografi/penyutradaraan/ruang-iquitos.csv) membandingkan dua versi pada 30 fps. Perhitungan berikut memakai batas adegan yang ditandai secara manual.

| Versi | Frame peta | Penduduk | Pengiriman barang |
|---|---|---|---|
| v02 | 821 dari 1.326 (61,9%) | Pada F57, ikon warga muncul di atas foto tanpa penanda lokasi kota. | Pada F1216, kapal keluar dari bingkai dengan muatan yang masih utuh. |
| v03 | 1.224 dari 1.326 (92,3%) | Pada F54, ikon warga dan jumlah penduduk tampak di peta kota. | Pada F1185, kapal masih membawa tiga barang. Kapal mendekati warga pada F1206. Pada F1224, karung terakhir sedang berpindah ke darat. Pada F1236, ketiga barang sudah di darat dan kapal tampak kosong. |

Pada v02, peta muncul dalam interval `[0, 37)`, `[162, 632)`, `[706, 854)`, `[1003, 1076)`, dan `[1233, 1326)`. Sebanyak 24 dari 72 pasangan frame yang menunjukkan gerakan lolos uji perspektif. Hasil itu tidak menjelaskan apakah barang sampai ke warga. Periksa urutan pengiriman tanpa caption. Pada v03, dua sisipan di luar peta memperlihatkan cara merakit rumah besi dan wujud bangunan itu.

### Perubahan cakupan dan perspektif

Pisahkan cakupan geografis dari teknik render. Catat wilayah yang terlihat dan pertanyaan yang dijawab. Peta kawasan dan tampak dekat sama-sama bisa memakai kamera 3D. Untuk membandingkan dua versi, gunakan rekaman yang sama dan hitung durasi dengan batas adegan yang sama maknanya.

Pada contoh Märket berdurasi 1.584 frame, pembagian mengikuti jenis adegan yang aktif. Peta kawasan mencakup gerak mendekati selat. Tampak atas mencakup diagram pulau. Adegan di permukaan menampilkan karang, mercusuar atau kapal dengan model 3D. Huruf dan ikon yang muncul di atas gambar tidak membentuk adegan baru.

| Pengambilan gambar | Peta kawasan (frame) | Tampak atas pulau (frame) | Adegan di permukaan (frame) |
|---|---:|---:|---:|
| Kamera datar | 268 | 1.316 | 0 |
| Kamera perspektif dan tampak atas | 646 | 573 | 365 |

Pada pengambilan kedua, periksa kapan bagian mercusuar terpasang (00:21–00:22), kapan kedua bidang bisa dibandingkan (00:40) dan apakah kapal menutupi caption saat mendekat (00:46–00:47). Gunakan pertanyaan serupa pada episode lain. Pembagian waktu mengikuti kebutuhan cerita.

### Waktu trek dan gerak peta

Bandingkan dua versi perjalanan dengan narasi yang sama. Untuk rute memutar, catat kapan jalur langsung dapat dikenali, kapan kendaraan menyimpang, dan kapan penghalang terlihat. Putar tanpa garis rute. Jika penghalang baru terlihat setelah jalur pembanding keluar dari bingkai, uji sudut yang memuat keduanya. Catat kapan kamera berhenti, kendaraan tiba, bunyi mesin mereda, dan penerima mendapat barang. Periksa letak kapal terhadap dermaga saat kamera bergerak. Kapal yang tetap di tengah layar bisa terus mendekati tujuan. Jika arah layar berbalik, periksa urutan penanda yang dilalui sebelum menyimpulkan ada kesalahan.

Uji sintetis memakai peta skematis 360 × 640 piksel pada 30 fps. Kendaraan merah melintasi jembatan. Warna daratan berubah pada F36. Pada F35, F36 dan F37, pusat kendaraan berada di sekitar x = 175,5, 179,5 dan 183,5 piksel. Perpindahannya tetap empat piksel per frame. Gunakan titik yang sama pada kendaraan untuk memeriksa kesinambungan gerak saat lapisan peta berganti.

Satu nada menandai perjalanan. Trek mulai pada 0,225 detik, mencapai puncak pada 1,200 detik di F36 dan berakhir pada 2,175 detik. Perintah `audio at 224ms,225ms,1.2s,2.175s --json` membedakan dua waktu dalam F6. Pada 48.000 sampel per detik, trek belum aktif di sampel 10.752 dan mulai di sampel 10.800. Periksa puncak pada rekaman hasil render. Daftar trek hanya menunjukkan waktu aktif dan pengaturan volume.

Lihat [metode uji dan hasil pengukuran](../../../../research/editing-decisions/README.md#pemeriksaan-di-fframes). Kecepatan kendaraan dan bentuk nada hanya berlaku untuk uji ini.

## Audit episode baru

Jalankan perintah berikut dari akar repositori untuk video 1080 × 1920 dengan audio pada 30 fps. Ganti jalur contoh dengan jalur video yang akan diperiksa. Siapkan Python, NumPy, dan OpenCV. Pastikan FFmpeg dan ffprobe tersedia di `PATH`. Skrip pertama mencatat perubahan gambar dan suara tiap frame serta kandidat caption. Skrip kedua menguji perubahan perspektif setiap enam frame.

```sh
set -e
a=.agents/skills/geografi/scripts/audit
out=$(mktemp -d)
video=/jalur/ke/video-uji.mp4
python3 "$a/banding.py" "$out" "$video"
python3 "$a/perspektif.py" 1 "$video" > "$out/perspektif.csv"
```

[Audit pembanding](../../../../research/geografi/penyutradaraan/README.md) mencatat hasil lima video tambahan mulai V6. Opsi `--start 6` menentukan nomor awal. Opsi `--offset` menggeser area pencarian caption menurut urutan berkas. Periksa posisi caption pada video uji sebelum menentukan besar pergeseran.

Periksa cuplikan PNG jika jumlah kandidat jauh berbeda dari jumlah caption yang terlihat. Pada V9, median posisi tepi atas caption berada di y = 1.339 piksel. Area pencarian semula hanya mencakup dua rentang. Setelah area itu bergeser delapan piksel ke atas, skrip menemukan 75 kandidat. Koordinat dalam [tabel frasa](../../../../research/geografi/penyutradaraan/frasa.csv) tetap mengacu pada layar penuh. Awan terang, bayangan, kompresi, dan gerakan dapat membuat satu caption terhitung sebagai beberapa rentang.

### Kamera dan huruf

Pada keluaran `perspektif.py`, ambil median `gerak_px` dan median nilai absolut `beda_skala_pp` per video. Yang pertama mengukur perpindahan fitur selama enam frame. Yang kedua membandingkan perubahan skala di bagian atas dan bawah bidang uji, dalam poin persentase. Laporkan jumlah pasangan yang lolos. Bagian laut yang seragam, potongan cepat dan objek pada kedalaman berbeda bisa mengurangi jumlah pasangan yang terlacak.

| Video | Pasangan terlacak | Gerak median (px) | Median selisih skala absolut (poin persentase) |
|---|---:|---:|---:|
| Florida | 389 | 12,59 | 0,171 |
| Dingo Fence | 235 | 6,97 | 0,044 |
| Halifax | 245 | 22,07 | 0,040 |
| Märket, kamera datar | 228 | 7,71 | 0,005 |
| Märket, perspektif dan tampak atas | 172 | 15,14 | 0,206 |

Gerak objek ikut memengaruhi hasil. Sebuah kamera yang diam saat dua wilayah dibandingkan dapat memberi hasil yang lebih jelas. Periksa gambar sebelum mengubah kecepatan. Jangan gabungkan angka ini dengan perpindahan antarframe dari `banding.py`.

Pada V9, ukur angka tahun di area x = 240 sampai 889 dan y = 0 sampai 649. Pilih piksel dengan nilai minimal 170 pada setiap kanal warna. Pisahkan keempat digit dari salju di tepi layar. Ukur lebar dari tepi kiri digit pertama hingga tepi kanan digit terakhir. Pada F600, bagian atas angka sudah terpotong.

| Frame | 570 | 576 | 582 | 588 | 594 | 600 |
|---|---:|---:|---:|---:|---:|---:|
| Lebar tinta, px | 217 | 249 | 300 | 374 | 470 | 583 |
| Tepi atas, px | 563 | 510 | 418 | 286 | 118 | 0 |

Gunakan [tabel perspektif](../../../../research/geografi/penyutradaraan/perspektif.csv) untuk membandingkan V9 F588 sampai F594 dengan gerak kamera pada V6 F468 sampai F474, V7 F984 sampai F990, V8 F564 sampai F570, dan V10 F90 sampai F96. Lacak posisi angka dan permukaan tanah secara terpisah. Pengukuran ini hanya menunjukkan perubahan yang terlihat di layar. Video tidak memuat data kedalaman huruf, panjang fokus lensa, atau posisi kamera asli.

## Pemeriksaan lima video awal pada 30 fps

Video Understanding mengembalikan 12.488 gambar pada 72 × 128 piksel. Seluruh waktu dan gambar cocok dengan hasil dekode sumber pada ukuran yang sama. [Data tiap frame](../../../../research/geografi/video-understanding.csv) merujuk ke [324 rentang aksi](../../../../research/geografi/gerak.csv) dan [89 bagian cerita](../../../../research/geografi/adegan.csv). Pembagian aksi merupakan interpretasi urutan gambar. Periksa benda kecil pada sumber 1080 × 1920.

| Sumber | Urutan yang diperiksa | Kapan digunakan |
|---|---|---|
| Nauru | F324 jawaban sudah terbaca. F330 kunci biru terlihat di antara tangan. F358 kunci masih terlihat. | Saat ucapan menjanjikan benda, sisakan waktu untuk melihat perpindahan benda. |
| Britania | F2447 empat angka. F2451 siluet putih. F2459 angka satu tegak. F2470 label satuan terlihat. | Saat mengganti satuan hitung, pertahankan garis pantai dan munculkan satuan sesudah angka. |
| Great Lakes | F954 lingkaran kecil. F962 tubuh orang terlihat utuh. F975 ukuran di kaki terbaca. | Perkenalkan pembanding sebelum tinggi air. |
| Belanda | Sorotan merah tampak pada F141 sampai F144, F149 sampai F151, lalu menetap sejak F155. | Pisahkan gerak coretan dari sorotan agar koreksi tetap jelas tanpa kedipan. |
| Falkland | F686 roti mengenai bendera Inggris. F704 bendera Prancis mulai tampak di kanan. | Tunda kemunculan pelaku selama gerak benda masih menjelaskan arah asalnya. |

Lelucon lempar telur muncul pada dua video. Irlandia melempar ke Inggris sekitar F1912 dan percikan muncul pada F1917 di video 2. Di video 5, Argentina mengangkat tangan lalu melempar telur ke pulau. Percikan muncul di F3047 dan telur utuh hilang di F3050. Pada kedua adegan, arah pandangan tokoh mendahului gerak benda. Tahan sasaran pada layar hingga akibatnya terbaca.

## Gerak dan suara yang bisa diperiksa

| Video | Waktu dan frame | Pengamatan | Keputusan produksi |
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

Kotak ini membatasi piksel abu-abu bernilai minimal 232 pada area x 40 sampai 1039 dan y 1320 sampai 1409. Contoh dipilih saat latar tidak menghasilkan titik terang lain. Tinggi tinta bergantung pada huruf yang turun di bawah garis dasar. Nilai ini tidak mengidentifikasi nama atau ukuran font. Saat dialog di kantor Nauru, teks berpindah ke atas kepala. Saat dialog bendera di Falkland, teks berada di atas pulau.

## Campuran audio

| Video | LUFS terintegrasi | Puncak sejati, dBTP | Contoh jeda dengan RMS di bawah -45 dBFS |
|---|---:|---:|---|
| 1 | -14,1 | +0,2 | 11,700 sampai 12,367 detik, sebelum permintaan berikutnya |
| 2 | -14,5 | 0,0 | 45,133 sampai 45,500 detik, di sela komentar Wales |
| 3 | -14,7 | -0,8 | 34,300 sampai 34,767 detik, sesudah ilustrasi kedalaman |
| 4 | -14,5 | -0,8 | 49,600 sampai 49,967 detik, sebelum pertanyaan tentang Dutch |
| 5 | -14,6 | +0,2 | 37,267 sampai 37,900 detik, sebelum bantahan di kelas |

FFmpeg 7.1.6 mengukur trek AAC utuh dengan filter `ebur128=peak=true`. Angka puncak positif menjelaskan mengapa panduan memberi ruang lebih pada ekspor baru. RMS di bawah ambang berarti campuran pelan. Musik yang terdengar surut belum tentu berhenti total. Tanpa trek terpisah, pengaturan gain tiap sumber tetap tidak diketahui.

## Ulangi pengukuran lokal dari video sumber

Tiga CSV di bawah mengukur sumber lokal. Untuk mengulang pemeriksaan Video Understanding, ikuti [metode di laporan](../../../../research/geografi/README.md).

Gunakan [ukur.py](../scripts/ukur.py) dan [detail.py](../scripts/detail.py) hanya untuk kelima sumber asli dalam urutan yang sama. Jalankan dari akar repositori dengan Python 3.12, PyAV 19.1.0 dan NumPy 2.5.5. Contoh ini mengasumsikan salinan lokal bernama 1.mp4 sampai 5.mp4 di direktori kerja. Ganti parameter dengan jalur sumber bila perlu.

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
