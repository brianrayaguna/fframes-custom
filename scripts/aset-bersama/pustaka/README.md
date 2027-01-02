# Pustaka bersama

Pustaka Rust ini berisi model 3D, bahan, gerak, dan penempatan bunyi untuk semua profil video. Cara memilih aset ada di [aturan produksi bersama](../../../.agents/bersama/produksi.md#aset). Model di modul `kota`, `laut`, `udara`, dan `tumbuhan` dibuat dari kode dan tidak memerlukan kredit. Model dari berkas memerlukan [koleksi lokal](#model-dari-berkas).

## Pakai di proyek

1. Tambahkan pustaka ke `projects/<nama>/Cargo.toml`:

   ```toml
   pustaka_bersama = { path = "../../scripts/aset-bersama/pustaka" }
   ```

2. Buat tekstur yang diperlukan dari folder `projects/aset-bersama`. Lingkungan Python tersedia setelah [koleksi dipulihkan](../README.md).

   ```sh
   .venv/bin/python ../../scripts/aset-bersama/pustaka/alat/tekstur.py ../<nama>/tekstur air riak
   ```

3. Buat bunyi radar dan gemuruh dari akar repositori jika diperlukan:

   ```sh
   bash scripts/aset-bersama/pustaka/alat/bunyi.sh projects/<nama>/media
   ```

4. Bangun model sekali di konstruktor, lalu ubah posisinya di setiap frame.

```rust
use pustaka_bersama::{bahan, laut, suara};

let hull = bahan::color(include_bytes!("../tekstur/lambung.jpg"));
let ship = scene.add(Node::group());
for (geometry, material) in laut::ship(hull) {
    scene.add_to(ship, Node::mesh(geometry, material));
}

// Ketukan untuk angka yang memakai ease(f, 72., 98.)
tracks.extend(suara::count("tick.wav", (72., 98.), 11, (0.9, 1.45), -13.));
```

Untuk [campuran episode](../audio/README.md#campuran-episode), gunakan
`suara::Profil`. Jika laju efek berubah, masukkan laju langsung ke `profil.kontak`.
Fungsi `suara::hit`, `suara::count` dan `suara::place` memakai 30 fps.

## Isi

| Modul | Isi | Tekstur |
|---|---|---|
| `kota` | `monas`, `building` (tiga jenis), `tree` (dua jenis), `rumah`, `soil`, `crater` | Tidak ada. `rumah` menerima bahan dinding dan atap. |
| `laut` | `ship`, `outrigger` (perahu bercadik), `duck`, `gull`, `fish`, `Kawanan` (ikan berenang), `coral`, `weed`, `wave`, `swell` | `lambung` untuk kapal, bahan kayu untuk perahu bercadik |
| `udara` | `puff` untuk awan, `wisp` untuk kabut, `satellite` | `riak` untuk lapisan emas satelit |
| `cuaca` | `hujan`, `percik` | Tidak ada |
| `medan` | `Medan` dari data elevasi, `pita` dan `pita_medan` untuk rute atau sungai | Tidak ada |
| `tumbuhan` | `rumpun` (padi), `rimbun`, `bakau`, `tunas`, `kelapa`, `pohon`, `semak`, `Hutan` | Tidak ada |
| `tokoh` | `Orang`, pose `berdiri`, `duduk`, `jongkok`, `tanam`, `tengok`, `tunjuk`, `kemudi`, `helm`, `arah` untuk satu tulang, serta `muat_gerak`, `di_tempat`, dan `urut` untuk klip gerak | Tidak ada |
| `muat` | Pemuat `glb`, `gltf`, `kulit`, `langit`, `angka`, serta penempatan `pasang` dan `benda` | Tidak ada |
| `tampil` | Lapisan akhir `foto` (langit panorama) dan `awan` (langit prosedural, hujan, bawah air) | Panorama dari `langit/` untuk `foto` |
| `bahan` | `water`, `lava`, `rock`, pemuat `color` dan `data` | `air`, `riak`, `lava`, `batu` |
| `bentuk` | `grid`, `shell`, `cut_face`, `wire`, `lump`, `loft`, `arrow`, `kain`, `tint`, `noise` | Tidak ada |
| `gerak` | `ease`, `spring`, `path`, `sky_cam`, `push`, `text`, `tag` | Font Montserrat untuk teks |
| `suara` | `hit`, `count`, `place` | Tidak ada |

`alat/tekstur.py` juga membuat `awan`, `isi` (penampang Bumi), `dalam` (irisan bawah laut), `bumi`, dan `dekat`. Dua yang terakhir memakai Blue Marble dan Natural Earth dari koleksi. Cantumkan [kreditnya](../credits.md).

## Model dari berkas

Folder `projects/aset-bersama/models/` berisi 99 model dan 60 klip gerak dalam format GLB:

| Folder | Isi |
|---|---|
| `tokoh` | 20 tokoh Rocketbox dengan 2 sampai 6 klip bawaan |
| `gerak` | 30 jenis gerakan Rocketbox, masing-masing untuk laki-laki (`m_`) dan perempuan (`f_`) |
| `alam` | Tebing, batu, batu pantai, pohon, batang kayu, tanaman tropis, pakis, semak, rumput, dan ikan |
| `benda` | Kapal Belanda, dermaga, meriam, peti, tong, keranjang, ember, lentera, pelampung laut, tiang listrik, congklak, kamera, kompas, lampu minyak, pesawat amfibi 1930-an, dan jemuran kain |
| `karang` | Tujuh pindaian karang |
| `perabot` | 40 model furnitur, lampu dan peralatan |

Ada 29 bahan di `textures/polyhaven/`: kayu, atap, tanah, pasir, rumput, batu, aspal, beton, logam, dan kain. Tiap bahan terdiri atas `-warna`, `-normal`, dan `-arm` (bayangan celah di merah, kekasaran di hijau). `muat::kulit` membaca ketiganya. Panorama langit ada di `langit/`, dan 11 cahaya HDRI ada di `langit/hdri/`. Kredit dan lisensinya ada di `licenses/tambahan.md` dalam koleksi dan di [daftar sumber](../credits.md#model-tekstur-dan-suara-tambahan). Skrip pemulihan tidak mengunduh bahan ini.

```rust
use pustaka_bersama::{muat, tokoh};

let koleksi = format!("{}/{}", env!("CARGO_MANIFEST_DIR"), muat::KOLEKSI);
let tani = tokoh::Orang { m: muat::glb(format!("{koleksi}/models/tokoh/tani.glb")) };
tokoh::berdiri(&mut scene, &tani, Vec3::ZERO, 0., "m_idle_neutral_01", 0.5, 1.);
```

### Gerakan tokoh

Klip di `models/gerak` berlaku untuk semua tokoh, termasuk anak. Muat hanya klip yang dipakai.

```rust
let mut tani = tokoh::Orang { m: muat::glb(format!("{koleksi}/models/tokoh/tani.glb")) };
tani.muat_gerak(
    format!("{koleksi}/models/gerak"),
    &["m_walk_neutral_01", "m_walk_stop", "m_gestic_listen_neutral_01"],
);
let laju = tani.di_tempat("m_walk_neutral_01"); // meter per detik

// Di setiap frame: berjalan ke arah +Z, lalu berhenti dan mendengarkan.
let i = tani.taruh(&mut s, vec3(0., 0., laju * t.min(3.6)), 0., "", 0., (0., 0.));
tani.urut(
    &mut s,
    &i,
    &[
        ("m_walk_neutral_01", 0., true),
        ("m_walk_stop", 3.6, false),
        ("m_gestic_listen_neutral_01", 5.4, true),
    ],
    t,
    0.25,
);
```

- Pakai `taruh`, bukan `berdiri`, untuk klip ini. `berdiri` mengganti pose lengan.
- `di_tempat` hanya untuk klip yang berulang, seperti berjalan dan berlari. Klip lain memindahkan tokoh sendiri.
- Klip duduk memerlukan kursi atau bangku setinggi kursi biasa di belakang tokoh.

### Cahaya HDRI

`muat::langit(format!("{koleksi}/langit/hdri/<nama>.hdr"), 1.)` memberi cahaya dan pantulan. Pilih suasana yang sama dengan langit di adegan. Resolusinya 2K, jadi gambarnya kabur jika dipakai sebagai latar.

| Berkas | Suasana |
|---|---|
| `spiaggia_di_mondello` | Pantai siang |
| `umhlanga_sunrise` | Pantai pagi |
| `rainforest_trail` | Hutan hujan |
| `overcast_soil_puresky` | Mendung |
| `belfast_sunset_puresky` | Senja |
| `kloofendal_48d_partly_cloudy_puresky` | Siang berawan |

## Alat penyiapan

Jalankan alat dari folder proyek. Baris pertama tiap skrip memuat cara pakainya.

| Alat | Hasil |
|---|---|
| `medan.py` | Elevasi dan citra satelit satu wilayah |
| `unduh_ph.py` | Model, tekstur, HDRI, dan panorama Poly Haven |
| `unduh_rb.sh`, `tokoh.py` | Tokoh Rocketbox beserta klip gerak dalam GLB |
| `gerak.py` | Klip gerak Rocketbox dari FBX menjadi GLB tanpa tokoh |
| `ringankan.py`, `pindaian.py` | Model glTF dengan segitiga lebih sedikit |
| `tanpa_transform.py` | GLB tanpa `KHR_texture_transform`, dengan skala tekstur dipindahkan ke UV |
| `bunyi_mesin.py`, `bunyi_desa.py`, `bunyi_laut.py` | Bunyi sintesis untuk pesawat, desa, dan laut |

`tokoh.py`, `gerak.py`, `ringankan.py`, dan `pindaian.py` memerlukan Blender.

## Batas

- Bentuk `bentuk::lump` memuat 20.000 segitiga. Untuk hutan, pakai `tumbuhan::Hutan`.
- `tampil` memerlukan backend Skia. Backend CPU tidak menggambar shader.
- Jika memakai kabur gerak, batasi waktu sampel dalam satu adegan agar dua adegan tidak tercampur di potongan.
- Tokoh dan pakaiannya adalah model umum. Ikuti [aturan label rekaan](../../../.agents/bersama/produksi.md#label-rekaan).
- Proporsi Monas mengikuti ukuran nyata, tetapi tugu dan apinya lebih tebal agar terbaca di layar ponsel.
- Kapal, bebek, satelit, dan satwa tidak berskala. Tulis keterangannya jika ukurannya dapat disalahartikan.
- `bahan::water` tidak bergerak sendiri. Bangun permukaannya di setiap frame dengan `laut::wave` atau `laut::swell`.
- `isi` dan `dalam` adalah ilustrasi, bukan data geologi.

## Tambah atau ubah model

1. Pastikan model dapat dipakai di lebih dari satu episode. Model khusus tetap di proyeknya.
2. Tulis komentar dokumentasi yang menyebut arah, ukuran, dan titik asal model.
3. Tambahkan model ke `examples/galeri.rs` dan tabel di atas.
4. Buat tekstur uji dan pastikan koleksi lokal tersedia. Lalu periksa model dari galeri di folder pustaka:

   ```sh
   cargo clippy --all-targets -- -D warnings
   cargo test --lib
   cargo run --release --example galeri -- strip all -n 32 -o output/galeri.png
   ```

Simpan tekstur, hasil galeri, dan `target/` di luar Git. Aturannya sudah ada di `.gitignore`.
