# Efek dan suasana orisinal

[Generator](efek.py) membuat 40 efek pendek dan 8 latar stereo dari osilator dan derau dengan benih tetap. Seluruh bunyi merupakan ilustrasi sintetis. Untuk bukti suara satwa atau lokasi nyata, gunakan rekaman yang sumbernya diketahui.

## Membuat ulang

Jalankan dari akar repositori dengan Python dan NumPy pada [lingkungan koleksi](../requirements.txt).

```sh
projects/aset-bersama/.venv/bin/python scripts/aset-bersama/audio/efek.py projects/aset-bersama
```

Generator menulis WAV stereo PCM 16 bit, 48 kHz ke `audio/sfx/baru-*.wav` dan `audio/ambience/baru-*.wav`. Indeks `licenses/packs/efek.json` mencatat asal, tag, waktu aksen, kemampuan pengulangan dan SHA-256 setiap berkas. Label `Orisinal` menandai hasil sintesis internal tanpa sampel pihak ketiga.

Eksekusi ulang mengisi berkas yang hilang. Jika ada isi berbeda pada jalur tujuan, generator berhenti sebelum memasang paket. Buat ulang di folder kosong untuk memeriksa perbedaan. Hindari mengganti bunyi yang dipakai episode lama. Jika membuat versi baru, gunakan nama dan indeks paket yang berbeda.

## Memilih bunyi

| Kebutuhan | Kata kunci |
|---|---|
| Perubahan ekspresi | pegas, ciut, goyang, melorot, kedip, tanda tanya |
| Gerak dan kontak | sabet, balik, geser kartu, ketuk kayu, lempar, tarik kursi, tapak, jaket, kotak, cangkir |
| Benda kecil | kunci, ritsleting, selot, rana, sakelar, halaman |
| Hewan dan alam | sayap, lebah, ranting, gemercik, tuang air, api kecil |
| Reaksi manusia | tarik napas, hela napas, tepuk |
| Antarmuka dan mesin | klik, pindai, notifikasi, servo, rem angin |
| Penekanan | tarikan, runtuh, dentum dalam |
| Latar berulang | ruang AC, kota, senja, tajuk, buih pantai, hujan kaca, gerbong, selam |

Untuk efek, `accent` menunjukkan pusat jendela 10 milidetik dengan energi tertinggi, dalam detik dari awal berkas. Misalnya, gunakan sekitar 0,026 detik untuk kontak cangkir. Ikuti [rumus penempatan aksen](../../../skills/fframes-video/references/audio.md#timing-an-accent). Periksa kembali dengan telinga bila satu berkas berisi beberapa aksi, misalnya ketukan dan lepas tombol tetikus.

Setiap latar berdurasi 18 detik. Sambungan memakai peralihan silang dua detik yang sudah menyatu dalam WAV. Untuk pengulangan bersambung, rangkai sampel mentah terlebih dahulu agar pemotongan trek tidak menambahkan jeda. Atur level latar terhadap narasi dan periksa campuran setelah dijumlahkan ke mono.

## Uji terpisah

```sh
projects/aset-bersama/.venv/bin/python scripts/aset-bersama/tests/test_efek.py
```

Uji membuat koleksi sementara dan memeriksa format, aksen, sambungan, kesesuaian indeks, perbaikan berkas yang hilang dan perlindungan terhadap penimpaan.

## Bunyi yang dipakai ulang

Cari `laron` di katalog untuk menemukan delapan berkas dari *Laron dari Kusen*. Tujuh efek meliputi kepak, kawanan, gerogotan, rayap, sapuan, kocokan kaleng dan rana kamera. Latar jangkrik berdurasi 38 detik. Kedelapan berkas cocok dengan hasil sintesis ulang generator lokal episode. Waktu aksen yang tersedia mengikuti pilihan penyunting di sana. Gunakan cadangan atau cache koleksi lengkap untuk memulihkannya.
