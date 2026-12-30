# Pemeriksaan audio koleksi

Lihat [audit tiga profil](desain-suara.md) untuk mendengar cuplikan dan memeriksa kapan musik atau efek menutupi narasi.

Pada 30 Desember 2026, dua belas komposisi orisinal diperiksa dari WAV keluaran [generator musik](../../scripts/aset-bersama/audio/musik.py). Setiap lagu memiliki campuran utuh dan empat lapisan instrumen. [Tabel pengukuran](musik.csv) memuat satu baris per campuran. Angka ini menggambarkan berkas sumber sebelum dicampur dengan narasi.

## Metode

1. Baca semua WAV sebagai PCM 16 bit, stereo, 48 kHz. Hitung durasi dari jumlah frame audio dibagi 48.000. Ambil BPM dari tempo komposisi.
2. Jumlahkan nilai sampel empat lapisan dengan bilangan bulat 32 bit. Hitung selisih absolut terbesar terhadap sampel campuran pada kanal dan waktu yang sama.
3. Jalankan perintah berikut per campuran. Catat `input_i` dan `input_tp` dari hasil FFmpeg. Perintah ini tidak menyimpan perubahan level.

```sh
ffmpeg -hide_banner -i projects/aset-bersama/audio/music/musik-jejak-utuh.wav -af loudnorm=print_format=json -f null -
```

Selisih terbesar pada kedua belas campuran adalah dua satuan PCM 16 bit. Setiap lapisan dan campuran mengalami pembulatan sendiri. Puncak sejati tertinggi mencapai −1,77 dBTP. Pemakaian bersama narasi perlu diperiksa kembali per episode.

## Efek dan suasana

[Uji paket efek](../../scripts/aset-bersama/tests/test_efek.py) memeriksa durasi, titik aksen, sambungan latar, pengulangan pembuatan dan perlindungan terhadap penimpaan. Sebanyak 40 efek dan 8 latar berdurasi 18 detik per latar lulus dekode FFmpeg. Semua direka melalui sintesis. Tidak ada pengukuran kesesuaian dengan rekaman alam.

## Sumber lama

SHA-256 untuk 96 berkas audio lama sesuai inventaris awal. Sebelas rekaman tambahan dipasangkan dengan halaman Freesound melalui kecocokan SHA-256 pratinjau HQ. Sumber dan lisensi tiap berkas tersimpan di [manifest](../../scripts/aset-bersama/sources.json). Contohnya [kain](https://freesound.org/people/IENBA/sounds/701647/), [guntur](https://freesound.org/people/Yoyodaman234/sounds/267551/) dan [hujan di atap](https://freesound.org/people/Sassaby/sounds/771981/).
