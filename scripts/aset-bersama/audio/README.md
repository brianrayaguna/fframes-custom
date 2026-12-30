# Musik, efek dan suasana

Gunakan [katalog lokal](../../../projects/aset-bersama/katalog.html) atau `just aset cari` dari akar repositori. Jika baru memasang koleksi, ikuti [petunjuk pemulihan](../README.md). Untuk bunyi tindakan dan latar berulang, lihat [daftar efek](efek.md).

## Musik instrumental orisinal

Setiap komposisi terdiri atas 16 birama 4/4 dan dua detik untuk pelepasan nada. Semua berkas WAV stereo PCM 16 bit, 48 kHz. Generator memakai osilator dan derau, tanpa sampel atau rekaman pihak ketiga.

| ID campuran | Judul | BPM | Kegunaan awal |
|---|---|---:|---|
| `musik-jejak-utuh` | Jejak di Jendela | 96 | Rasa penasaran, pembukaan ringan |
| `musik-kincir-utuh` | Kincir Kayu | 116 | Ceria, tingkah karakter dan komedi ringan |
| `musik-saku-utuh` | Kompas Saku | 120 | Kejadian aneh, kocak dan kejutan kecil |
| `musik-teluk-utuh` | Teluk Pagi | 80 | Dokumenter alam, penjelasan ilmiah |
| `musik-arus-utuh` | Arus Bawah | 90 | Misteri dan penyelidikan |
| `musik-detak-utuh` | Detak Ruang | 102 | Ketegangan, krisis dan situasi mendesak |
| `musik-senja-utuh` | Cahaya Senja | 74 | Emosional, hangat dan refleksi cerita |
| `musik-lintang-utuh` | Lintang Timur | 108 | Petualangan, peta dan perjalanan |
| `musik-prasasti-utuh` | Prasasti | 86 | Sejarah, peradaban dan arsip kronologi |
| `musik-prisma-utuh` | Prisma | 112 | Sains, data dan teknologi |
| `musik-embun-utuh` | Embun Pagi | 72 | Tenang, latar narasi panjang |
| `musik-fajar-utuh` | Titik Terang | 104 | Pengungkapan jawaban dan kesimpulan |

Ganti akhiran `utuh` dengan `bas`, `harmoni`, `melodi`, atau `perkusi` untuk memilih satu instrumen. Mulai semua lapisan pada waktu dan posisi sumber yang sama. Pertahankan jeda awal tiap berkas. Hindari normalisasi terpisah jika ingin mempertahankan keseimbangan campuran. Lihat [hasil pengukuran](../../../research/audio/README.md). Untuk musik Selat dari koleksi lama, ikuti catatan `licenses/selat.md` di koleksi lokal.

Contoh penggunaan di episode yang sudah dibuat dengan `just new` dapat dimulai dengan tiga perintah berikut.

```sh
just aset pakai nama-video musik-teluk-harmoni musik-teluk-bas
just aset pakai nama-video sfx-baru-cangkir
just aset kredit nama-video
```

Tentukan waktu dan volume setiap trek di kode episode. Jika memakai `include_media_dir!`, pilih opsi `stereo` agar kedua kanal terjaga. Untuk proyek yang memakai `MediaDirectory` dari `film/`, tambahkan `--folder film` saat menyalin. Periksa waktu aksen dan campuran sesuai [aturan audio](../../../.agents/bersama/audio.md).

## Pembuatan ulang

Jalankan [generator musik](musik.py) memakai lingkungan koleksi. Untuk memeriksa satu komposisi, tambahkan `--lagu jejak`. Jika lokasi sudah berisi berkas yang berbeda, gunakan tujuan baru untuk membandingkannya lebih dahulu.

```sh
projects/aset-bersama/.venv/bin/python scripts/aset-bersama/audio/musik.py projects/aset-bersama
projects/aset-bersama/.venv/bin/python scripts/aset-bersama/audio/efek.py projects/aset-bersama
just aset katalog
just aset cek --ketat
```

Data hasil pembangkitan ada di `licenses/packs/musik.json` dan `licenses/packs/efek.json`. Buat cadangan saat ada perubahan. Versi NumPy, SciPy atau pustaka sistem yang berbeda dapat memengaruhi sampel hasil sintesis.
