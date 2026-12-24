# Pustaka Geografi

Pustaka Rust ini berisi model 3D, bahan, gerak, dan penempatan bunyi untuk [profil Geografi](../../../.agents/skills/geografi/SKILL.md). Semua model dibuat dari kode, jadi tidak memerlukan kredit model.

## Pakai di proyek

1. Tambahkan pustaka ke `projects/<nama>/Cargo.toml`:

   ```toml
   geografi_pustaka = { path = "../../scripts/geografi-assets/pustaka" }
   ```

2. Buat tekstur yang diperlukan dari folder `projects/geografi-assets`. Lingkungan Python tersedia setelah [koleksi dipulihkan](../README.md).

   ```sh
   .venv/bin/python ../../scripts/geografi-assets/pustaka/alat/tekstur.py ../<nama>/tekstur air riak
   ```

3. Buat bunyi radar dan gemuruh dari akar repositori jika diperlukan:

   ```sh
   bash scripts/geografi-assets/pustaka/alat/bunyi.sh projects/<nama>/media
   ```

4. Bangun model sekali di konstruktor, lalu ubah posisinya di setiap frame.

```rust
use geografi_pustaka::{bahan, laut, suara};

let hull = bahan::color(include_bytes!("../tekstur/lambung.jpg"));
let ship = scene.add(Node::group());
for (geometry, material) in laut::ship(hull) {
    scene.add_to(ship, Node::mesh(geometry, material));
}

// Ketukan untuk angka yang memakai ease(f, 72., 98.)
tracks.extend(suara::count("tick.wav", (72., 98.), 11, (0.9, 1.45), -13.));
```

## Isi

| Modul | Isi | Tekstur |
|---|---|---|
| `kota` | `monas`, `building` (tiga jenis), `tree` (dua jenis), `soil`, `crater` | Tidak ada |
| `laut` | `ship`, `duck`, `gull`, `fish`, `coral`, `weed`, `wave`, `swell` | `lambung` untuk kapal |
| `udara` | `puff` untuk awan, `wisp` untuk kabut, `satellite` | `riak` untuk lapisan emas satelit |
| `bahan` | `water`, `lava`, `rock`, pemuat `color` dan `data` | `air`, `riak`, `lava`, `batu` |
| `bentuk` | `grid`, `shell`, `cut_face`, `wire`, `lump`, `loft`, `arrow`, `tint`, `noise` | Tidak ada |
| `gerak` | `ease`, `spring`, `path`, `sky_cam`, `push`, `text`, `tag` | Font Montserrat untuk teks |
| `suara` | `hit`, `count`, `place` | Tidak ada |

`alat/tekstur.py` juga membuat `awan`, `isi` (penampang Bumi), `dalam` (irisan bawah laut), `bumi`, dan `dekat`. Dua yang terakhir memakai Blue Marble dan Natural Earth dari koleksi. Cantumkan [kreditnya](../credits.md).

## Batas

- Proporsi Monas mengikuti ukuran nyata, tetapi tugu dan apinya lebih tebal agar terbaca di layar ponsel.
- Kapal, bebek, satelit, dan satwa tidak berskala. Tulis keterangannya jika ukurannya dapat disalahartikan.
- `bahan::water` tidak bergerak sendiri. Bangun permukaannya di setiap frame dengan `laut::wave` atau `laut::swell`.
- `isi` dan `dalam` adalah ilustrasi, bukan data geologi.

## Tambah atau ubah model

1. Pastikan model dapat dipakai di lebih dari satu episode. Model khusus tetap di proyeknya.
2. Tulis komentar dokumentasi yang menyebut arah, ukuran, dan titik asal model.
3. Tambahkan model ke `examples/galeri.rs` dan tabel di atas.
4. Buat tekstur uji, lalu periksa model dari galeri di folder pustaka:

   ```sh
   cargo clippy --all-targets -- -D warnings
   cargo run --example galeri -- strip all -n 11 -o output/galeri.png
   ```

Simpan tekstur, hasil galeri, dan `target/` di luar Git. Aturannya sudah ada di `.gitignore`.
