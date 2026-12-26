# Pustaka Hypoverum

Pustaka Rust ini berisi tokoh utama 3D, tempat, benda, papan data, kamera, peralihan, dan caption untuk [profil Hypoverum](../../../.agents/skills/hypoverum/SKILL.md). Model dan teksturnya diambil dari koleksi `projects/aset-bersama`.

## Pasang di proyek

1. Tambahkan pustaka dan fitur 3D ke `projects/<nama>/Cargo.toml`:

   ```toml
   fframes = { path = "../../fframes", features = ["compile-time-svgtree", "cli", "captions", "3d", "wgpu"] }
   hypoverum = { path = "../../scripts/aset-bersama/hypoverum" }
   ```

2. Salin `Montserrat-Black.ttf` dari koleksi ke `media/`.
3. Simpan rekaman dan `captions.json` di `media/`. Berkas caption memuat `cues`, dan setiap cue memuat `words` dengan `text`, `start`, `end`, serta `metadata`.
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
let kamera = Kamera::BADAN.dorong(t, 0.08).pegang(t).kamera();
let gambar = perender(1080, 1920).render(&s, &kamera);
svgr!(<image href={gambar.href()} x="0" y="0" width="1080" height="1920" />)
```

Satuan panjang adalah meter. Tokoh setinggi 1,24 m berdiri di titik nol dan menghadap +Z. Kamera melihat ke arah −Z.

## Isi

| Modul | Isi |
|---|---|
| `tokoh` | Memasang tokoh, wajah, benda di genggaman (`genggam`), dan benda yang dijinjing (`jinjing`) |
| `gerak` | 29 gerakan di `Gerak::SEMUA`, perpindahan halus, dan fungsi waktu |
| `kostum` | 14 kostum siap pakai. Atasan, tutup kepala, muka, dan warna dapat dicampur |
| `wajah`, `bicara` | Mata, alis, mulut, dan bukaan mulut dari rekaman |
| `tempat` | Museum, ruang kerja, kelas, lab, studio, alam, salju, bulan, jalan, laut, bawah laut, gunung, dan balok air |
| `benda` | 17 benda untuk tangan |
| `papan` | Lukisan berbingkai, awan pikiran, judul 3D, label, grafik, penggaris, panah, dan tanda benar atau salah |
| `kamera` | Gerak kamera, peralihan geser dan putar, serta warna akhir `film` |
| `caption` | Caption per kata |

Model lain dari koleksi dapat ditambahkan dengan `Koleksi::taruh`. Contoh: `koleksi.taruh(&mut s, "perabot/sofa", vec3(1., 0., -1.), 0.3, 0.6)`. Angka terakhir adalah tingginya dalam meter.

Beberapa tempat perlu digerakkan pada setiap frame:

| Tempat | Panggilan |
|---|---|
| `Laut::langit` | `laut.pasang(&mut s, t, ombak)` |
| `BawahLaut` | `bawah.hidup(&mut s, t)` |
| `salju` | `salju_turun(&mut s, t)` |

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
```

Pilihan `--lembar` adalah `gerak`, `kostum`, `sisi`, `dekat`, `rangkai`, dan `benda`.

## Ubah pustaka

1. Tambahkan gerakan, kostum, atau tempat di modulnya.
2. Tambahkan isi baru ke lembar contoh.
3. Jalankan `cargo test --release --lib`, `cargo clippy --release --all-targets -- -D warnings`, dan `cargo fmt`.
4. Lihat lembar yang berubah sebelum memakainya di video.
