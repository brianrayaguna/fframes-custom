# Pustaka Hypoverum

Pustaka Rust ini berisi tokoh utama 3D, tempat, benda, papan data, kamera, peralihan, dan caption untuk [profil Hypoverum](../../../.agents/skills/hypoverum/SKILL.md). Model dan teksturnya diambil dari koleksi `projects/aset-bersama`.

## Pasang di proyek

1. Tambahkan pustaka dan fitur 3D ke `projects/<nama>/Cargo.toml`:

   ```toml
   fframes = { path = "../../fframes", features = ["compile-time-svgtree", "cli", "captions", "3d", "wgpu"] }
   hypoverum = { path = "../../scripts/aset-bersama/hypoverum" }
   ```

2. Salin `Montserrat-Black.ttf` dari koleksi ke `media/`. Jangan mengandalkan fon sistem. Ketebalan lain dari Montserrat membuat jarak antarkata pada caption salah. Jika [judul 3D](#judul-3d) memuat tempat, tanggal, atau lembaga, salin juga `SourceSerif4-Bold.ttf`.
3. Simpan rekaman dan `captions.json` di `media/`. Berkas caption memuat `cues`, dan setiap cue memuat `words` dengan `text`, `start`, `end`, serta `metadata`. Isi setiap cue dengan satu atau dua kata. Angka beserta satuannya [dihitung satu kata](../../../.agents/bersama/produksi.md#caption).
4. Bangun tokoh dan tempat sekali di konstruktor. Salin tempat pada setiap frame, lalu pasang tokohnya.

```rust
use fframes::three_d::*;
use hypoverum::{tempat, Gerak, Kamera, Koleksi, Kostum, Naskah, Suara, Tokoh, kamera::perender};

const KOLEKSI: &str = concat!(env!("CARGO_MANIFEST_DIR"), "/../aset-bersama");

// Konstruktor
let koleksi = Koleksi::new(KOLEKSI);
let tokoh = Tokoh::new(KOLEKSI, &Kostum::ilmuwan());
let lab = tempat::lab(&koleksi);
let suara = Suara::baca(&media.narasi_wav);

// render_frame
let mut s = self.lab.clone();
let naskah = Naskah::new([(0., Gerak::Menjelaskan), (1.8, Gerak::Menunjuk)]);
let o = self.tokoh.pasang(&mut s, &naskah, t, Vec3::ZERO, 0.);
self.tokoh.wajah(&mut s, &o, ctx, self.suara.mulut(waktu_rekaman));
let kamera = Kamera::BADAN.dorong(t, 0.08).kamera();
let gambar = perender(Self::WIDTH, Self::HEIGHT).render(&s, &kamera); // 1440 × 2560
svgr!(<image href={gambar.href()} x="0" y="0" width="1080" height="1920" />)
```

`WIDTH` dan `HEIGHT` mengikuti [setelan ekspor bersama](../../../.agents/bersama/produksi.md#ekspor), sedangkan `viewBox` tetap 1080 × 1920.

### Video 16:9

Judul, caption, dan peralihan memakai kanvas tegak kecuali jika diberi `Kanvas::DATAR`.

```rust
// Konstruktor
let judul = Judul::new(fon).kanvas(Kanvas::DATAR);
let peralihan = Peralihan::untuk(Kanvas::DATAR);
let kata = Kata::untuk(&track, Kanvas::DATAR); // hanya jika caption ditulis di dalam gambar

// render_frame, dengan viewBox="0 0 1920 1080"
let kamera = Kamera::BADAN_DATAR.di(0.33, 0.75, 0.).dorong(t, 0.02); // tokoh di sebelah kiri
let (x, y) = kamera.di_kanvas(titik, Kanvas::DATAR)?;
```

`UTUH_DATAR`, `BADAN_DATAR`, dan `WAJAH_DATAR` menggantikan `UTUH`, `BADAN`, dan `WAJAH`. Contoh `datar` memperlihatkan ketiganya.

Satuan panjang adalah meter. Tokoh setinggi 1,24 m berdiri di titik nol dan menghadap +Z. Kamera melihat ke arah −Z.

## Isi

| Modul | Isi |
|---|---|
| `tokoh` | Memasang tokoh, wajah, benda di genggaman (`genggam`), benda yang dijinjing (`jinjing`), dan tangan pada benda yang punya letak sendiri (`pegang`) |
| `gerak` | 29 gerakan di `Gerak::SEMUA`, perpindahan halus, dan fungsi waktu |
| `kostum` | 14 kostum siap pakai. Atasan, tutup kepala, muka, dan warna dapat dicampur |
| `wajah`, `bicara` | Mata, alis, mulut, dan bukaan mulut dari rekaman |
| `tempat` | Museum, ruang kerja, kelas, lab, studio, alam, salju, bulan, jalan, laut, bawah laut, gunung, dan balok air |
| `benda` | 17 benda untuk tangan |
| `papan` | Lukisan berbingkai, awan pikiran, judul 3D, label, grafik, penggaris, panah, dan tanda benar atau salah |
| `judul` | Judul dan angka 3D yang muncul huruf demi huruf |
| `kamera` | Ukuran kanvas, gerak kamera, peralihan geser dan putar, serta warna akhir `film` |
| `caption` | Caption satu atau dua kata yang muncul bersamaan |

Model lain dari koleksi dapat ditambahkan dengan `Koleksi::taruh`. Contoh: `koleksi.taruh(&mut s, "perabot/sofa", vec3(1., 0., -1.), 0.3, 0.6)`. Angka terakhir adalah tingginya dalam meter.

Beberapa tempat perlu digerakkan pada setiap frame:

| Tempat | Panggilan |
|---|---|
| `Laut::langit` | `laut.pasang(&mut s, t, ombak)` |
| `BawahLaut` | `bawah.hidup(&mut s, t)` |
| `salju` | `salju_turun(&mut s, t)` |

## Judul 3D

Simpan satu `Judul` untuk tiap fon di konstruktor. Panggil `tulis` dengan kamera yang merender adegan. Letaknya memakai piksel layar, dan `t` dihitung sejak huruf pertama muncul.

```rust
// Konstruktor
let judul = Judul::new(include_bytes!("../media/Montserrat-Black.ttf"));

// render_frame
let letak = Letak::di(540., 250., 2.4, 170.).miring(-14., 0., 4.);
let baris: &[&[_]] = &[&[("208", KUNING, 1.2), (" dari 419", PUTIH, 0.7)]];
self.judul.tulis(&mut s, &kamera, baris, letak, t - 0.1);
```

Angka ketiga pada `Letak::di` adalah jarak dari kamera dalam meter. Pilih jarak yang lebih dekat daripada tokoh jika judul harus berada di depannya. Jika kamera memakai kedalaman fokus, judul otomatis berada pada jarak fokus.

## Genggaman

`Tokoh::pegang` membawa tangan ke titik benda di adegan. Panggil setelah `pasang` dengan gerakan yang jarinya terbuka atau lemas, misalnya `Gerak::Diam`.

```rust
let koper = vec3(-0.34, 0.47, 0.10); // titik tengah gagang
tokoh.pegang(&mut s, &o, false, Pegang::jinjing(koper, 0.));
```

Untuk benda lain, isi arah jari, arah telapak, dan tekukan jari pada `Pegang::di`. Ubah `geser` jika gagang berada terlalu dekat atau terlalu jauh dari pergelangan. Tekukan jari diatur manual. Pustaka belum mendeteksi permukaan benda.

## Bahan dan kredit

- Gerakan tokoh berasal dari Microsoft Rocketbox (MIT). Cantumkan "Tokoh dan gerakan: Microsoft Rocketbox (MIT)" di deskripsi video.
- Perabot, tekstur, dan langit berasal dari Poly Haven (CC0). Kreditnya tidak wajib.
- Daftar lengkap ada di [daftar sumber](../credits.md#model-tekstur-dan-suara-tambahan) dan `projects/aset-bersama/licenses/tambahan.md`.
- Skrip pemulihan tidak mengunduh bahan ini. Cadangkan folder koleksi. Jika model Poly Haven hilang, unduh ulang dengan [`unduh_ph.py`](../pustaka/alat/unduh_ph.py) memakai nama di daftar tersebut.

## Lihat contoh

Jalankan dari folder ini:

```sh
cargo run --release --example lembar -- --lembar gerak --renderer gpu frame 2s -o /tmp/lembar
cargo run --release --example latar -- --renderer gpu frame 1.9s,5.9s -o /tmp/latar
cargo run --release --example detail -- --renderer gpu strip -n 6 -o /tmp/detail.png
cargo run --release --example datar -- --renderer gpu strip -n 6 -o /tmp/datar.png
```

Contoh `detail` memperlihatkan judul, caption, dan genggaman. Contoh ini memakai fon dari folder [aset ilustrasi](#aset-dan-perintah). Pilihan `--lembar` adalah `gerak`, `kostum`, `sisi`, `dekat`, `rangkai`, dan `benda`.

## Ubah pustaka

1. Tambahkan gerakan, kostum, atau tempat di modulnya.
2. Tambahkan isi baru ke lembar contoh.
3. Jalankan `cargo test --release --lib`, `cargo clippy --release --all-targets -- -D warnings`, dan `cargo fmt`.
4. Lihat lembar yang berubah sebelum memakainya di video.

## Ilustrasi berlapis

[Modul lapis](src/lapis.rs) menempatkan PNG dan model 3D dalam satu adegan perspektif. [Contoh teluk](examples/teluk.rs) memperlihatkan tokoh yang meletakkan miniatur mercusuar di peta. Ekspresi dan tulisan memakai SVG. Lingkungan, kepala, kostum, dan lengan berasal dari ilustrasi raster. Mercusuar dan berkas cahaya menggunakan geometri 3D.

### Aset dan perintah

Contoh membaca `projects/aset-bersama/illustrations/teluk/`. Folder lokal ini berisi `penjelajah.png` berukuran 1254 × 1254, `meja.png`, `teluk.png`, dan subfolder `media/` yang memuat Montserrat-Black.ttf, sea.wav, stamp.wav, whoosh-short.wav, serta chime.wav. Ilustrasi dibuat khusus untuk contoh ini. Skrip pemulihan koleksi umum tidak menyertakannya. Salin folder tersebut saat memindahkan proyek. Pengujian modul dapat berjalan tanpa ilustrasi lokal.

Jalankan dari direktori pustaka Hypoverum.

```sh
cargo test --release --lib --test lapis
cargo run --release --example teluk -- frame 0s,2.6s,3.5s,5s -o /tmp/teluk
cargo run --release --example teluk -- inspect
cargo run --release --example teluk -- audio analyze
cargo run --release --example teluk -- render -o output/teluk.mp4
```

### Cara merakit tokoh

1. Muat atlas sekali sebagai `image::RgbaImage`. Panggil `Lapisan::potong` dengan area `[x, y, lebar, tinggi]` dalam piksel dan titik putar dalam pecahan ukuran potongan dari kiri atas. Potongan di luar atlas menghasilkan `None`.
2. Gunakan `Boneka` untuk tubuh bagian atas. Pasang tiap tokoh pada `Node::group()` tersendiri. Isi `Pose` dalam meter relatif terhadap grup. Letakkan bahu dan sasaran tangan pada bidang Z yang sama. Gambar lengan sumber memanjang ke kanan. Tentukan jarak bahu ke titik genggam sebagai pecahan lebar gambar pada `Sendi`.
3. Atur gambar wajah dengan `Naskah::wajah` dan `papan::svg` atau gunakan tekstur wajah PNG. Untuk narasi, isi `Wajah::bicara` dari `Suara::mulut` sesuai waktu rekaman. Ganti bentuk mulut saat tokoh berhenti berbicara.
4. Untuk mengambil dan meletakkan benda, gunakan `Jangkau` dengan `mulai < kontak < selesai`. Pada saat kontak, tangan dan benda mencapai tujuan yang sama. Setelah itu hanya tangan yang kembali. Untuk serah terima, ubah titik dunia ke koordinat lokal tiap tokoh dengan invers matriks grup. [Uji rig](tests/lapis.rs) memuat contohnya.
5. Saat kamera bergeser, pertahankan kedalaman lapisan. Gunakan `Fokus` pada latar opak bila karakter berupa bidang transparan. Lima tingkat ketajaman disiapkan sebelum render. Gunakan `Suasana::simpul` untuk asap, api, atau kilau air. Efek dapat dihitung langsung pada waktu tertentu.
6. Periksa posisi objek penting dengan `Bingkai::terlihat`. Pemeriksaan ini mengukur proyeksi dan margin. Periksa secara visual apakah objek lain menutupi sasaran.

Rig ini mengubah panjang satu gambar lengan agar ujungnya mencapai sasaran. Untuk gerak yang memerlukan siku menekuk, tubuh berputar penuh, atau langkah kaki, gunakan rig 3D `Tokoh` atau siapkan pose raster tambahan. Sudut kamera yang terlalu menyamping akan memperlihatkan bidang ilustrasi yang tipis.
