# Mengubah narasi menjadi gambar

Bagi kalimat ketika pelaku, sudut pandang, sebab, bukti atau emosi berubah. Jika dua klausa masih menerangkan objek yang sama, lanjutkan aksi dalam satu ruang. Jika sebuah kata benda tidak mengubah yang perlu diketahui penonton, pertahankan fokus.

## Daftar adegan

Tulis perubahan yang harus terbaca dan alasan pemilihan bukti di catatan proyek. Simpan waktu eksekusi di kode adegan. Gunakan hasil `Rangkaian::batas()` untuk mengisi nomor frame saat meninjau gambar.

| Waktu dan kata | Sebelum dan sesudah | Bukti, aksi dan waktu terbaca | Kamera dan cahaya | Teks dan bunyi |
|---|---|---|---|---|
| F0 sampai F47, "Pintu gudang itu terbuka." | Penonton mengira kiriman aman. | Daun pintu menyingkap lantai. Sembunyikan ujung ruangan di balik kusen. | Setinggi mata penjaga. Ikuti garis cahaya hangat pada lantai. | Engsel mulai di F8, saat daun pintu bergerak. Pertahankan angin luar. |
| F48 sampai F95, "Tapi semua karungnya hilang." | Harapan berganti curiga. | Pada "hilang" di F72, kusen melewati bekas karung di debu. Sisakan tali putus. | Hentikan gerak di jejak. Pertahankan arah cahaya. Turunkan saturasi isi gudang. | Lepas ketukan menjelang F72. Biarkan angin dan napas terdengar. |
| F96 sampai F143, "Ada yang memotong talinya." | Kehilangan kini tampak disengaja. | Potong ke ujung serat yang rata. Arah pandang penjaga menyambung ke detail itu. | Pandangan miring dari atas. Tonjolkan tepi serat terhadap lantai gelap. | Pertahankan ruang gudang. Hindari bunyi gunting karena tindakan terjadi sebelumnya. |

Gunakan waktu contoh hanya untuk mempelajari urutannya. Ganti seluruh isi berdasarkan rekaman. Catat sumber klaim dan aset tiap baris. Jika ada teks, tulis isi, posisi dan interval baca. Tandai awal antisipasi, frame bukti dan akhir reaksi secara terpisah.

## Pilih bukti

| Fungsi kalimat | Keputusan visual |
|---|---|
| Tindakan nyata | Tampilkan pelaku, arah gerak, kontak dan hasil. Tahan hasil sampai penonton melihat yang berubah. |
| Koreksi atau negasi | Pertahankan titik pembanding. Ganti atribut yang keliru atau hapus satu unsur saat koreksi diucapkan. |
| Nilai atau jumlah berubah | Pertahankan satuan dan skala. Perlihatkan keadaan awal, operasi dan sisa. Tulis nilai jika tidak mungkin dihitung sekilas. |
| Hubungan abstrak | Pilih satu sifat yang sama, misalnya putaran, beban atau pengulangan. Alihkan bentuk itu ke konteks baru lalu tunjukkan akibat konkret. |
| Perasaan atau kesaksian | Pilih mata, tangan atau perubahan ruang yang dialami tokoh. Tahan reaksinya lewat akhir klausa. |
| Jarak, rute atau waktu | Bangun orientasi dahulu. Tunjukkan asal, arah dan tujuan. Sambung ke detail tempat tujuan dengan arah yang sama. |
| Jeda atau keraguan | Sisakan ruang tempat sesuatu baru saja hilang. Biarkan gema atau gerak lingkungan berakhir. |

Siapkan konteks sebelum kata penting. Jika sebuah detail menjawab pertanyaan, tahan detail itu sampai kata pembuka jawaban. Tutup juga bayangan, label, pantulan, bentuk latar dan bunyi yang membocorkannya. Jika sebuah perbandingan perlu waktu baca, pertahankan kedua sisi setelah kata terakhir.

## Jalankan daftar adegan

