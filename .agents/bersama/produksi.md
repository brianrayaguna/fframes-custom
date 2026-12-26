# Aturan produksi bersama

Aturan ini berlaku untuk profil [Geoverum](../skills/geoverum/SKILL.md), [Geografi](../skills/geografi/SKILL.md), dan [Hypoverum](../skills/hypoverum/SKILL.md). Panduan tiap profil hanya memuat aturan khasnya. Jika aturan ini berbeda dari panduan profil, ikuti panduan profil.

## Urutan prioritas

Jika dua arahan bertentangan, ikuti urutan ini:

1. Arahan pengguna dan catatan proyek.
2. Isi rekaman narasi, termasuk urutan, durasi, jeda, napas, dan tawa.
3. Kebenaran data, yaitu nama, angka, tahun, batas, dan status wilayah.
4. Kejelasan bukti di layar.
5. Keterbacaan caption.
6. Nilai awal dalam panduan.

## Istilah dan satuan

- **Nilai awal** adalah angka untuk percobaan pertama. Ubah jika hasil render menunjukkan masalah.
- **Bukti** adalah gambar atau bunyi yang mendukung ucapan narator.
- **Kontak** adalah frame saat dua benda bersentuhan.
- **Caption** adalah teks ucapan narator. **Label** adalah nama atau angka pada objek atau peta.
- Ukuran memakai kanvas 1080 × 1920 piksel. Untuk kanvas lain, kalikan ukuran dan koordinat dengan perbandingan lebarnya.
- Lama gerak memakai frame pada 30 fps, dimulai dari F0. Jika proyek memakai laju lain, ubah durasi ke detik lebih dahulu.

## Cakupan permintaan

| Permintaan | Tindakan |
|---|---|
| Analisis | Laporkan temuan dan usulkan perubahan. Jangan ubah panduan. |
| Revisi satu episode | Ubah proyek episode itu saja. |
| Revisi satu unsur, misalnya efek suara | Ubah unsur itu saja. |
| Perubahan untuk semua video berikutnya | Ubah panduan. Jika angka referensi berubah, ubah juga laporan risetnya. |

## Aset

Koleksi aset dan pustaka 3D berlaku untuk semua profil. Pilih aset yang cocok dengan gaya visual profil.

| Kebutuhan | Tempat |
|---|---|
| Musik, efek suara, gambar, ikon, font, peta, dan model | `projects/aset-bersama/katalog.html`. Jika koleksi belum ada, ikuti [petunjuk pemulihan](../../scripts/aset-bersama/README.md). |
| Model 3D, tokoh dan gerakannya, bahan, cahaya, cuaca, dan alat bunyi | [Pustaka bersama](../../scripts/aset-bersama/pustaka/README.md) |
| Tokoh utama, tempat, dan kamera Hypoverum | [Pustaka Hypoverum](../../scripts/aset-bersama/hypoverum/README.md) |
| Lisensi dan kredit | [Daftar sumber](../../scripts/aset-bersama/credits.md) dan `projects/aset-bersama/licenses/` |

1. Cari di koleksi dan pustaka sebelum membuat atau mengunduh aset baru.
2. Periksa lisensi setiap aset sebelum memakainya.
3. Salin hanya berkas yang dipakai ke folder proyek. Salin kredit lagu dari `projects/aset-bersama/licenses/audio.md`.
4. Sesuaikan warna, ukuran, dan bagian model dengan cerita episode.
5. Jika kamera mengitari objek, periksa sisi samping dan belakangnya sebelum memilih model.
6. Jika aset baru dapat dipakai di episode lain, usulkan penambahannya ke koleksi atau pustaka.

## Caption

- Ambil waktu kata dari rekaman narasi.
- Satukan angka dengan satuannya. Pertahankan kata pembatas seperti "hampir", "hanya", dan "belum".
- Jika teks lebih lebar dari 860 px, pecah menjadi beberapa caption. Jangan kecilkan hurufnya.
- Jangan biarkan caption, label, dan judul bertumpuk.

## Suara

1. Letakkan aksen bunyi pada frame kontak, bukan awal berkasnya. Contoh: kontak terjadi pada detik 2,400 dan aksen berada 0,085 detik dari awal berkas. Mulai trek pada detik 2,315.
2. Jika berkas memakai `offset` atau `rate`, ikuti [rumus waktu aksen](../../skills/fframes-video/references/audio.md#timing-an-accent).
3. Jika satu gerak melintasi beberapa sudut, teruskan satu bunyi.
4. Pertahankan jeda dalam rekaman narasi.
5. Ikuti target kenyaringan proyek atau platform. Jika tidak ada, pakai target profil.
6. Ukur ulang puncak sejati setelah enkode AAC. Jaga nilainya di bawah −1 dBTP.

## Pemeriksaan akhir

1. Putar tanpa suara. Pastikan urutan aksi dapat dipahami.
2. Periksa frame sebelum, saat, dan sesudah setiap potongan, kontak, dan gerak cepat. Cari adegan yang tercampur, lompatan posisi, dan teks bertumpuk.
3. Dengarkan tanpa gambar pada volume rendah, lalu dalam mono. Periksa nama, angka, dan akhir kata.
4. Putar hasil ekspor pada kecepatan normal di layar ponsel. Pastikan tombol aplikasi tidak menutupi caption.
5. Jalankan `inspect` dan `audio analyze`. Pakai `audio at` untuk memeriksa trek yang aktif pada satu waktu.
6. Cocokkan durasi gambar, durasi audio, dan jumlah frame.
7. Laporkan masalah beserta waktunya, perbaikannya, dan hal yang belum diperiksa.

## Pemeliharaan profil

- Tulis aturan di panduan. Tulis angka referensi, metode ukur, dan asal aturan di `research/<profil>/`.
- Tulis aturan yang berlaku untuk semua profil hanya di berkas ini.
- Ubah berkas di tempat. Jangan membuat salinan bernomor atau arsip. Git menyimpan riwayatnya.
- Uji perubahan profil di direktori sementara dengan bahan uji, bukan proyek produksi.
- Simpan video sumber di luar Git.
- Tulis dengan bahasa Indonesia baku. Pakai kalimat perintah dengan satu tindakan, dan sebut kondisinya lebih dahulu.
- Tulis panduan agar dapat dipahami tanpa mengetahui percakapan atau proyek asalnya. Jangan menyebut siapa yang meminta aturan, hasil uji lama, atau kesalahan video lain.
