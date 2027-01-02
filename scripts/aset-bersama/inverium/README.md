# Pustaka Inverium

Alat Blender, lukis dan Rust untuk membuat satu episode Inverium. Keputusan gaya, akting dan kamera ada di [panduan profil](../../../.agents/skills/inverium/SKILL.md).

## Siapkan sekali

- Lingkungan Python di `projects/aset-bersama/.venv`, dibuat oleh [restore.sh](../restore.sh).
- Blender. Alat mencari `blender` di `PATH`, lalu `/Applications/Blender.app`. Isi `BLENDER` untuk lokasi lain.
- Manusia dasar CC0, diambil sekali dengan [ambil_manusia.py](blender/ambil_manusia.py).
- `ffmpeg` dan `ffprobe` untuk merakit film panjang.

## Mulai episode

Jalankan dari akar repositori.

```sh
just new NAMA --profil inverium --backend skia-metal
scripts/aset-bersama/inverium/alat/gambar.sh projects/NAMA mulai
scripts/aset-bersama/inverium/alat/gambar.sh projects/NAMA semua
just preview NAMA
```

Jalankan `mulai` sebelum menyunting kode. Pilih `skia-metal` di Mac atau `skia-vulkan` pada mesin Vulkan. Templat baru mengaktifkan fitur `cli` pada `fframes_skia_renderer`. Alat mencocokkan `src/main.rs` dan `src/lib.rs` dengan sidik berkas di `.templat.json` yang dibuat oleh `just new`. Jika keduanya masih utuh, alat menambahkan dependensi `inverium` dan memasang [contoh tiga detik](contoh/mulai/daftar.py) berisi satu tempat, tiga pose, dan satu gerak kamera.

Sesudah tahap `semua`, bandingkan frame yang sama dari folder proyek. Periksa tepian tinta, butiran cat, dan urutan lapisan. Pada 24 fps, F12 berada di setengah detik.

```sh
cargo run --release -- --renderer skia-cpu frame 12 -o tinjauan/cpu
cargo run --release -- --renderer gpu frame 12 -o tinjauan/gpu
```

Untuk revisi, langsung sunting `gambar/daftar.py` dan kode episode. Biarkan alat menghasilkan `src/daftar.rs`. Jika alat mendeteksi perubahan manual pada daftar yang memiliki sidik, pindahkan perubahan itu ke sumbernya sebelum membuat ulang daftar.

## Tahap gambar

`gambar.sh <proyek> <tahap> [nama ...]` membaca `gambar/daftar.py`. Nama boleh berupa pose, adegan atau lapisan, misalnya `halaman_langit`. Tanpa nama, semuanya dikerjakan.

| Tahap | Hasil |
|---|---|
| `cek` | Memeriksa isi daftar tanpa Blender. Semua tahap lain juga menjalankannya. |
| `pose` | Umpan Blender di `gambar/umpan/`, lalu pemeriksaan sendi. |
| `tokoh` | `film/tokoh_<pose>.png`. |
| `latar` | `film/<adegan>_<lapisan>.png`, serta `media/derau.png` bila belum ada. |
| `semua` | Ketiga tahap di atas. |

- Alat melewati pose yang masukannya tidak berubah. Mengubah warna hanya mengulang lukisan. Mengubah pose, kamera atau `manusia.py` mengulang Blender.
- Lapisan latar selalu dilukis ulang. Sebutkan namanya supaya hanya lapisan itu yang dikerjakan.
- Dua Blender berjalan bersamaan. Isi `INVERIUM_BLENDER=1` bila memori kurang.
- Bila Blender gagal, log lengkap ada di `gambar/umpan/blender_0.log` dan `blender_1.log`.

## Isi daftar.py