Baca [contoh utuh](../../../../scripts/aset-bersama/inverium/contoh/reaksi.rs) dan [API rangkaian](../../../../scripts/aset-bersama/inverium/src/adegan.rs). Susun satu `Arahan` setiap kali penonton perlu melihat perubahan. Isi dapat berupa nama PNG atau kunci untuk fungsi yang menggambar beberapa lapisan dan pose, seperti di [contoh awal](../../../../scripts/aset-bersama/inverium/contoh/mulai/lib.rs). Pilih isi berdasarkan makna kalimat. Kata hanya menentukan waktu.

| Yang perlu dilihat | Keputusan di kode |
|---|---|
| Identitas dikoreksi, seperti penyamaran di Ninja | Letakkan kedua pose di koordinat sama. Pakai `Saat::Kata` dan `Sambung::Padan`. Biarkan `tujuan` kosong selama perubahan atribut. Periksa mata dan tangan sebelum dan sesudahnya. |
| Bentuk menghubungkan gagasan, seperti lingkaran di Zero | Gunakan `Padan` untuk pertukaran seketika. Bila proses perubahan perlu terlihat, gunakan `Rembes` dengan pusat pada bentuk yang sama. Isi `tujuan` untuk membuka konteks setelah bentuk baru utuh. |
| Pandangan kembali ke satu tangan, seperti transaksi di Opium | Pertahankan satu lukisan panjang. Beri tujuan pertama pada barang, lalu gunakan `Padan` dengan lukisan yang sama dan arahkan kembali ke tangan. Pertahankan keadaan barang yang sudah berpindah. |
| Beralih dari tindakan ke tanggapan | Gunakan `Potong` ke pose dan sudut pandang yang baru. Sisakan ruang di depan mata. Pilih apakah bunyi ruang berlanjut. |

1. Gunakan `inverium::FPS` untuk `Video::FPS`. Baca `CaptionTrack::from_json` sekali. Mulai dengan `Saat::Awal` dan `Sambung::Potong(kamera)`. Masukkan frame awal rekaman dan jumlah frame seluruh film ke `Rangkaian::susun`. Sertakan ekor suara.
2. Pakai `Saat::Kata("karungnya hilang")` untuk memicu perubahan pada awal **hilang**. Tambah kata di depan sampai frasa unik. Gunakan `Saat::Jeda` untuk hal yang boleh terlihat sejak akhir kata sebelumnya. Jika bukti harus langsung terbaca, pakai `Padan` atau `Potong`. Pada `Rembes`, pemicu menandai awal sapuan.
3. Dalam `render_frame`, panggil `rangkaian.pada(f.index).lukis(...)`. Gunakan frame lokal untuk gerak khusus, misalnya tali terlepas. Saat memakai kembali latar, pertahankan fase gerak lingkungan. Kamera dan penyatu warna sudah diterapkan oleh panggung dan `lukis`. Untuk sumber cahaya bergerak, atur `tampilan.nada.sumber` dari `tampilan.panggung.titik` sebelum memanggil `lukis`.
4. Pasang `Label` untuk PNG statis pada koordinat layar. Isi `baca` dengan lama baca yang telah diuji dalam frame. Label muncul sesudah peralihan dan bertahan sampai pemicu berikutnya. Untuk tulisan yang mengikuti benda, gunakan kedalaman benda dan gambar terpisah. Tempatkan [aksen](suara.md#pasang-aksen) hanya bila ada peristiwa yang terdengar.
5. Jika penyusunan gagal, perbaiki transkrip, pilihan frasa atau durasi peralihan. Periksa gambar dan suara di kedua sisi setiap batas. Sesuaikan komposisi bila waktu baca atau lintasan mata tidak cukup.

## Uji makna

Tutup teks dan matikan suara. Sebutkan siapa melakukan apa, apa yang berubah dan apa yang belum diketahui. Jika jawabannya kabur, perbaiki urutan, siluet atau bidang pandang. Jika gambar hanya mengulang ucapan, tunjukkan cara kerja, akibat atau sudut pandang yang belum diterangkan narator.
