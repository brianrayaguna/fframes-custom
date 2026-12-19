# Panduan produksi Geografi

Mulai dengan pertanyaan yang bisa dijawab lewat perubahan pada peta. Tentukan gambar penutup sebelum membuat gerak pembuka. Gunakan kanvas 1080 × 1920 pada 30 fps sebagai acuan. Sesuaikan koordinat jika resolusinya berubah.

## Pilih bentuk cerita

| Jika penonton perlu memahami | Susunan adegan | Contoh |
|---|---|---|
| Mengapa peristiwa aneh bisa terjadi | Tunjukkan tempatnya, mainkan akibatnya, lalu ungkap penyebabnya. Kembali ke benda yang memperlihatkan akibat terakhir. | Nauru. Permintaan pesawat mendahului penjelasan fosfat. |
| Bagaimana beberapa wilayah membentuk satu kesatuan | Tampilkan dua cara menghitung. Bangun ulang batas pada setiap keputusan. Hitung lagi pada akhir cerita. | Britania. Empat warna dan satu siluet. |
| Seberapa besar suatu besaran | Kenalkan satuan. Saat angka sulit dibayangkan, ubah ke pengalaman fisik. Kembali ke peta untuk menjelaskan dampak. | Great Lakes. Volume air menjadi tinggi air di kaki. |
| Mengapa dua istilah sering tertukar | Perlihatkan dua cakupan pada posisi kamera yang sama. Jelaskan tiap istilah dengan bukti yang berbeda. | Belanda. Provinsi menjelaskan Holland. Sejarah bahasa menjelaskan Dutch. |
| Mengapa pihak yang jauh bisa menguasai tempat tertentu | Perlihatkan jarak, perkenalkan pelaku, lalu ikuti pergantian kendali. Uji lagi arti jarak sesudah kronologi. | Falkland. Garis di globe kembali saat armada berangkat. |

Pertahankan urutan narasi yang sudah direkam. Bila naskah masih bisa diubah, letakkan pertanyaan lanjutan tepat setelah jawaban yang memicunya. Di Nauru, pertanyaan sumber uang baru muncul setelah penonton melihat pemborosan. Di Belanda, sebutan penduduk menunggu sampai cerita nama wilayah selesai.

## Arahkan perhatian

- Buka pada gambar yang sedang melakukan sesuatu. Mundur dari tulisan yang terlalu besar untuk memperlihatkan wilayahnya, atau ikuti garis pantai menuju tempat yang dicari. Lewati kartu judul terpisah.
- Untuk pulau kecil, beri titik atau panah ketika daratan masih sulit dikenali. Setelah bentuk pulau terbaca, ganti penunjuk dengan nama. Simpan paling sedikit satu acuan posisi saat mengubah skala.
- Pertahankan sudut kamera untuk membandingkan batas. Jika satu wilayah terpecah, ubah isi tiap poligon sambil mempertahankan garis pantainya. Jika dua tempat berjauhan, mundur sampai keduanya terlihat sebelum menggambar jalur.
- Saat narator menyebut daftar, tambahkan objek sesuai urutan ucapan. Tahan objek sebelumnya jika penonton harus menghitung. Ganti satu per satu jika objek menempati posisi yang sama.
- Pindah ke foto, ruang kartun atau pandangan mata ketika peta tidak bisa menunjukkan pengalaman orang. Kembali lewat benda atau bentuk yang tadi terlihat. Di Great Lakes, lensa turun dan membuka kembali peta dalam badai.
- Saat tokoh berdialog, tetapkan sisi masing-masing. Geser ke penutur berikutnya pada giliran bicara. Tahan kamera pada reaksi penting meski narator mulai kalimat berikutnya.

## Bedakan lapisan gambar

Gunakan citra permukaan bertekstur, laut gelap dan relief yang masih terlihat di bawah warna wilayah. Beri garis tipis pada batas yang perlu dibandingkan. Pasangkan warna dengan nama, ikon atau pola. Jangan mewajibkan satu warna untuk satu makna di semua episode.

| Lapisan | Perlakuan |
|---|---|
| Permukaan dan batas | Gerakkan bersama kamera. Gunakan geometri yang sesuai dengan tahun cerita. |
| Nama, ikon dan rute | Ikat titik asal ke koordinat peta. Batasi pertumbuhan huruf saat kamera mendekat. Tahan ujung rute pada titik tujuan. |
| Pembanding dan angka | Pertahankan satuan di dekat nilai. Gunakan kuning untuk angka kunci jika kontrasnya cukup. Samakan proyeksi dan skala saat membandingkan luas. |
| Masa lalu atau ilustrasi | Gunakan peta kertas ketika narasi berpindah ke dokumen atau istilah lama. Gunakan bidang berkisi ketika siluet perlu dibandingkan tanpa latar. |
| Caption narator | Pertahankan posisi terhadap layar saat peta bergerak. Jangan ikut memutar caption. |

Periksa keterbacaan pada latar salju, awan, permukiman dan garis batas. Pindahkan label peta atau tambahkan bayangan gelap jika dua teks bertumpuk. Pada simulasi, nyatakan asumsi dalam ucapan atau label. Bedakan elevasi permukaan, genangan saat ini dan risiko banjir.

