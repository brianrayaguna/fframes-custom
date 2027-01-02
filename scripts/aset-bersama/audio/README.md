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

## Campuran episode

Ikuti [urutan produksi suara](../../../.agents/bersama/audio.md). Jika proyek sudah memakai pustaka 3D bersama, impor `use pustaka_bersama::suara::Profil;`. Untuk proyek lain di `projects/NAMA/src/lib.rs`, gunakan modul yang sama secara langsung.

```rust
#[path = "../../../scripts/aset-bersama/audio/produksi.rs"]
pub mod produksi;
use produksi::Profil;
```

Pilih profil di `Video::audio`. Dalam contoh ini, narasi mulai pada detik nol. Konstruktor memuat waktu tiap kata ke `self.caption`. Jika data itu belum tersedia, ganti `Some(&self.caption)` dengan `None`. Pakai `include_media_dir!(pub struct Media, "media", stereo)` atau muat direktori saat dijalankan agar stereo tetap utuh.

```rust
fn audio(&self) -> fframes::AudioMap<'_> {
    use fframes::{AudioMap, AudioTimestamp::*, AudioTrack};
    let p = Profil::Hypoverum;
    let voice = AudioTrack::new("narasi.wav", Second(0.)..Eof);
    let music = AudioTrack::new("musik-jejak-utuh.wav", Second(0.)..Eof);
    let room = AudioTrack::new("ruang.wav", Second(0.)..Eof);
    AudioMap::from([
        p.narasi(voice, Some(&self.caption)),
        p.musik(music).fade_out(0.6),
        p.suasana(room).fade_in(0.12).fade_out(0.35),
        p.kontak("gelas.wav", 144, 0.085, 0.9, 0.).gain_db(-9.),
        AudioTrack::new("tanda.wav", Second(3.8)..Eof).accent().gain_db(-14.),
    ])
}
```

Setelan awal [produksi.rs](produksi.rs) berlaku di preview dan render. Mulai dengan gain master 0 dB. Coba atur batas puncak pada −2 dBFS. Setelah enkode, ukur puncak sejati dan kenyaringan berkas AAC.

| Profil | fps | Narasi LUFS | Peredaman musik saat bicara | Waktu pulih | Suasana utama di bawah narasi | Target akhir LUFS |
|---|---:|---:|---:|---:|---:|---:|
| Geoverum | 30 | −15,5 | −4 dB | 550 ms | 18 LU | −14,5 |
| Flofarana | 30 | −14,8 | −3 dB | 400 ms | 20 LU | −14 |
| Hypoverum | 60 | −15,5 | −4 dB | 650 ms | 19 LU | −15 |
| Inverium | 24 | −16,5 | −4 dB | 650 ms | 19 LU | −16 |

### Narasi dan jeda

Saat beralih ke `p.narasi`, lepaskan kompresi dan normalisasi lama. Modul menormalkan rekaman ke −20 LUFS sebelum kompresi. Kompresor memakai rasio 2:1, ambang −19 dB, waktu serang 8 ms dan waktu pulih 120 ms. Setelah kompresi, modul menormalkan narasi ke target profil di tabel.

Jika satu suku kata terlalu keras, coba `voice.ride(4.10..4.25, -3., 0.015)` pada masukan. Sesuaikan waktunya dengan letak suku kata sejak awal klip yang diputar. Jika huruf S terdengar tajam, coba `voice.de_ess(6500., -24., 3.)`. Ukur ulang setelah tiap koreksi.

Detektor ucapan memeriksa energi suara tiap 20 ms dengan bantuan waktu kata. Musik mulai mereda 150 ms sebelum ucapan. Volumenya tetap rendah selama 150 ms setelah ucapan berakhir. Jika jeda antarucapan paling lama 800 ms, musik tetap pelan sepanjang jeda.

Jika detektor mengira napas atau derau sebagai ucapan, tentukan bagian yang berisi ucapan tanpa memotong rekaman. Contohnya, `p.narasi(voice, None).speech_ranges([0.3..2.5, 4.1..6.7])` memakai detik sejak awal berkas sumber.

### Musik dan efek

Saat peredaman mencapai nilai penuh, sasaran awal musik utuh sekitar 13 LU di bawah narasi. Periksa selisihnya per frasa karena aransemen bisa berubah. Matikan peredaman lama agar musik tidak turun dua kali.

Jika memakai instrumen terpisah, ukur kenyaringan versi utuh dalam LUFS. Kurangi target musik sebelum peredaman dengan hasil pengukuran itu. Gunakan selisihnya sebagai gain yang sama untuk setiap instrumen di `p.instrumen(track, gain_db)`. Jika satu instrumen menutupi ucapan, coba `.duck_eq(2800., -2., 0.85)` pada instrumen itu.