| Nama | Isi |
|---|---|
| `TOKOH` | Bentuk kepala, rambut dan pakaian setiap pemeran. Lihat [pilihan pemeran](../../../.agents/skills/inverium/references/bengkel.md#rancang-pemeran-yang-berbeda). |
| `WARNA` | Masukan `Cat` per pemeran. Boleh kosong. |
| `ADEGAN` | `Adegan(kamera, matahari, cat, latar, lebar, lapis)`. Semua pose dan lapisan di satu adegan memakai kamera yang sama. |
| `POSE` | `Pose(adegan, tokoh, letak, hadap, pose, ekspresi, lirik, kedip, ...)`. |

- `Lapis(fungsi, z=-30)` menghitung kedalaman dari jarak dunia. Pakai `tanah=True` untuk lantai atau laut. Tanpa `z`, isi `dalam`, misalnya 0 untuk langit.
- `Pose(..., wajah_dari="penjaga_diam")` mengambil badan dari pose lain dan hanya mengganti wajah. Badan, letak dan arah hadapnya harus sama.
- `titik={"telunjuk": "ujung2.L"}` mencatat koordinat telunjuk kiri sebagai konstanta Rust, misalnya untuk pusat rembesan. Nama sendi lain ada di `sendi2d` pada JSON umpan.
- Untuk episode panjang, pecah daftar per bab. Berkas lain di `gambar/` dapat diimpor langsung, misalnya `from bab1 import ADEGAN as A1`. Nama pose dan adegan harus unik di seluruh episode.

Bentuk lengkapnya ada di [episode.py](kuas/episode.py).

## Pakai di Rust

Alat menulis `src/daftar.rs`. Jangan menyuntingnya. Setiap PNG menjadi satu konstanta `Lukisan` berisi nama berkas, letak dan kedalaman.

```rust
const PENJAGA: &[(usize, Lukisan)] = &[(0, PENJAGA_DIAM), (30, PENJAGA_TUNJUK)];

svgr!(<g>
    {p.lukisan(ctx, HALAMAN_LANGIT)}
    {p.lukisan(ctx, HALAMAN_TANAH)}
    {p.lukisan(ctx, pose_pada(PENJAGA, lokal))}
</g>)
```

| Bagian | Fungsi |
|---|---|
| [film.rs](src/film.rs) | `Film` memuat PNG saat pertama tampil. `Lukisan` dan `pose_pada` memasang letak serta pose. |
| [adegan.rs](src/adegan.rs) | `Arahan` dan `Rangkaian` menghubungkan kata, kamera, transisi, label dan aksen. |
| [panggung.rs](src/panggung.rs) | Kamera, paralaks dan tanah. |
| [gerak.rs](src/gerak.rs) | Kurva dan lintasan bebas. |
| [warna.rs](src/warna.rs) | `Nada` per suasana. |

Simpan lukisan di `film/`. Simpan suara, fon, label dan `derau.png` di `media/`. Isi `media/` dimuat seluruhnya saat program mulai.

## Rakit film panjang

```sh
just mandiri NAMA
python3 scripts/aset-bersama/inverium/alat/rakit.py projects/NAMA
```

[Rakit](alat/rakit.py) merender potongan 60 detik dalam proses terpisah. Alat menyambung gambar tanpa enkode ulang lalu memasang satu campuran suara untuk seluruh film. Hasil masuk ke nomor berikutnya di `output/NAMA-vNN.mp4`. Jika memakai `-o`, tulis jalur relatif terhadap proyek dan pilih nama yang belum dipakai.

Setelah render terputus, ulangi perintah dengan `--lanjut`. Alat memeriksa sidik sumber dan jumlah frame tiap potongan. Perubahan kode, gambar di `film/`, atau isi `media/` memicu render ulang. Jika berkas di luar folder yang diperiksa atau pengaturan lingkungan berubah, jalankan tanpa `--lanjut`. Periksa [MP4 akhir dan SRT](../../../.agents/skills/inverium/references/periksa.md).

Untuk meninjau satu bab, `cargo run --release -- render 60s..90s -o bab.mp4` di folder proyek sudah cukup.

## Contoh gaya

[Pasar pelabuhan](contoh/pelabuhan.py), [malam, tinta dan reaksi](contoh/adegan_lain.py) serta [empat pemeran](contoh/pemeran.py) adalah acuan gambar. Dua berkas pertama punya tahap `bidikan` dan `lukis` sendiri.

```sh
alat=scripts/aset-bersama/inverium
py=projects/aset-bersama/.venv/bin/python
uji=$(mktemp -d)
"$py" "$alat/contoh/adegan_lain.py" bidikan "$uji/bidikan.json"
blender -b -t 4 --factory-startup --python-exit-code 1 -P "$alat/blender/manusia.py" -- "$uji/bidikan.json" "$uji/umpan"
mkdir "$uji/gambar"
"$py" "$alat/contoh/adegan_lain.py" lukis "$uji/umpan" "$uji/gambar"
```

Untuk mencoba warna lain pada umpan yang sama, tulis pilihan `Cat` di JSON.

```sh
echo '{"gaya":"tinta","basuh":{"atasan":"#d8504a"}}' > "$uji/cat.json"
"$py" "$alat/kuas/lukis_tokoh.py" "$uji/umpan" "$uji/gambar" NAMA_POSE --cat "$uji/cat.json"
```

[Contoh reaksi](contoh/reaksi.rs) menguji dua sambungan dengan waktu kata simulasi, tanpa suara.

```sh
"$py" "$alat/kuas/derau.py" "$uji/gambar" --benih 397
cargo run --manifest-path "$alat/Cargo.toml" --example reaksi -- "$uji/gambar"
echo "$uji/gambar/tinjauan"
```

Berikan JSON `CaptionTrack` sebagai argumen kedua untuk menguji penggantian rekaman. Contoh memerlukan kata "api" dan "takut" dalam enam detik.

## Uji pustaka

`just test-inverium` menjalankan uji lukis, pengukuran, Skia, audio dan visual.
