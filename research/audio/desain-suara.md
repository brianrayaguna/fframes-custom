# Supaya kata, aksi, dan suasana sama-sama terdengar

Audit fframes · 31 Desember 2026 · mesin `74c40f2e` · tiga episode bernarasi dan satu kontrol tanpa narasi

Di Koper Jenewa, gabungan efek pesawat, dentum dan sapuan lebih keras daripada narator saat ia mengucapkan "mulai berdatangan". Musik saat itu sudah 10 LU di bawah narasi. Kalau kita hanya mengecilkan musik, gemuruh pesawat masih bisa menutupi kalimat tentang landasan.

Dengarkan [cuplikan tiap episode](#uji-dengar) atau lihat [hasil uji sistem produksi](#uji-sistem-produksi). Untuk mencoba sendiri, ikuti [urutan produksi](#urutan-produksi-yang-disarankan) dan [langkah pemeriksaan](#pemeriksaan-audio). Bagian [metode dan batas](#metode-dan-batas) menjelaskan cara menghitung hasilnya. Ekspor asli tetap utuh.

## Kenyaringan tiga episode

Ketiga MP4 mendekati target masing-masing. Untuk menemukan efek yang menutupi satu suku kata, kita perlu memeriksa potongan yang lebih pendek.

LUFS menyatakan kenyaringan. Nilai −15 LUFS lebih keras daripada −25 LUFS. Selisih keduanya 10 LU. Satuan dBTP menyatakan puncak sejati, termasuk perkiraan puncak di antara sampel.

| Episode dan profil | Target lokal | MP4 akhir | Puncak AAC | Median narasi di atas musik | Median narasi di atas seluruh latar |
|---|---:|---:|---:|---:|---:|
| Koper Jenewa v01 · Geoverum | −14,5 LUFS | −14,58 LUFS | −1,82 dBTP | 9,6 LU | 4,1 LU |
| Laron v01 · Flofarana | −14 LUFS | −14,37 LUFS | −1,56 dBTP | 13,9 LU | 11,9 LU |
| Kulkas Dua Pot v04 · Hypoverum | −15 LUFS | −14,75 LUFS | −2,06 dBTP | 11,4 LU | 10,1 LU |

Seluruh latar di sini berarti hasil penjumlahan gelombang musik, efek dan suasana. Median dihitung pada jendela 400 ms yang sama waktunya di kedua sisi perbandingan. Kolom musik hanya memakai jendela dengan musik terukur. Nilai ini berbeda dari mengurangi dua rata-rata sepanjang film. [Data episode](audit-episode.csv) dan [rincian waktu](audit-waktu.csv).

### Jika hanya satu kelompok suara dikecilkan

Dalam setiap simulasi, saya mengecilkan satu kelompok suara 4 dB dan membiarkan kelompok lain tetap sama. Alat menandai potongan saat selisih narasi terhadap latar kurang dari 6 LU. Pada Koper, 68,1% potongan narasi aktif masuk dalam daftar itu. Potongan ini saling tumpang tindih, jadi angka 68,1% tidak bisa dipakai untuk menghitung jumlah kata yang gagal dipahami.

| Episode | Asli | Efek −4 dB | Musik −4 dB | Suasana −4 dB |
|---|---:|---:|---:|---:|
| Koper | 68,1% | 51,6% | 57,4% | 64,8% |
| Laron | 11,3% | 5,2% | 8,8% | 11,3% |
| Kulkas | 12,2% | 8,2% | 5,1% | 11,8% |

Di Koper, mengecilkan efek memberi perubahan terbesar. Meski semua efek sudah turun 4 dB, lebih dari separuh potongan masih perlu diperiksa. Di Laron, beberapa efek pendek mendekati kenyaringan narasi meski musiknya pelan.

Di Kulkas, mengecilkan musik paling banyak mengurangi benturan jika kita mengukur seluruh frekuensi. Hasilnya berbeda pada pita 1 sampai 4 kHz. Ketika efek dikecilkan, jumlah blok yang didominasi latar turun dari 53 menjadi 24. Ketika musik dikecilkan, jumlahnya hanya turun menjadi 51. [Lihat simulasi lengkap](audit-simulasi.csv).

### Geoverum · Koper Jenewa

- Episode ini memakai 195 penempatan klip, termasuk 16 klip suasana. Beberapa efek yang terdengar pelan saat diputar sendiri bisa menutupi narasi saat berbunyi bersamaan.
- **14,30–14,70 detik.** Di sekitar "mulai berdatangan", narasi −15,39 LUFS sesaat, efek −11,00, musik −25,47 dan gabungan latar −10,86. Padahal jarak narasi ke musik sendiri sudah 10 LU. Di [susunan suara](../../projects/koper-jenewa/src/suara.rs#L187) ada dua lintasan pesawat, dentum dan sapuan. Sesudahnya, 13 ketukan mulai dalam rentang kurang dari 0,6 detik. Karena puncaknya berdekatan, mencoba menaikkan seluruh narasi akan mengubah banyak bagian yang tidak memerlukannya.
- Pada versi awal, [fungsi hit](../../scripts/aset-bersama/pustaka/src/suara.rs) mengurangi waktu aksen dari frame sasaran sebelum pemanggil memasang laju. Bila nilai 1,36 detik pada flyby adalah aksen asli, pada laju 0,8 aksen tiba 1,70 detik setelah mulai. Selisihnya 340 ms atau sekitar 10 frame dari sasaran. Dengarkan berkas untuk memastikan aksen yang terdengar memang jatuh pada waktu itu.
- **37,5–37,9 detik.** Suara mobil dan efek berhenti berada dekat pertanyaan. Narasi −20,1, suasana −16,4 dan latar total −14,5 LUFS sesaat. Coba turunkan mesin mobil menjelang pertanyaan. Pertahankan jeda berikutnya bila memang menjadi tanda perubahan arah cerita.

### Flofarana · Laron

- [Trek musik](../../projects/laron-flofarana/src/suara.rs#L107) memasang gain −11,5 dB dan ducking **+8 dB**. [Mixer](../../fframes/src/audio_mix.rs#L479) mengalikan kedalaman bertanda dengan bobot 0–1. Selama rentang narasi, gain tersebut menjadi −3,5 dB sebelum fade. Pengukuran musik dengan dan tanpa ducking menghasilkan −28,26 dan −36,26 LUFS. Tanda positif benar-benar mengangkat musik. Menggantinya langsung dengan −8 membuat musik turun **16 dB** dibanding hasil sekarang. Tetapkan ulang level dasar bersama kedalamannya.
- Pada **22,60–23,00 detik**, dua ketukan kayu mendekati level narasi. Di sini narasi unggul 2,32 LU terhadap latar. Memotong musik saja tidak banyak membantu. Beberapa gesekan kain memakai berkas sampai akhir, termasuk klip 17,11–30,86. Periksa bagian yang benar-benar berbunyi, lalu pilih potongan kain sesuai gerak.
- Puncak narasi di **27,037 detik** mencapai +6,40 dBFS pada jalur float sebelum pembatas master. Sampel float bisa melampaui 0 tanpa langsung terpotong. Puncak sejati MP4 akhir masih di bawah −1 dBTP. Pembatas master bekerja pada gabungan semua suara sehingga satu serangan vokal dapat ikut menarik musik dan efek turun. Uji terpisah di bawah mengukur besarnya.

### Hypoverum · Kulkas Dua Pot

Untuk menjaga gaya Hypoverum yang ekspresif dan sinematik, coba hentikan dengung kulkas tepat saat sakelar berbunyi. Ketika lampu padam dan Adi mengangkat tangan ke pipi, tunggu sampai penonton melihat reaksinya sebelum musik masuk kembali. Untuk versi komedi, coba tambahkan satu aksen pendek saat ekspresinya berubah. Narator tetap berbicara wajar.

- [Musik episode](../../projects/kulkas-dua-pot/src/suara.rs#L35) menggunakan lima bagian dari empat komposisi, masing-masing berupa campuran penuh. Ada empat perpindahan dalam 62,25 detik. Mengganti melodi sekaligus tekstur ruang dapat membuat penonton merasa masuk ke lokasi baru padahal masih mengikuti satu penjelasan.
- **41,30–42,10 detik.** Musik pertama berakhir di 41,31 dan berikutnya mulai 42,12. Suasana berakhir di 40,8 dan mulai lagi di 44,2. Kalimat "Tapi jujur" muncul pada 41,36. Saat itu hampir hanya narator yang terdengar. Pada versi B, musik tetap berhenti, tetapi suara ruangan berlanjut. Dengarkan apakah perubahan itu memperjelas atau justru mengurangi penekanan pada kalimat berikutnya.
- Ada enam penurunan latar minimal 300 ms di 9,4–9,7, 21,0–21,4, 26,7–27,1, 27,5–27,8, 41,3–42,1 dan 42,9–43,3. Pertahankan yang membangun pertanyaan atau komedi. Pada tiga MP4 tidak ditemukan hening master 300 ms dengan kriteria yang sama.
- [Panduan Hypoverum](../../.agents/skills/hypoverum/references/panduan.md#susun-suara) sebelum pembaruan menyarankan narasi −15, musik −24 dan ducking bawaan −12 dB. Dalam kondisi stabil ini bisa mendekati −36 LUFS untuk musik, sekitar 21 LU di bawah narasi. Episode ini sendiri sudah memakai ducking −4 dB. Bedakan aturan tertulis dari nilai yang benar-benar dipakai.

## Uji dengar

Setiap berkas memutar A, hening 0,70 detik, lalu B. Tiga uji campuran memakai A hasil render ulang pengaturan asli dan B eksperimen. Keduanya memakai sumber dan waktu narasi yang sama. Saya menyetarakan kenyaringan per cuplikan ke sekitar −17 LUFS untuk perbandingan. Selisih maksimal 0,02 LU. Ini level berkas uji. Target ekspor tetap mengikuti proyek. WAV hanya tersedia di ruang kerja lokal.

| Dengarkan | Posisi B di WAV | Yang dibandingkan | Hasil ukur sebelum pembatas dan penyesuaian dengar |
|---|---:|---|---|
| [Koper · lintasan jet](../../projects/koper-jenewa/tinjauan/audit-audio-20261231/koper-jenewa-AB.wav) | 5,38 detik | Apakah kalimat tentang landasan tetap jelas dan jet masih terasa besar? | Pada 14,30–14,70, selisih narasi terhadap latar berubah dari −4,53 menjadi +3,07 LU. Masih layak ditinjau. |
| [Laron · kertas dan kayu](../../projects/laron-flofarana/tinjauan/audit-audio-20261231/laron-flofarana-AB.wav) | 8,18 detik | Apakah musik lebih mudah diikuti, dua ketukan tetap terbaca, dan kata sesudahnya utuh? | Musik naik 2 dB. Pada 22,60–23,00 keunggulan narasi naik dari 2,32 menjadi 5,89 LU. |
| [Kulkas · pergantian kalimat](../../projects/kulkas-dua-pot/tinjauan/audit-audio-20261231/kulkas-dua-pot-AB.wav) | 7,18 detik | Apakah "Tapi jujur" terasa lebih menyatu atau kehilangan penekanan? | Pada 41,40–41,80 latar dari hampir hening menjadi −36,64 LUFS sesaat. Dua penurunan latar di dalam cuplikan hilang menurut kriteria audit. |

Detail perlakuan B, agar bisa dicoba ulang dengan [data per cuplikan](audit-ab.csv).

- **Koper 11,96–16,64.** Turunkan lintas 8 dB, flyby 12, dentum 6, sapuan pendek 9, sapuan panjang 4 dan musik 1,5. Sisakan ketukan ke-1, 7, 13 pada level 3 dB lebih rendah. Sepuluh lainnya turun 90 dB. Posisi waktu tetap agar hasil menguji kepadatan dan level.
- **Laron 17,08–24,56.** Setel ulang musik ke gain +1,5 dan ducking −3. Kecilkan balik kertas 5 dB, goresan kedua dan keempat 7, sapuan 3, dentum 4 dan dua ketukan 5. Batasi gesekan kain sekitar 1,12 detik dengan fade akhir 180 ms. Ini percobaan gabungan, sehingga manfaat tidak bisa dinisbatkan kepada satu perubahan.
- **Kulkas 38,80–45,28.** Perpanjang suasana tajuk dari 40,80 ke 44,75. Tambah gain bagian itu 8 dB dan bagian berikutnya 5, hujan serta cangkir masing-masing 2. Pertahankan waktu musik. Dengarkan juga tumpang tindih mulai 44,20.

### Dua percobaan khusus narator

**[Kompresi Laron](../../projects/laron-flofarana/tinjauan/audit-audio-20261231/kompresi-AB.wav)** · 24,67–30,55 · B mulai 6,58 detik · keduanya −18,00 LUFS. Saya hanya mengubah waktu serang kompresor dari 10 menjadi 2,5 ms. Pada seluruh episode, narasi tetap −14,41 LUFS sebelum pembatas. Puncak float turun dari +6,40 ke +2,30 dBFS. Penurunan kenyaringan terbesar antara campuran tanpa dan dengan pembatas dalam jendela 400 ms turun dari 6,90 ke 3,11 LU. Ini selisih hasil ukur dua sinyal, bukan pembacaan gain sesaat pembatas. Dengarkan awal kata "Ikutin". Apakah konsonannya masih jelas? Pilihan lain ialah menurunkan hanya awal suku kata yang melonjak sebelum kompresor.

**[Tempo Kulkas](../../projects/kulkas-dua-pot/tinjauan/audit-audio-20261231/tempo-ABC.wav)** · kalimat sama, tanpa latar dan tanpa pengolahan timbre · A 1,30×, B 1,15× mulai 3,68 detik, C 1,00× mulai 7,75 detik. Sekitar −20 LUFS per potongan. Rubber Band R3 memproses langsung dari WAV sebelum percepatan. Dengarkan bunyi "jujur", pemisahan kata dan istilah "zeer pot". Satu kalimat tidak cukup untuk memilih kecepatan seluruh episode.

Semua sumber narasi diperpendek sekitar 23% lewat pemutaran 1,30×. Durasi Koper berubah dari 67,47 ke 51,90 detik, Laron 53,71 ke 41,31 dan Kulkas 80,90 ke 62,23. [Pengukuran sumber dan narasi hasil olah](audit-narasi.csv) juga menunjukkan bahwa rentang dinamika tengah narasi Koper menyempit dari 7,3 ke 4,0 LU sesudah pengolahan. Jangan otomatis menambah kompresi ketika narasi terasa jauh.

## Ilmu yang bisa diterapkan

| Dasar | Implikasi untuk produksi |
|---|---|
| [ITU-R BS.1770-5](https://www.itu.int/rec/R-REC-BS.1770-5-202311-I/) mendefinisikan pengukuran loudness dan puncak sejati. [EBU Tech 3341](https://tech.ebu.ch/docs/tech/tech3341.pdf) membedakan sesaat 400 ms, pendek 3 detik, dan terintegrasi. [EBU R128 s2](https://tech.ebu.ch/publications/r128s2) membahas distribusi streaming. | Pakai 400 ms untuk menemukan benturan, 3 detik untuk pergerakan frasa dan satu program penuh untuk pengiriman. Target profil adalah keputusan lokal. Angka akhir tidak membuktikan ucapan bisa diikuti. |
| [Torcoli dkk., JAES 2019](https://aes.org/publications/elibrary-page/20711.pdf) menguji 22 pendengar dengan pendengaran normal. Untuk komentar dokumenter, penulis menyarankan jarak minimal sekitar 10 LU terhadap musik dan 15 LU terhadap suasana saat ducking. Kelompok nonahli rata-rata menyukai jarak 4 LU lebih besar daripada ahli. | Gunakan sebagai **titik awal uji frasa**. Ukur selisih yang terjadi setelah pengolahan. Angka 10 LU tidak berarti menetapkan ducking −10 dB pada setiap materi. Eksperimen itu tidak menetapkan batas untuk benturan, komedi, ponsel, atau semua pendengar Indonesia. |
| [Penelitian tentang pemahaman cerita dan kejelasan dialog](https://link.springer.com/article/10.1007/s10209-020-00741-8) membahas peran bunyi sesuai kepentingan naratif, termasuk manfaat beberapa efek latar depan bagi penonton. | Tandai kata dan bunyi yang membawa bukti. Misalnya suara ketukan rongga dapat membantu memahami rayap. Pertahankan bunyi itu, kecilkan bunyi pendukung di sekitarnya, lalu tanyakan apa yang dipahami pendengar. |
| [Studi preferensi laju dengar](https://pubmed.ncbi.nlm.nih.gov/10363042/) menemukan pengaruh tingkat kesulitan dan laju pada daya ingat serta perbedaan preferensi antarkelompok usia. | Uji laju dengan nama, angka, kata serapan, dan kalimat sebab-akibat. Jangan menyimpulkan 1,30× selalu buruk. Kunci tempo sebelum menyelaraskan gambar, kata, dan aksi. |
| [Shure tentang rekaman suara](https://content-files.shure.com/Pubs/introduction-to-home-recording-and-podcasting/homerecording-podcasting.pdf#page=17) membahas jarak, pantulan ruang dan hembusan udara. | Bandingkan dua posisi mikrofon memakai kalimat yang sama. Jaga posisi kepala, gunakan penyaring letupan dan arah sedikit menyamping. Pilih dengan level disetarakan. Rekam suasana ruang kosong untuk menyambung suntingan. |
| [Praktik penataan dialog dan latar iZotope](https://izotope.com/community/blog/6-tips-for-mixing-in-surround) menjelaskan pengurangan frekuensi latar saat dialog hadir. | Bila suara tetap berbenturan setelah pilihan dan waktu efek dibenahi, coba potongan kecil pada bagian spektrum yang bersaing. Bandingkan kualitas suara ketika narator diam. Ini saran praktik dari vendor, bukan bukti bahwa suatu plugin diperlukan. |
| [Panduan penyuntingan suara film](https://filmsound.org/AudiopostFAQ/audiopostfaq.htm), [spotting](https://izotope.com/community/blog/mixing-audio-for-video-part-1-getting-started), [Berklee tentang fungsi musik](https://online.berklee.edu/takenote/5-film-scoring-concepts-to-know-for-your-first-movie-score/) dan [Walter Murch tentang transisi](https://www.filmsound.org/murch/interview-with-walter-murch.htm) menjelaskan keputusan kreatif dalam pascaproduksi. | Tentukan apa yang berubah dalam cerita sebelum memilih berkas. Bunyi dapat mendahului perpindahan visual atau bertahan melewatinya. Musik membawa perubahan emosi, sementara bunyi tindakan membantu penonton mengenali bahan, bobot dan jarak. |

## Urutan produksi yang disarankan

### 1. Dengarkan narasi tanpa latar

1. Putar sumber dan versi olah pada kenyaringan setara, tanpa teks. Tuliskan kata yang sulit ditangkap. Jika sumber sudah menyamarkan nama atau akhir kata, minta pengucapan ulang bagian itu bila memungkinkan. Berkas bersih yang terdengar terburu-buru perlu suntingan tempo atau kalimat.
2. Jika suara direkam sendiri, ambil 10–20 detik suara ruangan. Uji jarak kira-kira sejengkal dan sedikit lebih dekat sambil menjaga arah mikrofon. Pilih rekaman yang sedikit memantul, jelas pada P/T/S dan memiliki ruang aman saat penekanan. Simpan WAV asli jika tersedia. Mengubah MP3 ke WAV tidak mengembalikan informasi yang hilang.
3. Rapikan klik, hembusan dan suku kata yang melonjak dengan perubahan volume lokal sebelum kompresi. Pertahankan napas yang membantu pengucapan. Sambungkan potongan pada tekstur ruang serupa dengan fade pendek. Bila ada dengung, tangani sumber atau frekuensinya dahulu. Pengurangan derau agresif bisa merusak ekor kata.
4. Mulai dari pengaturan netral. Uji high-pass 60–90 Hz hanya jika ada gemuruh. Koreksi frekuensi yang mengganggu sebelum menambah kejernihan. Coba kompresi ringan 2:1, attack 8–20 ms dan release 80–160 ms. Cari pengurangan sekitar 2–4 dB pada frasa keras sebagai percobaan. Jika satu bunyi S menusuk, tangani bagian itu atau pakai de-esser selektif. Hindari menumpulkan seluruh rekaman. Nilai ini resep untuk uji awal, bukan kewajiban tiap profil.
5. Setelah tempo disetujui, jalankan `just transkrip` pada WAV yang benar-benar dipakai. Tandai kata yang membawa informasi seperti "40 hektare", "sarang" dan "zeer pot". Perlakukan timestamp hasil pengenalan sebagai petunjuk. Sesuaikan dengan gelombang dan pendengaran, terutama jika caption ditahan melewati jeda.

### 2. Tentukan urutan perhatian

Buat satu baris untuk setiap perubahan makna atau aksi penting. Hindari pencatatan per kata yang tidak punya keputusan audio. Contoh lembar kerja berikut memakai episode yang diuji.

| Waktu | Yang harus tertangkap | Suara yang memimpin | Yang memberi ruang | Alasan keluar atau bertahan |
|---|---|---|---|---|
| Koper 12,76–16,64 | Jet butuh landasan lebih panjang | Jet sebentar lalu narator | Sisakan satu lintasan utama, sederhanakan ketukan | Ekor jet boleh bertahan selama kata kunci tetap utuh |
| Laron 17,08–24,56 | Petunjuk ada di dalam bangunan | Narator lalu ketukan kayu | Goresan sekunder dan bunyi kain | Suasana malam tetap menghubungkan kertas ke tembok |
| Kulkas 38,80–45,28 | Penurunan suhu ada batasnya | Angka, jeda, lalu penjelasan | Melodi masuk sesudah istilah | Suasana lokasi dapat bertahan melewati pergantian musik |

Saat pot menyentuh meja, bisakah pendengar mengenali keramik dan memperkirakan berat pot dari bunyinya? Coba satu efek dahulu. Jika benturannya sudah jelas tetapi bunyinya terlalu cepat hilang, tambahkan resonansi. Jika bunyi menutupi ucapan, pendekkan bagian sebelum atau sesudah kontak. Teruskan bunyi yang sama saat kamera berganti sudut. Untuk benda yang jauh, coba kecilkan volume dan kurangi frekuensi tinggi. Sesuaikan pantulan dengan ruangan. Periksa apakah benda masih bisa dikenali dalam mono.

Untuk memilih musik, dengarkan narasi bersama suara lingkungan. Tambahkan bas dan harmoni, lalu coba masukkan perkusi atau melodi saat aksi berubah. [Koleksi lokal](../../scripts/aset-bersama/audio/README.md) berisi 12 komposisi dengan empat lapisan per karya. Mulai semua lapisan pada posisi sumber yang sama. Pertahankan keseimbangan aslinya. Hindari memutar versi utuh bersama lapisannya. Saat narator menyebut angka, coba hilangkan satu instrumen tanpa memutus lagu. Jika lagu sulit dikenali pada volume yang nyaman, coba ganti aransemen sebelum menaikkan gain.

Menurut [audit pustaka](README.md), paket baru memuat 40 efek dan 8 latar sintetis. Coba gunakan efek sintetis untuk tanda grafis. Untuk kayu, kertas, air, keramik dan suara ruangan, bandingkan rekaman berlisensi dengan bunyi sintetis pada kenyaringan yang sama. Periksa apakah pendengar mengenali bahan tanpa gambar dan apakah jarak bunyi sesuai dengan adegan. Catat jenis ruang, variasi, waktu aksen, durasi bunyi setelah kontak dan izin penggunaan di katalog. Hasil audit belum cukup untuk menyimpulkan bahwa semua aset perlu diganti.

### 3. Jaga agar ucapan terdengar jelas

- Jika efek menutupi awal atau akhir kata penting, coba geser efek 80 sampai 150 ms. Jika kontak harus tetap sinkron, ubah volume, warna atau durasi bunyi. Hitung awal klip dalam detik dengan rumus `waktu kontak − (waktu aksen sumber − offset sumber) / laju`. Jika hasilnya negatif, lewati bagian awal sumber yang mendahului video.
- Ukur musik dan suara lingkungan secara terpisah, lalu dengarkan keduanya bersama narasi. Coba tempatkan musik 10 sampai 14 LU dan suara lingkungan 15 sampai 20 LU di bawah narasi pada frasa yang sama. Sesuaikan selisih itu dengan kebutuhan adegan. Untuk efek singkat, dengarkan apakah aksinya jelas dan kata di dekatnya masih terdengar.
- Jika irama hilang saat musik dikecilkan, kurangi hanya instrumen yang menutupi ucapan. Coba turunkan latar 1 sampai 3 dB pada pita lebar di sekitar 2 sampai 5 kHz. Bandingkan dengan versi tanpa EQ. Di pengeras suara kecil, periksa apakah berat benda masih bisa dikenali saat subbas sulit terdengar.
- Saat jeda antarkata hanya 300 ms, pertahankan volume musik agar tidak naik turun mengikuti napas. Jika jeda berlangsung sekitar satu detik atau lebih, coba naikkan musik 2 sampai 4 dB. Mulai kecilkan lagi 100 sampai 200 ms sebelum frasa berikutnya.
- Catat apa yang berhenti saat jeda. Jika lokasinya sama, teruskan rekaman suara lingkungan. Jika lokasi berubah, coba mulai suara lokasi baru 100 sampai 300 ms sebelum gambar berganti atau pertahankan suara lokasi lama 200 sampai 500 ms sesudahnya. Jika pertanyaan perlu diikuti keheningan, catat alasannya dan tandai jeda latar itu dengan `--hening` saat audit.

### 4. Uji pemahaman dan kesan pendengar

Acak urutan A dan B pada uji pendengar selanjutnya. Berkas di sini berurutan tetap untuk memudahkan pemeriksaan. [ITU-R BS.1116](https://www.itu.int/dms_pubrec/itu-r/rec/bs/R-REC-BS.1116-3-201502-I%21%21PDF-E.pdf) memberi dasar uji dengar terkendali. Protokol ringkas ini tidak setara dengan uji laboratorium ITU.

1. Untuk penyaringan awal, coba 5–8 pendengar berbahasa Indonesia yang belum hafal naskah. Bagi urutan A/B secara seimbang. Untuk uji pemahaman, gunakan jawaban setelah pemutaran pertama sebelum pendengar belajar dari pengulangan.
2. Putar tanpa teks di ponsel pada volume nyaman yang tetap. Tanyakan "Apa yang harus diperpanjang?", "Di mana sarangnya?", "Apa nama alat itu?". Minta pendengar menyebut bunyi aksi dan bagian yang terasa putus. Catat pula usaha mengikuti ucapan dan kesan alami pada skala 1–5.
3. Ulangi dengan gambar, kemudian cek earphone, stereo dan mono. Dengarkan versi AAC. Bila bunyi terdengar kuat di earphone dan hilang di ponsel, cari detail menengah yang mewakili aksi. Bila versi tanpa gambar jelas tetapi bersama gambar membingungkan, kurangi jumlah pesan yang bersamaan.
4. Pilih campuran yang mempertahankan kata kunci dan identitas aksi, dengan usaha dengar lebih rendah. Bila respons berimbang, pertahankan versi lebih sederhana. Ulangi di beberapa episode sebelum menjadikan selera satu pendengar sebagai aturan profil.

## Pemeriksaan audio

### Perintah untuk memeriksa satu adegan

Jalankan perintah berikut dari direktori proyek. Contoh ini memeriksa lintasan jet di Koper. Untuk episode lain, sesuaikan waktu dan nama berkas.

```sh
cargo run --release -- timeline
cargo run --release -- audio at 14.3s,14.57s,15.3s --json
cargo run --release -- audio render 11.96s..16.64s -o tinjauan/jet.wav
cargo run --release -- audio analyze --waveform tinjauan/gelombang-jet.png
ffmpeg -hide_banner -nostats -i output/koper-jenewa-v01.mp4 -vn -af loudnorm=print_format=json -f null -
```

Gunakan nilai `input_i` dan `input_tp` dari langkah terakhir. Daftar trek aktif tidak menunjukkan seberapa kuat isi berkas pada detik tersebut. Dengarkan potongan yang melewati batas perubahan, lalu periksa campuran penuh. [Referensi CLI](../../skills/fframes-video/references/audio.md#check-the-mix).

Pada ketiga episode asli, satu klip narasi mengisi hampir seluruh video. Dengan penanda `.voice()`, [mixer](../../fframes/src/audio_mix.rs#L317) meredam musik sepanjang klip, termasuk saat narator diam. [Setelan bawaan](../../fframes/src/audio_map.rs#L213) untuk peredaman musik adalah −12 dB. Waktu serangnya 200 ms, waktu tahannya 300 ms dan waktu pulihnya 800 ms. Mixer menyatukan jeda hingga 800 ms.

Untuk mengikuti jeda bicara, gunakan `p.narasi` pada satu rekaman utuh. Memotong dan menormalkan setiap frasa secara terpisah bisa mengubah dinamika dan memutus napas. Saat menguji perubahan musik, pertahankan posisi pemutaran sumber di kedua sisi potongan.

[Normalisasi trek](../../fframes/src/audio_effects.rs#L295) memerlukan satu blok 400 ms. Efek sangat pendek bisa melewatinya tanpa perubahan gain. Catat puncak, waktu aksen dan energi sekitar kontak, lalu bandingkan dengan aksi serupa di konteks campuran. Jangan mengandalkan satu angka LUFS untuk klik 50 ms.

### Prioritas pengembangan bersama saat audit awal

| Urutan | Usulan untuk fframes | Tanda bahwa hasilnya berguna |
|---|---|---|
| 1 | Kelompokkan trek menjadi narasi, musik, efek dan suasana. Bedakan aksi utama dan aksen pendukung. Buat keluaran empat kelompok sebelum limiter, ditambah master, sambil mempertahankan kendali ducking. | Jumlah empat kelompok sama dengan campuran mentah dalam toleransi float. Membisukan narasi untuk audit tidak mengubah level musik. |
| 2 | Tambahkan laporan per frasa ke pemeriksaan audio. Tampilkan lima benturan terberat, kata sekitar, trek penyumbang, puncak pra-pembatas dan penurunan latar yang belum diberi alasan. Peringatkan nilai ducking positif. | Uji dengan tiga contoh di laporan. Peringatan menunjuk pesawat, ketukan, dan jeda "Tapi jujur". Hening bertanda sengaja tetap dipertahankan. |
| 3 | Pisahkan jadwal ducking dari klip suara. Gunakan waktu kata, koreksi dengan energi rekaman, kelompokkan per frasa dan berikan kendali manual. Simpan satu jalur gain halus per kelompok. | Musik bertahan di sela kata, bisa naik pada jeda panjang dan turun sebelum kata baru. Tepi render pendek sama dengan potongan render utuh setelah memperhitungkan fade. |
| 4 | Buat tombol atau perintah untuk membandingkan sumber, narasi olahan, master, dan simulasi mono dengan volume yang disetarakan. Simpan hasil analisis aset berdasarkan isi dan parameter pemrosesan. | Ukur menit kerja per episode, jumlah render video ulang dan waktu menemukan benturan. Tambahkan EQ dinamis hanya jika uji pendengar tetap menunjukkan masalah setelah tiga tahap pertama. |

Selama percobaan, render audio saja. Pada Mac dengan memori terbatas, olah narasi sekali dan campur tiap kelompok per blok. Pertahankan keadaan filter antarblok. Simpan ringkasan energi tiap 100 ms. Simpan audio PCM lengkap hanya bila perlu. Audit awal merender audio beberapa kali untuk memisahkan kelompok suara. Waktu pemrosesan itu belum bisa dipakai untuk menilai kecepatan alur produksi.

Untuk mengukur waktu kerja, mulai dengan Koper lalu pilih satu episode baru per profil. Catat waktu sejak aset siap sampai campuran disetujui dan jumlah ekspor penuh. Untuk menilai hasilnya, catat kata yang salah didengar, aksi yang dikenali dan versi yang dipilih pendengar. Bandingkan dengan episode sejenis. Data saat ini belum mendukung klaim peningkatan "100 kali".

## Uji sistem produksi

Saya menguji [modul produksi](../../scripts/aset-bersama/audio/README.md#campuran-episode) dengan kode trek dan aset ketiga episode di direktori sementara. Saya mengikuti [panduan bersama](../../.agents/bersama/audio.md) dan menyesuaikan beberapa adegan secara terpisah. Perintah `audio stems` mengekspor empat kelompok suara dan master. Saya memakai FFmpeg untuk menyimpan master sebagai AAC-LC stereo 48 kHz, 384 kbps dalam berkas M4A. Saya tidak merender ulang gambar.

Persentase berikut menunjukkan seberapa sering narasi aktif kurang dari 6 LU di atas seluruh latar. Setiap potongan berlangsung 400 ms. Angka ini membantu memilih bagian yang perlu didengar ulang. Angka ini tidak menunjukkan berapa kata yang salah didengar.

| Profil | Potongan yang ditandai pada versi asli | Potongan yang ditandai pada versi uji | Blok berisiko pada 1 sampai 4 kHz, versi asli | Blok berisiko pada 1 sampai 4 kHz, versi uji |
|---|---:|---:|---:|---:|
| Geoverum | 68,1% | 19,7% | 200 | 109 |
| Flofarana | 11,3% | 9,9% | 12 | 12 |
| Hypoverum | 12,2% | 8,1% | 53 | 49 |

Pada pita 1 sampai 4 kHz, alat menghitung blok 100 ms ketika latar menyamai atau melebihi narasi. Di Flofarana, jumlahnya tetap 12 meski persentase potongan yang ditandai pada seluruh frekuensi menurun.

### Hasil pengukuran campuran uji

Tiga kolom pertama setelah nama profil menunjukkan median selisih kenyaringan narasi terhadap tiap latar. Untuk musik dan suasana, perhitungan hanya mencakup bagian saat kelompok itu melebihi −50 LUFS sesaat. Penurunan master adalah selisih terbesar antara jumlah keempat kelompok sebelum pembatas dan hasil sesudahnya.

| Profil | Musik, LU | Suasana, LU | Seluruh latar, LU | Penurunan master, LU | AAC, LUFS | Puncak AAC, dBTP |
|---|---:|---:|---:|---:|---:|---:|
| Geoverum | 13,4 | 18,0 | 8,9 | 0,14 | −15,06 | −2,01 |
| Flofarana | 13,6 | 20,2 | 11,2 | 1,03 | −14,62 | −1,89 |
| Hypoverum | 13,3 | 20,0 | 11,2 | 1,57 | −15,26 | −2,03 |

### Mengapa setelannya berubah

Pada percobaan pertama, saya menempatkan musik 12 LU di bawah narasi Flofarana dan 11 LU di bawah narasi Hypoverum. Ambang kompresor saat itu −16 dB dengan waktu serang 10 ms. Alat menandai 14,7% potongan Flofarana dan 16,1% potongan Hypoverum. Keduanya lebih tinggi daripada versi asli.

Pada percobaan berikutnya, saya mengatur musik 13 LU di bawah narasi. Saya menempatkan suara lingkungan 18 LU di bawah narasi Geoverum, 20 LU untuk Flofarana dan 19 LU untuk Hypoverum. Saya juga mengubah ambang kompresor menjadi −19 dB dan waktu serang menjadi 8 ms. Karena beberapa setelan dan adegan berubah sekaligus, hasil di tabel tidak bisa menjelaskan pengaruh setiap perubahan secara terpisah.

### Cara mengulang uji

Mulai dari trek asli. Gunakan waktu kata dari narasi yang sudah disunting. Untuk Laron, buat ulang transkripsi dengan TinyASR. Pasang tapis lolos tinggi 72 Hz sebelum `p.narasi`. Gunakan `p.musik` dan `p.suasana` tanpa gain atau efek lama. Pertahankan posisi, offset dan fade. Gunakan gain master 0 dB dan ambang pembatas asli.

Saya memakai `duck_eq` sebesar −3 dB untuk uji ini. Pengaturan tersebut bersifat opsional di modul produksi.

| Trek | Frekuensi | Q |
|---|---:|---:|
| Musik | 2.800 Hz | 0,85 |
| Suasana | 2.400 Hz | 0,8 |
| Sapuan panjang dan pendek, kain, desir, jaket, kawanan dan kepak | 2.500 Hz | 0,8 |

Nomor trek berikut dimulai dari nol.

- **Geoverum.** Turunkan efek 5 dB. Turunkan trek 34, 113 dan 115 sebanyak 5 dB lagi. Tempatkan ulang trek 114 dengan `p.kontak("flyby.wav", 437, 1.36, 0.8, 0.)` pada gain −20 dB. Di antara trek 151–163, pertahankan 151, 157 dan 163. Redam sisanya 90 dB. Tinjau akhir kalimat pada 51,6 detik dan jeda 38,2–38,6 detik.
- **Flofarana.** Turunkan efek 2 dB, lalu trek 42, 49 dan 50 sebanyak 3 dB lagi. Terapkan `ride(27.01..27.11, -4., 0.015)` sebelum kompresi narasi. Dengarkan kata "jauh" pada 21,9 detik bersama bunyi kain dan sapuan.
- **Hypoverum.** Turunkan efek 1 dB. Perpanjang suasana trek 12 sampai 44,75 detik. Jeda sekitar "Tapi jujur" tidak lagi ditandai. Empat jeda sekitar 21–28 detik perlu diperiksa sesuai maksud adegan. Dengarkan juga akhir kata "dalam" pada 34,3 detik.

**Berkas tinjauan lokal.** Setiap cuplikan mono memutar campuran lama, narasi olahan, lalu campuran baru dengan sasaran −20 LUFS dan pemisah 0,7 detik. Versi stereo lengkap dan laporan ada di direktori yang sama. Berkas ini disimpan di Mac di luar Git.

| Episode | Cuplikan mono | Campuran baru mulai | Stereo | Laporan |
|---|---|---:|---|---|
| Koper | [12–17 detik](../../projects/_tinjauan-audio/geoverum/dengar.wav) | 11,4 detik | [AAC](../../projects/_tinjauan-audio/geoverum/master.m4a) | [JSON](../../projects/_tinjauan-audio/geoverum/laporan.json) |
| Laron | [17–24 detik](../../projects/_tinjauan-audio/flofarana/dengar.wav) | 15,4 detik | [AAC](../../projects/_tinjauan-audio/flofarana/master.m4a) | [JSON](../../projects/_tinjauan-audio/flofarana/laporan.json) |
| Kulkas | [39–45 detik](../../projects/_tinjauan-audio/hypoverum/dengar.wav) | 13,4 detik | [AAC](../../projects/_tinjauan-audio/hypoverum/master.m4a) | [JSON](../../projects/_tinjauan-audio/hypoverum/laporan.json) |

Ketiga episode juga dipakai untuk memilih setelan. Uji kembali dengan episode baru dan pendengar yang belum mengenal naskah. Ukur waktu kerja, pemahaman serta kesan alami secara terpisah.

## Metode dan batas

- Sumber berupa [Koper](../../projects/koper-jenewa/output/koper-jenewa-v01.mp4), [Laron](../../projects/laron-flofarana/output/laron-flofarana-v01.mp4) dan [Kulkas](../../projects/kulkas-dua-pot/output/kulkas-dua-pot-v04.mp4). [Lima Pulau](../../projects/lima-pulau-geoverum/output/lima-pulau-geoverum-v01.mp4) hanya kontrol akhir tanpa narasi, −14,41 LUFS dan −1,60 dBTP. Durian tidak dipakai karena narasi, musik dan efek sumbernya sudah menyatu. Sampel ini mengungkap kondisi episode, bukan nilai rata-rata profil.
- FFmpeg 9.1 mengukur MP4 setelah AAC dengan filter loudnorm. Render pembanding memakai AudioMap dari masing-masing sumber Rust dan aset asli melalui MediaDirectory, 48 kHz stereo. Koper 1.604 frame pada 30 fps, gain master −0,9 dB. Laron 1.270 pada 30 fps dan Kulkas 3.735 pada 60 fps, master 0 dB. Ceiling limiter masing-masing −2, −2 dan −2,1 dBFS. Korelasi sampel stereo render ulang dan AAC terdekode pada panjang yang sama adalah 0,9979, 0,9995 dan 0,9997. Kecocokan ini mendukung penggunaan render ulang untuk diagnosis, tanpa menganggap keduanya identik.
- Tiap kelompok dirender lewat AudioMixer yang sama. Kelompok lain diturunkan hingga gain −180 dB, dengan status voice dan rentang tetap aktif. Pembatas dimatikan untuk pengukuran kelompok. Hanya uji musik tanpa ducking yang menonaktifkan ducking. Di Koper, suasana mencakup klip pesawat awal, angin, kendaraan dan ruang pada indeks 3–18 dari nol. Di Laron hanya latar malam. Di Kulkas meliputi tajuk, hujan kaca dan ruang AC. Semua aksi lain termasuk kawanan dan gerogotan masuk efek. Klasifikasi ini memengaruhi simulasi per kelompok.
- Untuk CSV, terapkan filter K pada kedua kanal, jumlahkan energi kanal per 100 ms. Untuk M, ambil rata-rata empat blok berurutan dan hitung −0,691 + 10 log10(energi). Geser 100 ms. Untuk I gunakan gerbang −70 LUFS dan gerbang relatif −10 LU. Angka yang sangat kecil di bawah atau sama dengan −100 disajikan kosong. Penghitungan mandiri dan FFmpeg dapat berbeda sedikit. Gunakan angka FFmpeg untuk pengiriman.
- Di audit waktu, jendela aktif berarti narasi M ≥ −30 LUFS. Ini pendekatan energi, dapat mencakup napas atau ujung jeda. Bandingkan dengan musik pada M > −50. Selisih = M narasi dikurangi M latar pada jendela yang sama. Jika latar hampir hening, kolom selisih dikosongkan dan jendela tidak ditandai berisiko. Menggeser ambang aktivitas ke −25 dan −35 menghasilkan persentase risiko 68,0–68,1 untuk Koper, 10,4–11,5 untuk Laron dan 11,0–12,6 untuk Kulkas. Peringkat tetap.
- Analisis tambahan memakai bandpass Butterworth parameter orde 3 di 1–4 kHz, energi stereo per 100 ms tanpa bobot K, ambang energi suara −40 dB relatif terhadap kuadrat skala penuh satu kanal. Blok dihitung jika energi latar menyamai atau melebihi narasi. Ini petunjuk tumpang tindih spektrum. Pengujian tidak mengukur persentase kata yang hilang, ambang pendengaran, atau keterpahaman secara langsung.
- Jeda latar dan master diukur pada tiga blok K 100 ms berturut-turut atau lebih di bawah −45, tanpa penghalusan 400 ms. Penjumlahan mono (L+R)/2 mengubah energi rata-rata seluruh program sekitar −0,15 dB untuk Koper, −0,06 untuk Laron dan −0,003 untuk Kulkas relatif rerata energi dua kanal. Efek lokal masih bisa hilang. Pemeriksaan ini tidak mewakili speaker ponsel fisik.
- CSV narasi membandingkan WAV sebelum percepatan, sesudah percepatan dan jalur olahan sebelum limiter. Dua kanal identik untuk perbandingan. Hitung sampel dengan nilai absolut ≥0,99995 pada satu kanal dan lebar persentil 90–10 untuk jendela M di atas I dikurangi 15 LU. Ini ukuran internal, berbeda dari LRA. Pada CSV A/B, kolom WAV mengukur keluaran sesudah trim, kolom M mengukur kelompok sebelum trim dan limiter. Tiap ujung potongan diberi fade 20 ms.
- Kelima contoh memakai rekaman dan aset lokal yang sudah ada. Tidak ada musik baru. Belum ada uji dengar manusia terkontrol atau penilaian pada ponsel fisik terhadap versi percobaan. Penilaian estetika, kealamian, dan kesukaan pendengar masih terbuka.