`p.kontak(berkas, frame, aksen, laju, offset)` menghitung waktu mulai efek dengan rumus `waktu kontak − (aksen − offset) / laju`. Ukur aksen dan offset dalam detik sejak awal berkas sumber. Jika efek mulai sebelum video, mixer melewati bagian awal itu. Untuk laju frame di luar tabel, gunakan `AudioTrack::contact` dengan waktu sasaran dalam detik. Setelah menempatkan efek, jangan ubah laju atau offset.

Normalisasi LUFS memerlukan setidaknya 400 ms. Untuk efek yang lebih pendek, dengarkan saat benda bersentuhan dan saat bunyinya memudar.

### Pemeriksaan dari akar repositori

Siapkan [lingkungan Python koleksi](../README.md) dengan NumPy dan SciPy serta FFmpeg dan ffprobe. Gunakan `just test-audio` untuk menguji mixer, profil dan laporan. Ganti nama, profil, waktu dan jalur contoh berikut sesuai episode. Semua jalur argumen dihitung dari direktori kerja.

```sh
just audio nama-video hypoverum --dengar 12..17 --sumber projects/nama-video/film/narasi.wav
just audio nama-video hypoverum --hening 8.2..8.9 --final projects/nama-video/output/nama-video-v01.mp4
```

`just audio` menjalankan `cargo run --release -- audio stems` di direktori proyek. Nama profil pada perintah hanya menentukan target pemeriksaan. Untuk mengubah campuran, sunting `Video::audio` di proyek.

- Jika proyek lama belum menandai peran trek, gunakan `--ambience ruang.wav,hujan.wav` untuk suara lingkungan dan `--music lagu.wav` untuk musik. Mixer mengelompokkan `voice` sebagai narasi. Untuk trek tanpa penanda, mixer mengelompokkan trek dengan peredaman otomatis sebagai musik dan sisanya sebagai efek.
- Jika waktu kata tersimpan di luar `media/caption.json`, tambahkan `--caption jalur.json`.
- Jika proyek menetapkan target lain, masukkan nilainya dalam LUFS, misalnya `--target -16`.

### Membaca laporan

Buka `projects/NAMA/tinjauan/audio/laporan.json`. Alat ini menandai potongan 400 ms jika narasi mencapai setidaknya −30 LUFS dan selisihnya terhadap gabungan latar kurang dari 6 LU. Laporan menampilkan hingga lima bagian dengan selisih terkecil. Waktu mulai tiap bagian berjarak setidaknya satu detik.

Daftar trek menunjukkan berkas yang dijadwalkan pada waktu itu. Untuk mengetahui kelompok yang paling keras, lihat `dominan`. Alat menghitungnya dari suara yang benar-benar terdengar di jalur musik, efek dan suasana.

Laporan juga memuat selisih narasi terhadap tiap kelompok saat kelompok itu melebihi −50 LUFS, benturan pada frekuensi 1 sampai 4 kHz, penurunan setelah pembatas, perubahan saat kedua kanal digabung ke mono dan puncak sampel. Gunakan `--final` untuk mengukur puncak sejati berkas ekspor. Peringatan tidak menghentikan render.

Alat menandai jeda jika kenyaringan latar turun di bawah ambang −45 selama setidaknya 300 ms. Ulangi `--hening` untuk setiap jeda latar yang disengaja. Opsi ini hanya mengubah laporan. Hening pada seluruh campuran tetap tercatat terpisah.

### Membandingkan versi

Dengan `--dengar`, pilih cuplikan sepanjang 0,4 sampai 60 detik. Berkas mono `dengar.wav` memuat rekaman sumber jika ada `--sumber`, versi pembanding jika ada `--banding lama.wav`, lalu narasi olahan dan master. Jika tempo berbeda, sejajarkan kalimat lebih dahulu.

Alat melewati bagian yang terlalu pelan untuk diukur. Setiap versi dipisahkan oleh 0,7 detik hening. Lihat waktu mulai masing-masing versi di `dengar.awal_detik`.

### Mengulang pemeriksaan

Mixer menulis lima berkas WAV stereo per blok dalam format float. Empat berkas berisi kelompok suara sebelum pembatas. Berkas kelima berisi master. Pada 48 kHz, siapkan ruang sementara sekitar 115 MB per menit.

Untuk menyimpan kelima berkas di subfolder `stems`, tambahkan `--simpan`. Pilih `--output DIREKTORI` baru untuk tiap versi. Gunakan `--stems DIREKTORI/stems` untuk mengulang pemeriksaan tanpa kompilasi. Setelah menyunting campuran, buat ulang kelima berkas. Jika isi audio dan kode pengukur tetap sama, alat memakai kembali ringkasan energi per 100 ms di `energi.npz`.
