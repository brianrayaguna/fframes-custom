# Audio lintas profil

Pilih satu profil untuk seluruh episode di [modul produksi](../../scripts/aset-bersama/audio/README.md#campuran-episode). Simpan rekaman asli terpisah dari hasil suntingan. Gunakan [sasaran narasi dan ekspor](produksi.md#kontrak-lintas-profil) pada tahap yang sesuai. Ukur kenyaringan akhir pada MP4 yang akan diserahkan.

## Siapkan narasi

1. Dengarkan rekaman tanpa gambar atau teks. Tandai nama, angka dan akhir kata yang sulit ditangkap. Periksa apakah hubungan sebab dan akibat sudah jelas.
2. Jika merekam sendiri, ucapkan kalimat yang sama pada dua jarak mikrofon. Arahkan mikrofon sedikit menyamping. Untuk menyambung potongan, rekam suara ruangan selama 10 sampai 20 detik tanpa berbicara.
3. Jika tuturan terlalu cepat, pilih kalimat yang paling sulit diikuti. Bandingkan rekaman asli dan hasil suntingan pada volume yang sama. Pertahankan napas dan jeda yang membantu pendengar memahami kalimat. Tetapkan tempo sebelum [transkripsi](produksi.md#caption) dan penentuan waktu gambar.
4. Jika ada letupan keras, kecilkan bagian itu dengan `ride` sebelum kompresi. Jika ada gemuruh, coba saring frekuensi rendah dengan `highpass` pada 60 sampai 90 Hz. Jika desis huruf S menusuk, coba `de_ess`. Setelah tiap perubahan, dengarkan kembali konsonan yang paling pelan.
5. Masukkan satu trek narasi utuh beserta waktu tiap kata ke `p.narasi`. Jika detektor keliru mengenali ucapan, tentukan rentang bicara dengan `speech_ranges` dalam detik sejak awal rekaman sumber. Hindari normalisasi terpisah untuk tiap potongan.

## Susun lapisan

### Tentukan bunyi utama

1. Setiap kali pokok pembicaraan atau aksi berubah, catat waktunya. Tuliskan kata atau bunyi yang harus terdengar jelas. Tandai bunyi pendukung yang perlu dikecilkan. Catat alasan setiap pergantian suasana dan jeda yang disengaja.
2. Cari [aset berizin](aset.md) sesuai bahan benda, jarak dan ruang. Jika tersedia rekaman asli dan bunyi sintetis, bandingkan keduanya pada kenyaringan yang sama. Pilih bunyi yang membuat bahan benda mudah dikenali tanpa gambar. Catat sumber, variasi, waktu aksen dan lama bunyi tersisa setelah kontak.
3. Tandai bunyi aksi utama dengan `action` dan aksen pendukung dengan `accent`. Tambahkan lapisan hanya jika ada ciri yang belum terdengar, misalnya berat benda saat jatuh.

### Selaraskan bunyi dengan gambar

1. Pasang suara lingkungan utama dengan `p.suasana`. Untuk memeriksa sambungan [latar berulang](../../scripts/aset-bersama/audio/efek.md), dengarkan dua putaran berturut-turut.
2. Jika musik berganti di lokasi yang sama, pertahankan suara lingkungan. Jika lokasi berubah, coba mulai suara lokasi baru 100 sampai 300 ms sebelum gambar berganti. Coba juga membiarkan suara lokasi lama terdengar 200 sampai 500 ms setelah gambar berganti.
3. Saat dua benda bersentuhan, masukkan frame kontak, waktu aksen dalam berkas, laju putar dan durasi awal yang dilewati ke `p.kontak`. Pastikan aksen terdengar tepat saat benda bersentuhan. Jika kamera berganti sudut di tengah gerakan, teruskan bunyi yang sama.
4. Jika efek menutupi kata penting dan waktunya bebas, coba geser efek itu 80 sampai 150 ms. Jika aksen harus tepat saat kontak, pendekkan bagian sebelum atau sesudah aksen.

### Pilih suasana musik

Tentukan suasana dari narasi dan reaksi tokoh sebelum mencari lagu. Tulis pilihannya di daftar adegan.

| Cerita | Suasana | Ciri lagu untuk percobaan pertama |
|---|---|---|
| Sains jenaka, fakta unik, perbandingan lucu | Ceria dan seru | 120 sampai 150 BPM, nada mayor, petikan, perkusi ringan |
| Penyelidikan, konflik, kecelakaan | Tegang | 80 sampai 110 BPM, ketukan teratur, bas rendah |
| Misteri atau pertanyaan yang belum terjawab | Penasaran | 70 sampai 100 BPM, motif pendek berulang, banyak ruang kosong |
| Kehilangan, perjuangan, kenangan | Haru | 60 sampai 80 BPM, piano atau gesek, tanpa perkusi keras |

- Jika cerita berubah suasana, ganti lagu atau susunan instrumennya pada titik perubahan itu.
- Jika topik berat disampaikan dengan gaya jenaka, pakai musik ceria pada penjelasan dan hentikan musik saat membahas korban.
- Siapkan dua lagu calon. Bandingkan keduanya di bawah narasi pada [contoh awal](produksi.md#contoh-awal).

### Atur musik di sekitar ucapan

1. Dengarkan narasi bersama suara lingkungan dan bunyi aksi sebelum memilih musik. Coba bas dan harmoni dahulu. Saat emosi tokoh berubah, coba tambahkan perkusi atau melodi.
2. Untuk musik utuh, gunakan `p.musik`. Untuk instrumen terpisah, gunakan `p.instrumen` dengan gain yang sama. Mulai semua instrumen pada waktu dan posisi sumber yang sama. Hindari memutar versi utuh bersamaan dengan instrumen penyusunnya.
3. Ukur selisih kenyaringan pada frasa yang sama. Sebagai titik awal, atur musik 10 sampai 14 LU di bawah narasi dan suara lingkungan 15 sampai 20 LU di bawah narasi. Sesuaikan selisihnya dengan bunyi yang perlu diikuti pendengar.
4. Jika irama musik hilang saat volume diturunkan, kecilkan hanya instrumen yang menutupi ucapan. Jika kata masih sulit ditangkap, coba `duck_eq` sebesar −1 sampai −3 dB pada frekuensi sekitar 2 sampai 5 kHz.
5. Saat jeda pendek, pertahankan volume musik. Saat jeda panjang, periksa apakah musik naik lalu mereda sebelum kata berikutnya. Jika jeda menandai pertanyaan atau reaksi tokoh, sesuaikan naik turunnya musik dengan momen itu.

## Periksa campuran

Untuk memeriksa kontak di antara dua frame, jalankan `cargo run --release -- audio at 224ms,225ms --json` dari proyek. Pada 48 kHz, kedua waktu itu memilih sampel 10.752 dan 10.800. Nomor frame atau kode waktu pemutar memilih sampel pertama frame. Gunakan `audio stems -o DIREKTORI_BARU` untuk membandingkan empat kelompok suara sebelum pembatas puncak dengan campuran akhir. Pada berkas di atas batas WAV 4 GiB, periksa dukungan RF64 di alat penerima.

1. Sebelum merender gambar, jalankan `just audio NAMA PROFIL` dari akar repositori. Jika waktu kata tersimpan di luar `media/caption.json`, tambahkan `--caption BERKAS`. Jika latar sengaja dihentikan, tandai rentangnya dengan `--hening AWAL..AKHIR`.
2. Buka `tinjauan/audio/laporan.json`. Dengarkan frasa penting dan hingga lima bagian yang paling berisiko tertutup latar. Periksa apakah efek bertumpuk atau seluruh campuran mendadak melemah. Bedakan jeda latar dari hening pada seluruh campuran. Pertahankan jeda yang membantu penonton mengikuti cerita.
3. Buat cuplikan mono dengan `--dengar AWAL..AKHIR`. Pada volume tetap, bandingkan bagian yang sama dari rekaman sumber, narasi olahan dan campuran akhir. Dengarkan juga campuran stereo dan hasilnya di pengeras suara kecil.
4. Jika memungkinkan, putar cuplikan tanpa teks untuk pendengar yang belum hafal naskah. Minta mereka menyebutkan kata kunci dan aksi yang terdengar. Ganti urutan pemutaran antarpendengar.
5. Ikuti target proyek atau platform. Jika keduanya tidak menentukan target, gunakan sasaran profil. Setelah enkode, jalankan ulang audit dengan `--final BERKAS.mp4`. Jaga puncak sejati AAC di bawah −1 dBTP. Laporkan bagian yang belum didengarkan.

Lihat [dasar pengukuran dan uji pendengar](../../research/audio/desain-suara.md).