## Atur gerak pada 30 fps

Gunakan [contoh per frame](pengukuran.md) sebagai titik awal. Tentukan waktu tiba berdasarkan kata yang harus dipahami. Hitung mundur untuk memulai gerak.

- Untuk dua cakupan wilayah, geser pembagi dari tepi ke pusat. Contoh Belanda menempuh 17 interval frame. Mulai pelan, percepat saat melintasi bidang kosong, lalu perlambat sebelum berhenti.
- Untuk berpindah ke sudut pandang orang, gerakkan bingkai masuk dengan cepat. Pada contoh lensa, tepi atas naik 853 piksel dalam delapan interval lalu sedikit turun. Tahan horizon selama narator membandingkan dua pemandangan.
- Untuk pergantian pembicara, percepat lintasan melintasi latar. Kurangi kabur gerak sebelum kata utama terbaca. Pada Nauru, amati frame 557 sampai 568.
- Untuk reaksi singkat, hentikan gerak latar dan munculkan teks langsung. Untuk daftar, pakai gerak masuk konsisten. Hindari gerak memantul pada nama yang perlu dibaca sambil menghitung.
- Pertahankan satu gerak kamera selama beberapa caption bila pertanyaan tetap sama. Potong saat sudut pandang, tempat, waktu atau jenis bukti berubah.

Di fframes, simpan bentuk peta dan jalur sebelum render. Letakkan permukaan, batas dan penanda dalam satu grup transformasi. Pisahkan caption layar. Gunakan keyframe posisi terukur jika kurva standar menggeser waktu tiba. Ukur teks dengan font yang ikut dikirim dalam proyek.

## Tulis caption dan dialog

Gunakan huruf sans serif putih dengan bayangan gelap. Mulai di tengah horizontal, sekitar x 540 dan y 1370 untuk pusat huruf. Tinggi tinta pada contoh sekitar 39 sampai 50 piksel. Sesuaikan ukuran font lewat hasil render. Gunakan huruf tebal atau serif yang lebih besar untuk nama, tahun dan judul peta.

Bagi caption berdasarkan satuan makna yang diucapkan. Sampel pembuka memuat satu sampai lima kata. Jaga kata depan bersama tempatnya dan angka bersama satuannya. Beri waktu tambahan untuk nama panjang dalam bahasa Indonesia. Masukkan frasa dengan kenaikan opasitas singkat sekitar empat frame. Pastikan kata lama hilang saat frasa baru masuk.

Letakkan ucapan tokoh di dekat penutur. Kosongkan jalur caption narator selama tokoh mengambil alih. Jika narator mengomentari pose yang dibekukan, teks tokoh boleh bertahan selama kedua teks terbaca. Lihat Nauru sekitar detik 22. Hindari tiga salinan kalimat yang sama pada peta, dialog dan caption.

## Arahkan suara dan humor

Baca pertanyaan dengan jeda sebelum alternatif terakhir. Tekankan kata yang mengubah arti, seperti jumlah, nama baru atau penolakan. Saat daftar panjang, pertahankan tempo dan beri jeda sebelum kesimpulan. Untuk rekaman yang sudah jadi, ikuti napas penutur.

Gunakan musik rendah selama penjelasan. Turunkan atau hentikan ketika tokoh menyela. Masukkan kembali saat narator kembali ke bukti. Tempatkan desir pada perpindahan cepat, bunyi benturan saat objek bersentuhan, dan bunyi lingkungan selama akibatnya terlihat. Dengarkan ulang tanpa gambar untuk memastikan konsonan tetap terdengar.

Pilih lelucon yang memperjelas hubungan. Naikkan permintaan bertahap bila persoalannya pemborosan. Beri ekspresi pada wilayah bila ia bereaksi terhadap keputusan tetangganya. Jika sebuah benda akan disebut lagi, perlihatkan cukup lama pada kemunculan pertama. Tandai dialog rekaan sebagai dramatisasi bila berisiko terbaca sebagai kutipan sejarah. Lewati lelucon jika mengaburkan korban atau ketidakpastian.

## Uji sebelum menyerahkan

1. Putar tanpa suara. Pastikan lokasi awal, perubahan utama dan jawaban akhir bisa ditunjuk. Jika arah rute ambigu, tampilkan asal lebih dahulu.
2. Dengarkan tanpa gambar. Pastikan pertanyaan mendapat jawaban dan perubahan penutur terdengar. Periksa efek terhadap kata penting.
3. Lihat frame sebelum, saat dan sesudah gerakan tercepat. Cari lompatan posisi, label tertutup, batas bergeser dan teks ganda.
4. Periksa pada ukuran ponsel. Bandingkan nama, angka, proyeksi, tahun dan legenda dengan sumber yang relevan. Pastikan status yang diperdebatkan punya atribusi.
5. Ukur campuran akhir. Mulai sekitar -14,5 LUFS terintegrasi. Sisakan ruang puncak di bawah -1 dBTP pada hasil enkode. Pertahankan ujung kata dan ekor efek suara.
