# Riset visual Hypoverum

Empat video sejarah menggunakan ilustrasi kartun berlapis. Kontur gelap memisahkan siluet, sedangkan gradasi, bayangan berwarna, dan tekstur halus memberi kesan ruang. Pada jarak dekat, garis mata dan bentuk mulut lebih menonjol daripada anatomi hidung atau detail kulit. Latar bisa rumit, tetapi kontrasnya berkurang di belakang wajah.

**Gaya keempat video dapat ditiru di fframes dengan ilustrasi raster 2,5D dan kamera perspektif.** Pakai model 3D untuk tokoh dan objek yang perlu berputar, disentuh, atau saling menutupi dari beberapa sudut. [Panduan](../../.agents/skills/hypoverum/references/panduan.md#pilih-jalur-render) memuat syarat pemilihan jalurnya. Video akhir tidak mengungkap perangkat lunak, format aset, maupun cara pembuat mengatur lapisan.

Laporan ini membahas video pendek 9:16. Referensi mendatar dibahas dalam [laporan video panjang](video-panjang.md).

[Pengukuran](pengukuran.md) memuat metode dan batas interpretasi. [Data sumber](referensi.csv) memakai nomor yang sama dengan bagian berikut. [Panduan produksi](../../.agents/skills/hypoverum/references/panduan.md) memuat keputusan penyutradaraan.

## 01. The Deadliest War Was in Paraguay?!

- **00:00–00:09.** Pembuka berpindah dari tokoh dan suasana perang berwarna merah ke peta dengan papan angka. Perubahan skala menghubungkan akibat yang dialami orang dengan ukuran wilayah. Potret lukisan kemudian memberi identitas pada tokoh kartun.
- **00:30,0–00:32,8.** Pada 30,0 detik, tulisan miring berwarna menutupi sebagian tubuh. Pada 30,8 detik, teropong memenuhi bagian atas layar. Mata di balik lensa bergeser ke arah bendera yang muncul bergantian di atas peta. Hubungan antara tatapan dan tujuan lebih penting daripada animasi berjalan.
- **01:16,0 hingga akhir.** Sesudah gambar gelap, tokoh kecil berada di tepi tebing. Angka persentase bertambah di langit. Ruang kosong di atas tokoh berfungsi sebagai tempat data.
- **Penerapan.** Pisahkan tangan, teropong, pupil, meja peta, dan bendera. Kaitkan pupil dengan arah sasaran. Kurangi tulisan tambahan jika caption dan label harus dibaca bersamaan. Tampilkan tahun dan dasar perhitungan ketika menjelaskan persentase historis.

## 02. The Deadliest Sea Disasters

- **00:00–00:15.** Dua tokoh di air mengantar penonton ke lukisan berbingkai, pembawa cerita, lalu grafik. Bingkai menjadi penghubung antara peristiwa dan data. Angka kasus pertama menjadi pembanding untuk kasus berikutnya.
- **00:34,717.** Setelah gambar gelap yang menyisakan caption, kamera seolah menyapu kembali ke ruang pamer. Kata penghubung mengawali bagian baru.
- **00:55,0–00:57,8.** Kapal permukaan keluar ke kiri. Kapal selam muncul dari kanan dan jejak torpedo memanjang ke kiri. Ranjau dekat kamera bergeser lebih jauh daripada pegunungan. Pada cuplikan audio, narator menyebut kapal selam saat objek itu terlihat.
- **Penerapan.** Pisahkan langit, pegunungan, permukaan air, kapal, kapal selam, dan ranjau. Pertahankan garis air sebagai patokan. Uji gerak kamera dengan kapal diam terlebih dahulu agar perpindahan kapal tidak dihitung dua kali. Sisakan ruang antara caption dan lintasan objek.

## 03. Why Don't the Balkans Unite?

- **00:00–00:12.** Peta berpindah dari tangan tokoh ke tampilan wilayah. Percakapan pada layar ponsel kemudian mempersonifikasikan negara. Bentuk kepala tetap sederhana, sementara pola bendera dan arah pandang membedakan peran.
- **00:31,250–00:34,8.** Potongan langsung menghubungkan bendera terangkat dengan petak heksagonal. Pada 32,0 detik, tangan membawa bidak ke lingkaran. Pada 32,4 detik, bangunan telah muncul. Tangan keluar, lalu ikon ungu muncul saat narator membahas identitas. Petak tetap terlihat sepanjang perubahan.
- **00:50–00:57.** Meja pertemuan dan peta memberi dua sudut pandang terhadap hubungan antarkelompok.
- **Penerapan.** Gunakan satu koordinat untuk sasaran tangan, bidak, dan pusat bangunan. Tahan kamera saat ikon ditambahkan. Bedakan peta ilustratif dari batas historis dan beri keterangan pada dialog rekaan. Tambahkan nama singkat bila bendera saja sulit dikenali.

## 04. The Church Loved Torturing?!

- **00:00–00:09.** Dokumen, simbol, dan tokoh menjadi pengantar. Warna ungu dan emas memudahkan penonton mengenali tokoh yang sama saat sudut berubah.
- **00:12,0–00:14,8.** Tokoh membaca di depan dua orang lain. Pada 13,2 detik, tubuh menghadap penonton, tangan berpindah ke dada, dan latar mulai kabur. Nada suara berubah pada seruan. Reaksi terbaca dari perubahan siluet dan fokus meskipun posisi latar hampir sama.
- **00:35,300.** Ruang gelap berganti langsung menjadi langit cerah. Caption masih berlanjut beberapa frame. Menjelang akhir, bentuk benda tampil terpisah dalam panel bergaya permainan.
- **Penerapan.** Siapkan pose membelakangi kamera, pose tiga perempat, dan pose reaksi. Ganti pose ketika kepala berputar. Jaga keterbacaan ekspresi dengan meredupkan latar. Saat membahas korban, gunakan penyajian faktual dan hindari lelucon tentang penderitaan.

## Pilihan teknis untuk fframes

| Kebutuhan | Fasilitas yang tersedia | Pekerjaan yang masih diperlukan |
|---|---|---|
| Ilustrasi berlapis | [Texture::decode](../../fframes-three-d/src/texture.rs) dan [papan::gambar](../../scripts/aset-bersama/hypoverum/src/papan.rs) menerima tekstur untuk bidang transparan. | Siapkan PNG RGBA terpisah dengan cukup gambar di belakang objek yang bergerak. Pakai bahan tanpa pencahayaan tambahan jika bayangan sudah dilukis. |
| Akting | [Gerak dan Naskah](../../scripts/aset-bersama/hypoverum/src/gerak.rs) memberi acuan waktu dan pose. [Tokoh](../../scripts/aset-bersama/hypoverum/src/tokoh.rs) menyediakan tubuh dan titik genggam 3D. | Siapkan kelompok bidang dengan sendi bahu, siku, pergelangan, dan leher untuk tokoh ilustrasi. Gunakan [Boneka dan Jangkau](../../scripts/aset-bersama/hypoverum/src/lapis.rs) untuk rig tubuh bagian atas dan kontak dengan benda. Rig 3D tidak otomatis menggerakkan potongan PNG. |
| Wajah dan ucapan | [Suara::mulut](../../scripts/aset-bersama/hypoverum/src/bicara.rs) memberi nilai bukaan mulut. | Pilih tekstur mulut berdasarkan bukaan. Siapkan mata, pupil, alis, dan kelopak terpisah. [Tokoh::wajah](../../scripts/aset-bersama/hypoverum/src/tokoh.rs) masih merasterisasi [gambar SVG](../../scripts/aset-bersama/hypoverum/src/wajah.rs). |
| Ruang dan fokus | [Kamera](../../scripts/aset-bersama/hypoverum/src/kamera.rs), [Camera](../../fframes-three-d/src/camera.rs), bidang bertekstur, glTF dan bayangan. | Uji urutan transparansi, batas tekstur, dan perpotongan bidang. Gunakan model 3D untuk putaran yang memperlihatkan sisi baru. |
| Teks | [Kata](../../scripts/aset-bersama/hypoverum/src/caption.rs) menyimpan contoh pengaturan waktu dan tampilan. | Penggambar caption saat ini memakai SVG. Untuk jalur piksel, rasterisasi glif dari fon dan susun di atas RGBA setelah efek kamera. |
| Ekspor | [Renderer::render_pixels dan Pixels::to_straight_rgba](../../fframes-three-d/src/render/mod.rs) memberi akses langsung ke piksel. | Buat jalur ekspor RGBA ke encoder, lengkap dengan pengaturan waktu dan audio. API Video biasa mengembalikan Svgr. Efek film dan peralihan berbasis Svgr perlu diganti atau dilewati. |

Profil menggunakan tokoh 3D, model 3D, dan PNG berlapis untuk gambar utama. SVG tetap digunakan untuk ekspresi, grafik, penunjuk, caption, dan komposisi. [Contoh teluk](../../scripts/aset-bersama/hypoverum/examples/teluk.rs) memakai CLI biasa. Untuk produksi tanpa SVG sama sekali, gunakan jalur piksel. Jangan merasterisasi SVG lebih dahulu lalu menyebutnya bebas SVG.

## Uji kelayakan sebelum produksi

Buat satu adegan orisinal berdurasi enam detik. Pada dua detik pertama, tokoh membaca peta. Pada dua detik berikutnya, matanya beralih dan tangannya menempatkan penanda. Pada dua detik terakhir, tangan keluar dan tampilan peta berubah menjadi model kota. Angka ini adalah rancangan uji.

1. Putar tanpa caption. Periksa apakah penonton dapat mengenali sasaran dari tatapan dan gerak tangan.
2. Periksa frame sebelum, saat, dan setelah kontak. Penanda harus berhenti di tempat yang sama saat tangan terangkat.
3. Gerakkan kamera menyamping. Periksa apakah tepi lapisan, lubang di latar, atau garis terang pada bagian transparan terlihat.
4. Bandingkan versi kamera diam dan bergerak. Pilih yang membuat perubahan peta paling mudah dibaca.
5. Uji teks di layar ponsel dan dengarkan bunyi kontak tanpa musik. Pastikan penanda tidak tertutup teks.

## Batas analisis

Keempat video membahas sejarah. Sampel ini belum mewakili semua topik pendidikan. Pengamatan visual dan cuplikan suara mendukung keputusan penyutradaraan. Klaim sejarah, lisensi penggunaan ulang, dan kesamaan hasil render dengan referensi belum diverifikasi. Tidak ada aset video sumber yang disalin ke pustaka.
