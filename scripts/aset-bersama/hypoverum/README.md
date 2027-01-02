# Pustaka Hypoverum

Gunakan [panduan produksi](../../../.agents/skills/hypoverum/references/panduan.md) untuk menentukan apa yang harus terlihat. Pilih [kostum, pose dan latar](#isi-yang-tersedia) di sini. Untuk menilai raut, buka kategori Hypoverum di `projects/aset-bersama/katalog.html`. Gunakan [gambar siap pakai](#pakai-gambar-dari-koleksi) jika sudut dan pakaian sesuai. Jika koleksi lokal belum tersedia, buat kedua lembar dengan [contoh dua tokoh](#coba-dua-tokoh).

Blender menggambar tubuh dari sudut kamera yang dipilih. Tahap `wajah` menyimpan pusat, jari-jari dan kemiringan kepala. Untuk mengubah tatapan atau waktu reaksi, atur [mimik di Rust](#akting-wajah). Jalankan Blender lagi hanya jika pose, kostum, bentuk kepala atau sudut pandangnya berubah.

## Siapkan alat

Untuk membuat gambar tubuh baru di macOS, siapkan [Blender 5.2](https://www.blender.org/download/), `uv`, dan FFmpeg. Jika Blender tidak berada di `/Applications/Blender.app`, isi variabel `BLENDER` dengan jalur program Blender. `uv` mengunduh `skia-python`, `numpy`, dan `scipy` saat pertama kali dijalankan.

Untuk memuat gambar dari koleksi, cukup gunakan fframes dengan Skia. Efek tanah, peralihan dan warna memerlukan Skia. Renderer CPU bawaan fframes tidak menggambarnya.

## Pasang di proyek

Dari akar repositori, buat proyek baru. Untuk video tegak, hilangkan `--format landscape`.

```sh
just new loket --profil hypoverum --format landscape --backend skia-metal
```

Di bagian `[dependencies]` pada `projects/loket/Cargo.toml`, tambahkan satu baris.

```toml
hypoverum = { path = "../../scripts/aset-bersama/hypoverum" }
```

Untuk [latar dan benda nyata](#latar-dan-benda-nyata), tambahkan `features = ["latar"]` ke entri `hypoverum`. Fitur ini sudah mencakup `judul`. Untuk [judul 3D](#judul-dan-caption) saja, cukup `features = ["judul"]`. Tambahkan `"3d"` dan `"wgpu"` ke daftar fitur `fframes` yang sudah ada. Untuk berbagi tekstur raster dengan Skia di Mac, tambahkan `"metal-wgpu"` pada `fframes_skia_renderer`. Periksa [jalur GPU](../../../skills/fframes-video/references/3d.md#choose-a-renderer) dan pakai [ukuran ekspor](../../../.agents/bersama/produksi.md#ekspor) saat menyiapkan video akhir.

## Pakai gambar dari koleksi

Di `projects/aset-bersama/hypoverum/`, `raut.png` dan `ekspresi.png` adalah lembar untuk memilih ekspresi. `ruang.png`, `benda.png`, dan `kostum.png` menampilkan latar, benda, dan pakaian yang bisa digambar. Folder `film/` berisi empat gambar tubuh bermuka polos. `daftar.rs` menyimpan posisi kepala dan kaki pada setiap gambar. Salin gambar bersama patokannya agar gerak mata dan mulut mengikuti tubuh.

Untuk mencoba seluruh lembar raut tanpa Blender, mulai dari proyek baru yang sudah [terhubung ke pustaka](#pasang-di-proyek). Jalankan dari akar repositori.

```sh
koleksi=projects/aset-bersama/hypoverum
proyek=projects/loket
mkdir -p "$proyek/film" "$proyek/examples"
cp "$koleksi/film/kurir.png" "$koleksi/film/atasan.png" "$proyek/film/"
cp "$koleksi/daftar.rs" "$proyek/src/"
cp scripts/aset-bersama/hypoverum/contoh/raut.rs "$proyek/examples/"
cp projects/aset-bersama/fonts/Montserrat-Black.ttf "$proyek/media/"
(cd "$proyek" && cargo run --release --example raut -- frame 45 -o gambar/raut)
```

Untuk pose menunjuk atau tangan di pipi, salin juga `teguran.png` atau `gugup.png`. Jika episode sudah memiliki `src/daftar.rs`, simpan patokan koleksi sebagai `src/loket.rs`. Muat lewat `mod loket;`. Panggil misalnya `loket::ATASAN`. Tahap `wajah` menulis patokan ke `src/daftar.rs` dan `gambar/polos/daftar.json`. Keduanya mengikuti nama yang terdaftar di `WAJAH` dan `AKTING`.

## Coba dua tokoh

Untuk menggambar dari awal, gunakan proyek baru agar daftar gambar episode lain tetap utuh. Jalankan dari akar repositori setelah memasang pustaka. Contoh ini memakai [daftar kamera dan pose](contoh/daftar.py) serta [lembar raut Rust](contoh/raut.rs). Keduanya bisa dipakai tanpa berkas dari episode lain.

```sh
pustaka=scripts/aset-bersama/hypoverum
proyek=projects/loket
mkdir -p "$proyek/gambar" "$proyek/examples"
cp "$pustaka/contoh/daftar.py" "$proyek/gambar/"
cp "$pustaka/contoh/raut.rs" "$proyek/examples/"
cp projects/aset-bersama/fonts/Montserrat-Black.ttf "$proyek/media/"
"$pustaka/alat/gambar.sh" "$proyek" semua
"$pustaka/alat/gambar.sh" "$proyek" ekspresi
(
  cd "$proyek" || exit 1
  cargo run --release --example raut -- frame 0,5,25,45,67 -o gambar/raut
  cargo run --release --example raut -- inspect --all-frames
)
```

| Hasil di proyek | Yang diperiksa |
|---|---|
| `gambar/raut/45.png` | Sembilan raut pada kurir dan kepala kantor. Bandingkan letak bibir dengan dan tanpa kumis. |
| `gambar/raut/0.png` dan `5.png` | Alis pada `Reda` turun. Mulut pada `Tawa` membuka. |
| `gambar/raut/25.png` dan `67.png` | Perhatikan letak lidah pada `Teriak` dan tetes keringat pada `Panik`. |
| `gambar/ekspresi.png` | Dua puluh enam ekspresi tetap, masing-masing dengan dan tanpa kumis. |
| `film/` dan `src/daftar.rs` | Empat tubuh tanpa tinta wajah dan empat konstanta `Tokoh`. Lembar raut memakai `KURIR` dan `ATASAN` agar sudutnya tetap sama. |

Contoh memakai Skia CPU. Kesembilan raut tampil bersamaan selama 80 frame. Bukaan `Bicara` ditahan pada 0,78 untuk membandingkan bentuk bibir. Setelah memilih raut, pindahkan pengaturan yang diperlukan ke [adegan](#susun-adegan).

## Daftar gambar

Tulis pilihan setiap episode di `gambar/daftar.py`. Simpan tambahan khusus cerita di [folder episode](#tambah-gambar-untuk-episode). Gunakan nama keluaran yang bisa menjadi pengenal Rust, misalnya `kurir` atau `kurir_diam`. Tahap `wajah` mengubah nama ini menjadi huruf kapital di `src/daftar.rs`.

```python
KAIN = ["jas_kurir", "lengan_kurir", "celana_jas"]
KAMERA = {
    "kurir:senang": (1.30, .72, 4, 4800, (-.27, .27, .48, 1.102)),
}
AKTING = {"kurir": ("kurir:senang", "netral", (-.075, .018), .98)}
WAJAH = {"kurir_diam": ("kurir:senang", "senyum", 0, "netral")}
ALAM = []
RUANG = []
BENDA = []
```

- Isi `KAMERA` dengan pasangan `kostum:pose`. Urutannya jarak, tinggi kamera, dongak dalam derajat, piksel per T dan batas gambar. Satu T sama dengan tinggi satu tokoh.
- Ukur batas kiri, kanan, bawah dan atas dalam T dari titik di antara kaki. Jika tangan atau benda terpotong, lebarkan batas terkait.
- Untuk kamera datar, gunakan setidaknya `f / jarak × lebar berkas / lebar kanvas` piksel per T. Ambil jarak terdekat dalam bidikan. Saat kamera mendongak atau menunduk, periksa resolusi bagian tubuh yang paling dekat ke lensa.
- Isi `AKTING` dengan pose, cahaya, geseran pusat tinta dan skala. Isi `WAJAH` dengan pose, nama ekspresi, nomor gambar 0 atau 1 dan cahaya. Jika perlu [mengatur letak sendiri](#akting-wajah), tambahkan geseran dan skala. Beri nama keluaran berbeda walau posenya sama.
- Pilih `netral` untuk warna asli, `siang` untuk cahaya hangat atau `malam` untuk bayang kebiruan. `senja` datang dari kanan, `sorot` dari atas, dan `api` dari kiri bawah. Ketiganya memberi dua nada bertepi tegas dan garis tepi berwarna. Tambahkan `:balik` untuk mencerminkan arahnya, misalnya `api:balik` untuk api di kanan tokoh.
- Ukur geseran dalam jari-jari kepala. Sumbu x ke kanan dan y ke bawah mengikuti kemiringan kepala.
- Untuk `KAIN`, `ALAM`, `RUANG` dan `BENDA`, tulis hanya nama yang dipakai. Jika daftar kosong atau tidak ada, alat melewati kelompok itu. Nama di baris perintah menggantikan pilihan dalam daftar untuk tahap itu.

## Buat gambar

Jalankan `scripts/aset-bersama/hypoverum/alat/gambar.sh projects/loket semua` dari akar repositori untuk membuat seluruh isi daftar. Tahap `ekspresi` dijalankan terpisah.

| Yang berubah | Tahap yang perlu dijalankan, sesuai urutan | Berkas yang diperbarui |
|---|---|---|
| Tekstur pakaian | `kain`, `tokoh`, `wajah` | `gambar/kain/`, `gambar/polos/`, `film/` dan `src/daftar.rs` |
| Pose, garis kepala, kostum atau kamera | `tokoh`, `wajah` | PNG dan JSON tubuh, gambar siap pakai dan patokannya |
| Geseran wajah, skala, cahaya, ekspresi tetap atau jenis keluaran | `wajah` | `film/<nama>.png` dan `src/daftar.rs` |
| Tatapan, waktu atau bentuk raut bergerak | Render dari Rust | Gambar atau video hasil render |
| Langit, tanah, pohon atau dahan | `alam` | Latar di `film/` |
| Lantai, dinding, fasad atau pilar | `ruang` | Latar di `film/` |
| Benda dan tulisan | `benda` | Benda di `film/` |
| Lembar pilihan ekspresi tetap | `ekspresi` | `gambar/ekspresi.png` |

Jika hanya pose kurir yang berubah, batasi pekerjaan pada pose dan keluaran terkait.

```sh
alat=scripts/aset-bersama/hypoverum/alat
"$alat/gambar.sh" projects/loket tokoh kurir:senang
"$alat/gambar.sh" projects/loket wajah kurir
"$alat/lihat.sh" projects/loket/gambar/tubuh.png 700 2 projects/loket/film/*.png
```

Jika ada beberapa keluaran dari satu pose, sebutkan semuanya setelah `wajah`. Untuk draf, tambahkan `-d` setelah `tokoh`. Sebelum ekspor, ulangi `tokoh` pada ukuran penuh lalu `wajah`. Untuk `pohon_jauh`, pilih `pohon_hijau` atau `pohon_rimbun` di `ALAM`. Jalankan tahap `alam` sebelum `benda`.

## Atur tumpuan

Jika memakai gambar lama, pertahankan PNG dan patokannya berpasangan. Untuk membuat ulang tubuh dengan celana baru, jalankan `kain`, `tokoh` lalu `wajah`. Tekstur `celana_jas` yang lama masih menyimpan lipatan tetap.

Untuk langkah ke depan, pakai `tumpu` saat beban pindah ke kaki kiri layar, `langkah` saat kaki kanan terangkat, lalu `menapak` saat kaki kanan menyentuh lantai. Pertahankan sudut kamera. Untuk pose sendiri, tambahkan entri di `gambar/tokoh_baru.py` dan daftarkan misalnya `kurir:melintas` di `KAMERA`.

```python
from pose import POSE as ADA
from tungkai import Pijak, Tumpuan

POSE = {
    "melintas": dict(ADA["langkah"], tumpuan=Tumpuan(
        kiri=Pijak(-.094),
        kanan=Pijak(.11, -.04, .065, arah=18),
        geser=(-.06, 0, -.012),
    )),
}
```

- Letakkan `Pijak(x, y, z)` di bawah pergelangan dalam satuan T. Sumbu x ke kanan layar, y menjauh dari kamera dan z ke atas. Nilai z nol menaruh sol di lantai. Atur `arah` tekukan lutut dalam derajat dari depan, positif ke kanan layar.
- Geser panggul dan dada bersama lewat `geser`. Gunakan `condong` untuk mencondongkan dada saja. [Tungkai](alat/tungkai.py) mempertahankan panjang paha dan betis, lalu menurunkan panggul seperlunya. Jika kaki di luar jangkauan, dekatkan pijakan atau pindahkan panggul.
- Jika cukup berdiri simetris, gunakan `tumpuan=None` dan atur `rapat`. Nilai 1 memberi jarak 0,188 T antarpusat pergelangan. Atur jarak antarsendi panggul lewat `lebar_panggul` di kostum, dengan nilai awal 0,160 T.
- Untuk kostum baru, pilih `potongan` sesuai panjang kain, yaitu `"jas"`, `"seragam"`, `"lab"` atau `"jubah"`. Jika tidak diisi, [pembentuk pakaian](alat/busana.py) memakai panjang atasan lama. Untuk celana, biarkan bagian lutut pada tekstur polos agar lipatan mengikuti tekukan.

Tahap `wajah` menulis patokan `TUMIT`, `UJUNG` dan `LUTUT` untuk sisi `KIRI` dan `KANAN` setelah gambar dipangkas. Gunakan `dari_titik` pada `Lembar` maupun `Tokoh`. Posisi di ruang adegan mengikuti patokan yang dipilih. Contoh ini memakai nama dari [daftar tumpuan](contoh/tumpuan.py).

```rust
let pose = match fase {
    0 => daftar::PINDAH.dari_titik(daftar::PINDAH_TUMIT_KIRI),
    1 => daftar::AYUN.dari_titik(daftar::AYUN_TUMIT_KIRI),
    _ => daftar::TIBA.dari_titik(daftar::TIBA_TUMIT_KIRI),
};
hypoverum::panggung::taruh(ctx, &kam, pose, tumit_di_lantai, Taruh::default())
```

Pertahankan `tumit_di_lantai` selama kaki kiri menumpu. Saat kamera bergerak, ikuti proyeksi titik lantai itu. Periksa ujung sepatu juga. Jika gambar dicerminkan, nama sisi tetap mengikuti gambar sumber.

Jika `tokoh` menampilkan `PERIKSA baju`, cek jarak lengan bawah ke dada dan letak simpul bahu. Jika muncul `PERIKSA celana`, cek apakah dua tungkai menyatu lagi di bawah panggul. Periksa bentuk dari kamera adegan sebelum melanjutkan ke `wajah`.

## Akting wajah

Gunakan `AKTING` saat tatapan atau raut berubah dalam satu bidikan. Setiap [`Tokoh`](src/wajah/mod.rs) menyimpan lembar tubuh, pusat tinta, jari-jari, kemiringan, warna kumis dan cahaya. Untuk ekspresi tetap, `WAJAH` menghasilkan `Lembar` dengan tinta yang sudah menyatu pada tubuh.

Untuk ekspresi bawaan, empat isian `WAJAH` mengaktifkan penyesuaian otomatis. Alat mengukur bidang terang di sekitar pusat kepala sebelum pewarnaan. Alat mencari satu letak dan ukuran untuk kedua variasi raut agar alis dan mulut tidak bergeser saat gambar berganti. Periksa hasilnya jika tangan, topi atau poni menutupi wajah.

Untuk menentukan sendiri arah pandang dan ukuran, gunakan enam isian, misalnya `("kurir:senang", "senyum", 0, "netral", (-.075, .018), .98)`. Posisi manual dan `AKTING` selalu mengikuti setelan yang diberikan.

Periksa lengkung pipi, dagu dan pangkal rambut pada gambar polos. Geser pusat tinta sedikit ke arah hadap tokoh. Saat mata jauh mendekati pelipis, periksa kembali skala dan arah geser. Jika jari menutup mata, gambar jari di lapisan depan.

Panggil `raut.pada(frame_lokal)` pada 60 fps. Mulai hitungan dari nol setiap kali tokoh berganti raut. Gunakan ID berbeda untuk setiap wajah yang tampil bersamaan agar lidah terpotong oleh garis bibirnya sendiri.

| Raut | Cara mengarahkannya |
|---|---|
| `Senyum`, `Girang` | Tahan dahi dan mata jauh. Tukar mata dekat, pipi dan mulut sekaligus pada aksen. |
| `Tegas`, `Reda` | Saat berganti ke `Reda`, `alis` turun dari 1 ke 0 dalam lima frame. |
| `Bicara` | Atur `buka` dari 0 sampai 1 sesuai rekaman. Nol menutup mulut. Kendali ini mengatur rahang tanpa membedakan fonem. |
| `Tawa` | Biarkan tiga aksen rahang dan jeda penutup berjalan dalam 40 frame. Putus saat reaksi selesai. |
| `Murka` | Arahkan `mimik.lirik` dan `mimik.lirik_y` dari −1 ke 1 pada sumbu lokal. Nilai y negatif mengangkat pupil. Cek arah layar jika tokoh dicerminkan. |
| `Teriak` | Biarkan `lidah` bergerak dua kali setiap 25 frame. Rentang mendatar −1 sampai 1. |
| `Panik` | Tekanan kelopak turun selama 15 frame. Nilai `keringat` naik dari 0 sampai 1 antara frame 6 dan 67. |

Atur `kedip` dari 0 sampai 1 untuk menutup kelopak. Atur `tekan` dari 0 sampai 1 untuk mengubah tekanan kelopak dan lipatan pada raut yang memakainya. [Garis wajah](src/wajah/gambar.rs) memakai satuan jari-jari 100. Detail sekunder memudar saat lebar bidang wajah turun dari 153 ke 70 satuan kanvas. Periksa ulang di ukuran ekspor. Lihat [data gerak dan hasil gambar](../../../research/hypoverum/hasil-wajah.md).

### Pisahkan mata

Pakai cara ini untuk mata goyang Flofarana. Tulis ekspresi tetap dengan akhiran `:tanpa_mata`, misalnya `"cemas:tanpa_mata"`, lalu tambahkan `mata_goyang` ke `BENDA`. Tahap `wajah` menulis `<NAMA>_MATA_KIRI` dan `<NAMA>_MATA_KANAN` ke `src/daftar.rs`. Isinya pusat x, pusat y, dan jari-jari dalam piksel gambar tubuh.

Kalikan jari-jari dengan skala yang sama seperti tubuh. Pada `mata_putih.png` dan `mata_pupil.png`, jari-jari 200 px sama dengan satu jari-jari mata. Geser pupil paling jauh 0,4 jari-jari dari pusat. Saat bukaan mencapai nol, ganti keduanya dengan `mata_pejam.png`.

## Susun adegan

Pertahankan media bawaan proyek untuk fon dan suara. Muat folder `film/` sekali di `main.rs`. Sisipkan potongan berikut setelah `media` bawaan siap. Berikan `Some(&gabungan)` pada `RenderOptions.media`. Contoh ini memakai `main` yang mengembalikan `Result` seperti [contoh raut](contoh/raut.rs).

```rust
use fframes::{CombinedMediaProvider, MediaDirectory, MediaProvider};

let folder = MediaDirectory::read_folder(concat!(env!("CARGO_MANIFEST_DIR"), "/film"))?;
let film = folder.process_media_source()?;
let gabungan = CombinedMediaProvider::from([&media as &dyn MediaProvider, &film]);
```

Di `src/lib.rs`, gunakan patokan yang dihasilkan `wajah`. Contoh ini memakai `ATASAN` dari [daftar dua tokoh](contoh/daftar.py). Panggil `reaksi(ctx, frame.index)` di dalam SVG adegan dengan `viewBox="0 0 1920 1080"`.

```rust
#[rustfmt::skip]
mod daftar;

use fframes::{FFramesContext, Svgr};
use hypoverum::{Kam, Kanvas, Taruh, wajah::Raut};

fn reaksi<'a>(ctx: &FFramesContext<'a, '_>, f: usize) -> Svgr<'a> {
    let kamera = Kam {
        kanvas: Kanvas::DATAR,
        x: 0., y: 0., z: 0., f: 1600.,
        dongak: 0., toleh: 0., miring: 0.,
    };
    let mimik = match f {
        0..30 => Raut::Tegas.pada(f),
        30..52 => Raut::Reda.pada(f - 30),
        _ => Raut::Tawa.pada(f - 52),
    };
    let tokoh = daftar::ATASAN.dari_kepala();
    tokoh.taruh(ctx, &kamera, [0., 0.55, 0.], Taruh::default(), mimik, 1)
}
```

- Pakai `dari_kepala()` untuk meletakkan pusat wajah di titik yang dituju. Untuk tokoh seluruh badan, gunakan `taruh` langsung dengan posisi kaki.
- Ukur letak dalam T. Sumbu x ke kanan, y menjauh dari kamera dan z ke atas. Letakkan tanah di z = 0.
- Ukur fokus `f` dalam satuan kanvas. Mulai dari 0,6 kali sisi panjang untuk lensa lebar atau 1,0 kali untuk lensa sedang.
- Saat `dongak` nol, cakrawala berada di tengah kanvas. Nilai negatif menaikkan cakrawala. Untuk memindahkan kamera, gunakan `awal.campur(akhir, halus(t, mulai, selesai))` dari [modul gerak](src/gerak.rs).
- Gambar dari belakang ke depan. Tambahkan `<defs>{penyaring(K)}</defs>` sekali di akar SVG jika memakai `kabur`. Bungkus isi adegan dengan `bingkai(&kamera, isi)` untuk menerapkan kemiringan kamera.
- Gunakan `Kam::layar` untuk menempatkan label dan percikan pada ujung benda. Periksa kembali arah pandang dan cahaya jika memakai `cermin: true`.

Lihat [modul panggung](src/panggung.rs) untuk `langit`, `bukit`, `lantai`, `bayangan` dan `taruh`. Untuk dua gambar tetap yang bergantian, gunakan `dua(t, gambar_a, gambar_b)`.

### Padukan lembaran dan latar 3D

Gunakan satu `Kam` untuk tokoh dan lingkungan. Tentukan berapa meter tinggi satu tokoh. Pada contoh ini, 1 T sama dengan 1,7 m. Gunakan satuan yang sama untuk jarak lampu, kabut dan fokus di ruang 3D.

```rust
use hypoverum::{Kam, Kanvas, panggung::titik_3d};

let titik = [0.0, 1.0, 0.8];
let kam = Kam {
    kanvas: Kanvas::TEGAK, f: 1600.0,
    x: 0.0, y: 0.0, z: 0.0, dongak: 0.0, toleh: 0.0, miring: 0.0,
};
let Some(kam) = kam.bidik(titik, (540.0, 740.0), 3400.0) else {
    return fframes::Svgr::empty();
};
let kamera = kam.kamera_3d(1.7);
let pusat = titik_3d(titik, 1.7);
```

- Gunakan `kamera` saat merender latar. Ubah setiap patokan dengan `titik_3d`. Pemetaan sumbu panggung ke ruang 3D adalah (x, z, −y). `kamera.project(pusat, 1080., 1920.)` dan `kam.layar(titik)` memberi posisi yang sama sebelum `bingkai`. Kedalaman `project` memakai meter.
- Gunakan `tinta::Lukis` untuk bayangan bertingkat dan kontur. Lapisan warna `Lukis` memakai `Unlit`. Untuk spion, render pandangan pantul dengan kamera terpisah dan batasi dengan bentuk kaca.
- Untuk latar dengan material yang bereaksi terhadap cahaya, gunakan [modul `latar`](#latar-dan-benda-nyata). Modul ini menghitung bayangan dan pantulan sekali, lalu merender tiap frame dengan raster. Periksa arah cahaya pada tubuh, bayangan kaki, dan lantai dari kamera yang sama. Periksa orientasi kiri dan kanan serta pantulan sebelum kata penentu. Siapkan renderer, tekstur dan model di konstruktor. Jika kamera dan cahaya diam, pakai kembali latar yang dirender sekali.
- Gambar lembaran sesuai sudut bidikan. Untuk titik di kepala seperti contoh di atas, gunakan `tokoh.dari_kepala().taruh(...)`. Jika gambar tubuh hanya sampai dada, pastikan potongannya berada di luar bingkai atau di balik meja.
- Pada pose netral, gunakan `rupa.cahaya_lembar(tubuh_dan_mimik, 1)` agar warna cahaya utama mengenai pakaian dan wajah bersama. Gunakan ID unik. Lewati langkah ini jika warna lampu sudah menyatu dengan pose. Warna ini tidak membuat bayangan jatuh. Gambar bayangan pada lantai sesuai arah lampu. Gunakan `bayangan` hanya untuk kontak di tanah.
- Susun latar, bayangan, tokoh dan benda depan berurutan. Gabungkan dengan `bingkai` sekali. Lembaran tidak membaca kedalaman mesh. Jika tangan bertukar sisi dengan benda, pisahkan bagian depan dan belakang atau gunakan `tokoh3d`. Untuk kemiringan kamera, sediakan gambar berlebih di tepi latar. Periksa sudut kanvas setelah rotasi.
- Periksa proyeksi patokan di awal dan akhir. Jika arah muka atau sisi benda berubah, ganti pose sesuai sudut. Jangan memutar lembaran datar untuk meniru perubahan perspektif.

### Latar dan benda nyata

Modul `latar` merender ruangan, perabot, alam, dan benda dengan bahan nyata di fframes, tanpa Blender. Bayangan dan pantulan antarbenda dihitung sekali per titik jaring, lalu disimpan di folder proyek. Perubahan kamera, tokoh, atau terang lampu tidak memerlukan hitung ulang. Perubahan jaring, bahan, letak benda, atau sumber cahaya memicu hitung ulang secara otomatis.

Mulai dari dua contoh. [`latar.rs`](contoh/latar.rs) berisi ruang siang dengan jendela, lampu, dan meja di depan tokoh. [`unsur.rs`](contoh/unsur.rs) berisi tepi danau dengan api, asap, air, ikan, dan lentera di tangan. Susun ruangan episode dari ceritanya sendiri. Jalankan perintah berikut dari akar repositori pada proyek baru.

```sh
pustaka=scripts/aset-bersama/hypoverum
proyek=projects/loket
mkdir -p "$proyek/gambar" "$proyek/examples"
cp "$pustaka/contoh/utuh.py" "$proyek/gambar/daftar.py"
cp "$pustaka/contoh/bawa.py" "$proyek/gambar/tokoh_baru.py"
cp "$pustaka/contoh/latar.rs" "$pustaka/contoh/unsur.rs" "$proyek/examples/"
"$pustaka/alat/gambar.sh" "$proyek" semua
(cd "$proyek" && cargo run --release --example latar -- frame 0.5s -o gambar/uji)
```

Di `Cargo.toml` proyek, tambahkan `"3d"` dan `"wgpu"` pada `fframes`, `"metal-wgpu"` pada `fframes_skia_renderer`, serta `pustaka_bersama = { path = "../../scripts/aset-bersama/pustaka" }`.

| Yang dibuat | Cara |
|---|---|
| Dinding dengan jendela atau pintu | `Susun::dinding` dengan daftar lubang. Jangan menyusun satu dinding dari beberapa balok karena sambungannya terlihat. |
| Perabot, tanaman, kendaraan, makanan, hewan di lingkungan | `isi_model(&muat::glb(...), warna)`, lalu `Susun::model` |
| Benda yang menutupi tokoh | Isi `depan` dengan `true`. Pasang topeng kedua dari `gambar` sebagai `<mask>` di sekeliling lembaran. |
| Pintu, tutup, atau roda yang bergerak | `Susun::bergerak`. Daftarkan posisi awal dan akhirnya di `Setelan::keadaan`, lalu campur dengan bobot di `Saat::keadaan`. |
| Lampu yang berkedip atau padam | Masukkan ke kelompok cahaya 1 atau 2, lalu ubah `Saat::terang`. |
| Matahari, lampu, layar, langit | `Sumber::Matahari`, `Titik`, `Sorot`, `Panel`, dan `Setelan::langit` dari [HDRI](../pustaka/README.md#cahaya-hdri) |
| Api, bara, asap, air | `efek::api`, `bara`, `asap`, dan `air`, dipasang di `Saat::isi`. Kalikan kelompok cahaya api dengan `efek::kedip`. |
| Hujan dan percikan | `cuaca::hujan` dan `percik` dari [pustaka bersama](../pustaka/README.md#isi). Salin simpulnya ke `Saat::isi` dengan `scene.nodes().map(\|(_, n)\| n.clone())`. |
| Bayangan tokoh pada lantai | Kapsul dan dua sepatu `Jenis::Hantu` di tempat tokoh berdiri. Bentuk ini tidak ikut tergambar. |

- Kecilkan `Susun::batas` di tempat bayangan harus tajam. Gunakan 0,1 m untuk dinding, 0,05 m untuk lantai di sekitar kaki, dan 0,025 m untuk daun meja. Gunakan `arah: 32` saat menata dan 192 untuk hasil akhir.
- Benda di `Saat::isi` diterangi cahaya di sekitar `Setelan::pantul_di` dan tidak membayangi ruangan. Letakkan titik itu di dekat benda tersebut. Pasang benda yang menetap di `Susun`.
- Atur terang keseluruhan dengan `Film::exposure`, bukan dengan mengubah semua lampu.
- Hindari bintang atau titik kecil yang sangat terang di luar fokus karena kaburnya pecah menjadi serpihan. Lukis titik itu pada langit.
- Simpan berkas `cahaya-*.bin` di luar Git. Berkas dibuat ulang saat hilang.

#### Siapkan benda sesuai narasi

Tentukan benda dan hewan dari daftar adegan. Jangan mengunduh model untuk persediaan karena ruang penyimpanan terbatas.

1. Pakai model dari koleksi jika sudah ada.
2. Jika belum ada, buat bentuknya di kode dengan bahan dari koleksi. Cara ini cocok untuk bangunan, perabot, alat, dan kendaraan sederhana.
3. Untuk bentuk yang sulit dibuat nyata, misalnya hewan berbulu, cari satu foto, video, atau model dengan izin pakai yang jelas. Sebutkan ukuran berkasnya dan minta izin pengguna sebelum mengunduh.
4. Ringankan model dan tekstur sesuai ukurannya di layar. Simpan hanya di folder episode, catat sumbernya, lalu hapus berkas unduhan mentah.

#### Benda di tangan

Kepalan tokoh bertinta dapat memegang benda nyata tanpa pemotongan manual.

1. Di `gambar/tokoh_baru.py`, tentukan titik gagang dalam T dan hitung pergelangan dengan `pegang`. [`bawa.py`](contoh/bawa.py) memakai gagang mendatar di `GAGANG`.
2. Di Rust, letakkan gagang benda pada `titik_3d(GAGANG, T)`. Render dengan `Latar::benda`.
3. Susun lembaran tokoh, gambar benda, lalu lembaran yang sama dengan `clipPath` lingkaran di sekitar kepalan. Jari menutupi gagang, sedangkan benda menutupi badan.
4. Periksa tiga frame berurutan saat benda diambil dan dilepas. Jika benda ikut berputar, hitung matriksnya dari titik gagang pada tiap pose.

### Bidik satu patokan

Jika posisi kamera di ruang sudah diketahui, gunakan `Kam::campur`. Jika ukuran dan posisi sasaran di layar yang menentukan gerak, gunakan [`Kam::bidik`](src/panggung.rs). Tetapkan sudut dan panjang fokus pada kamera awal. Berikan titik ruang dalam T, posisi di kanvas dan jumlah piksel kanvas per T pada kedalaman titik itu. Metode ini menghitung ulang x, y dan z kamera.

Pada [contoh amplop](../../../.agents/skills/hypoverum/references/panduan.md#buat-daftar-adegan), lebar lipatan sejajar layar adalah 0,20 T. Untuk mengubah lebarnya dari 160 menjadi 240 px, ubah skala dari 800 menjadi 1200 px per T. Gunakan waktu sejak awal video dalam detik.

```rust
use hypoverum::{Kam, Kanvas, gerak::{antara, halus}};

fn kamera_amplop(t: f32) -> Option<Kam> {
    let awal = Kam {
        kanvas: Kanvas::TEGAK,
        x: 0.0, y: 0.0, z: 0.0, f: 1600.0,
        dongak: 0.0, toleh: 0.0, miring: 0.0,
    };
    let lipatan = [0.0, 1.0, 0.8];
    let skala = antara(800.0, 1200.0, halus(t, 12.0, 12.8));
    awal.bidik(lipatan, (480.0, 780.0), skala)
}
```

Periksa lebar 200 px pada detik 12,40. Setelah detik 12,80, pertahankan lebar 240 px. Untuk gerak mundur, tukar skala awal dan akhir. Untuk bergeser sambil mengikuti benda, isi `lipatan` dengan titik ruang pada waktu berjalan. Jika kamera harus berhenti, ambil titik dan skala pada waktu tiba untuk semua frame sesudahnya.

- Jika `bidik` mengembalikan `None`, pakai kamera cadangan yang sudah diperiksa. Periksa skala dan jarak sebelum merender. Pada jarak di bawah 0,08 T, `taruh` menyembunyikan lembaran.
- Pakai koordinat `Kam::layar` sebelum `bingkai`. Jika memakai `bingkai`, perhitungkan pembesaran 1,04 kali terhadap pusat dan putaran sebesar `miring`. Periksa lagi posisi akhir pada hasil render.
- Jika sasaran berada di dalam gambar tokoh, gunakan titik pijak yang sesuai, misalnya `dari_kepala()` untuk pusat wajah. Periksa benda depan pada jarak terdekat agar kamera tidak menembusnya.

### Susun ruangan

Isi `RUANG` dan `BENDA` dengan nama yang dipakai. Konstanta ukuran dan titik pijaknya ada di [`benda.rs`](src/benda.rs). Gambar dari belakang ke depan.

```rust
use hypoverum::{Taruh, benda::*, panggung::*};

let biasa = Taruh::default();
{langit_langit(ctx, &frame, &kam, LANTAI_PAPAN, 2.2, 1.)}
{lantai(ctx, &frame, &kam, LANTAI_PAPAN, 1.)}
{taruh(ctx, &kam, DINDING_KANTOR, [0., 4.7, 0.], biasa)}
{dinding(ctx, &frame, &kam, DINDING_SISI, -1.6, (-2., 4.7))}
{dinding(ctx, &frame, &kam, DINDING_SISI, 1.6, (-2., 4.7))}
{cahaya_lantai(&kam, [(-1.25, 4.4), (-0.75, 4.4), (-0.35, 2.9), (-1.0, 2.9)], "#e8a45c", 0.42)}
{taruh(ctx, &kam, MEJA, [0.35, 3.5, 0.], biasa)}
{taruh(ctx, &kam, BUKU, [-0.10, 3.5, MEJA_ATAS], biasa)}
{sorot(&kam, [0.45, 3.5, 0.8], 3.2, 0.62, 0)}
```

- Samakan tinggi `langit_langit` dengan tinggi dinding. Dinding kantor setinggi 2,2 T dan selebar 3,2 T, jadi dinding sampingnya berada di x = −1,6 dan 1,6. Dinding aula setinggi 2,6 T.
- Isi `dinding` dengan letak x serta y awal dan akhir. Untuk jalan, letakkan beberapa `FASAD_*` berdiri pada jarak y yang berbeda.
- Untuk melihat meja dari atas, pakai `DAUN_MEJA` sebagai lantai dan tundukkan kamera 60 sampai 85 derajat.
- Ganti `API[langkah(t).rem_euclid(4) as usize]` setiap 7 frame. Kecilkan asap di akhir geraknya, karena asap yang memudar memperlihatkan garis di dalamnya.

| Modul | Isi |
|---|---|
| `wajah` | Pusat wajah, sembilan raut dan gerak mata, rahang, alis, lidah serta keringat |
| `panggung` | Kamera, lembaran berdiri, tanah, langit, bukit, dinding samping, langit-langit, lampu sorot, cahaya jendela, bayangan kaki, berkas cahaya, dan butiran udara |
| `gerak` | `gepeng` untuk ganti pose, `muncul`, `pantul`, `guncang`, `getar` kamera, `halus`, `cepat`, dan `langkah` |
| `benda` | Ukuran dan titik pijak pohon, perabot, api, asap, lantai serta dinding |
| `peralihan` | `geser`, `putar`, `asap` dan `tutup` di sekitar potongan, `kabur` satu layar, serta `nada` untuk kontras akhir |
| `judul` | Judul 3D yang muncul huruf demi huruf |
| `caption` | Caption satu atau dua kata |
| `latar` | [Ruangan dan benda nyata](#latar-dan-benda-nyata) dengan cahaya yang dihitung sekali |
| `efek` | Api, bara, asap, dan air nyata |
| `tinta` | Gaya tinta untuk ruang 3D: tiga lapisan, garis, cahaya bertingkat, lensa dan warna |
| `sambung` | Sambungan kamera antarbidikan di ruang 3D: maju, mundur, kibas, putar, dan gumpalan penutup lensa |
| `jar` | Jaring pahatan Blender dari `film/<nama>.jar` dan mata goyang untuk ruang 3D |
| `tokoh3d` | Tokoh 3D berbadan menyatu, pose, jari, wajah dan lengan sudut pandang orang pertama |

`latar` dan `efek` tersedia bersama fitur `latar`. `tinta`, `sambung`, `jar`, dan `tokoh3d` tersedia bersama fitur `judul`. Buat satu `tinta::Lukis` di konstruktor video, lalu panggil `gambar(frame, &scene, &kamera, &rupa)` untuk tiap bidikan. Pilih `Rupa::siang()`, `badai()`, `senja()`, `malam()`, `dalam()` atau `laut_dalam()` sebagai titik awal cahaya. Isi `gerak` untuk kabur gerak. Gunakan `fokus: Some((jarak_meter, radius_piksel_kanvas))` untuk kedalaman lensa. Pertahankan jarak fokus di bawah `jauh`. Gunakan `pijar: 0.0` saat sorotan menghilangkan tepi benda. Buat `tokoh3d::Tokoh` dari satu tekstur kuas, lalu atur `Pose` pada tiap frame.

## Sambungkan bidikan 3D

Buat satu `Sambungan` di konstruktor video. Isi awal setiap bidikan, lama video, lalu cara masuk ke bidikan yang disambung. Bidikan yang tidak ditulis memakai potongan langsung.

```rust
use hypoverum::sambung::{Arah, Cara, Sambungan};

let sambungan = Sambungan::new(&MULAI, LAMA, &[
    (1, Cara::Tutup { warna: 0xfdf8ec, arah: Arah::Naik }), // menembus awan
    (2, Cara::Kibas(34., 0.)),                              // menoleh ke kanan
    (4, Cara::Maju),                                        // masuk lewat jendela
])
.ulang(Cara::Maju); // akhir video menyambung ke awal

// Di render_frame, sebelum tinta::Lukis::gambar:
let pudar = sambungan.terapkan(n, t, 9. / 16., &mut scene, &mut kamera, &mut rupa);
```

- `n` adalah nomor bidikan dan `t` adalah detik video. Gunakan `16. / 9.` untuk video mendatar.
- Kalikan opasitas judul dengan `pudar`. Jangan mengalikan caption dengan nilai itu.
- Gerak memakai 0,20 detik terakhir dan 0,30 detik pertama bidikan. Gumpalan memakai 0,30 detik di kedua sisi. Jauhkan angka dan kontak dari rentang itu.
- `Maju` mendekati `target` kamera. Arahkan `target` ke celah atau benda yang dituju.
- Panggil `hitung()` untuk mengetahui jumlah sambungan dan potongan langsung.

## Judul dan caption

Simpan `Judul`, `Kata` dan `Peralihan` di struct video. Salin fon yang dipakai ke `media/`. Gunakan `Montserrat-Black.ttf` untuk angka dan caption. Untuk judul tempat, tanggal atau lembaga, buat `Judul` dengan `SourceSerif4-Bold.ttf`.

```rust
// Konstruktor
judul: Judul::new(include_bytes!("../media/Montserrat-Black.ttf"), K, WIDTH, HEIGHT),
kata: Kata::new(include_str!("../media/caption.json"), K),
peralihan: Peralihan::untuk(K),

// render_frame
let baris: &[&[_]] = &[&[("-6", KUNING, 1.3), (" derajat", PUTIH, 0.7)]];
let letak = Letak::di(540.0, 420.0, 170.0).miring(-12.0, 0.0, 4.0); // x, y, tinggi huruf
{self.peralihan.geser(&frame, t - waktu_potongan, 1.0)}
{self.peralihan.nada(&frame, 1.0)}
{self.judul.gambar(baris, letak, t - waktu_kata)}
{self.kata.gambar(&mut frame, ctx)}
```

Pada panggung lembaran, gambar `nada` di atas adegan dan peralihan, tetapi di bawah judul dan caption. Lewati `nada` jika `Lukis::gambar` sudah mengatur kontras. Efek ini menggelapkan tinta dan bayangan serta mencerahkan bidang terang. Angka 1.0 adalah kekuatan penuh.

`Letak::di` memakai satuan kanvas. `miring` menerima `yaw`, `pitch`, dan `roll` dalam derajat. Warna siap pakai adalah `PUTIH`, `KUNING`, dan `MERAH`.

Waktu di `caption.json` memakai detik sejak awal video. Kolom `metadata` boleh dilewati.

```json
{"cues": [
  {"start": 0.1, "end": 0.9, "words": [
    {"text": "Suhu", "start": 0.1, "end": 0.4},
    {"text": "turun", "start": 0.4, "end": 0.9}]},
  {"start": 1.2, "end": 2.0, "words": [
    {"text": "Dingin!", "start": 1.2, "end": 2.0, "metadata": {"besar": true}}]}
]}
```

Isi setiap cue dengan satu atau dua kata. Pisahkan kata penentu jika waktunya lebih lambat daripada awal cue. Ukur lebar pada 72 px untuk video tegak dan 54 px untuk video mendatar. Sisakan 12 px dari lebar bidang untuk garis tepi. Pada ekspor tegak, `just visual NAMA hypoverum --video BERKAS.mp4` memeriksa lebar `media/caption.json` dengan fon proyek. Lihat `masalah_caption` dalam laporan untuk waktu yang perlu diperiksa. Angka beserta satuannya [dihitung satu kata](../../../.agents/bersama/produksi.md#caption).

## Isi yang tersedia

| Jenis | Nama |
|---|---|
| Kostum | `kurir` berjas hijau, `kepala` berjas ungu dengan kumis, `perwira` berseragam dan bertopi pet, `ilmuwan` berjas lab, `warga` dan `senator` berkain sampir |
| `KAIN` | `jas_kurir` dan `lengan_kurir` untuk kurir, `jas_kepala` dan `lengan_kepala` untuk kepala kantor, `celana_jas` untuk kurir, kepala, perwira dan ilmuwan, `seragam` dan `lengan_seragam` untuk perwira, `lab` dan `lengan_lab` untuk ilmuwan, `jubah`, `lengan_jubah` dan `kaki_polos` untuk warga dan senator |
| Gaya rambut | `klimis` dengan jambul, `sisir` berbelah samping, `ombak` berikal di dahi, `panjang` sebahu, `sanggul` di puncak kepala, atau `None` untuk kepala botak |
| Pose | `senang`, `periksa`, `teguran`, `gugup`, `gigil`, `hai`, `bangga`, `pipi`, `hore`, `lemas`, `samping`, `tuding`, `bisik`, `duduk`, [`tumpu`, `langkah`, `menapak`](#atur-tumpuan) |
| Ekspresi tetap | `senyum`, `datar`, `bicara`, `bisik`, `murka`, `panik`, `melotot`, `melongo`, `girang`, `gila`, `ngeden`, `gigil`, `kedip`, `mohon`, `licik`, `jijik`, `lega`, `tumbang`, `syok`, `haru`, `cibir`, `cemas`, `tunduk`, `angkuh`, `curiga`, `pasrah` |
| [Raut bergerak](#akting-wajah) | `Senyum`, `Girang`, `Tegas`, `Reda`, `Bicara`, `Tawa`, `Murka`, `Teriak`, `Panik` |
| `ALAM` | `langit_malam`, `langit_siang`, `tanah_malam`, `tanah_siang`, `pohon_hijau`, `pohon_rimbun`, `pohon_ranting`, `dahan`, `daun_malam`, `daun_siang` |
| `RUANG` | `lantai_papan`, `lantai_ubin`, `jalan_batu`, `meja_atas`, `dinding_kantor`, `dinding_sisi`, `dinding_aula`, `fasad_krem`, `fasad_bata`, `fasad_biru`, `pilar`, `tirai`, `batang_gelap` |
| `BENDA` | `bukit_malam`, `bukit_siang`, `pohon_jauh`, `lentera`, `efek`, `meja`, `kursi`, `buku`, `surat`, `gulungan`, `globe`, `papan_nama`, `api`, `asap`, `mata_goyang` |

Lihat [bentuk kepala](alat/kepala.py), [kostum](alat/kostum.py), [tekstur](alat/kain.py) dan [pose](alat/pose.py).

## Tambah gambar untuk episode

Buat berkas berikut di folder `gambar/` milik proyek. Alat memuatnya jika ada.

| Berkas | Isi |
|---|---|
| `tokoh_baru.py` | `KOSTUM` dan `POSE` tambahan. Berkas ini berjalan di Blender dan tidak dapat memakai `skia`. |
| `kain_baru.py` | `KERJA` berisi tekstur pakaian |
| `wajah_baru.py` | Satu fungsi untuk setiap ekspresi, misalnya `def lelah(m, v=0)` |
| `benda_baru.py` | `KERJA` berisi benda dan latar |

Untuk membuat kostum apoteker, tambahkan dua berkas berikut. Masukkan `badan_apoteker`, `kaki_apoteker` dan `lengan_apoteker` ke `KAIN`. Pakai `apoteker:periksa` di `KAMERA` dan `AKTING`.

```python
# gambar/tokoh_baru.py
from kostum import KOSTUM as ADA

KOSTUM = {
    "apoteker": dict(ADA["kurir"], kain="badan_apoteker", lengan="lengan_apoteker", kaki="kaki_apoteker",
                    sepatu="#4d3a3a", manset="#d5dad4", lipat="#eef0ea",
                    rambut=("klimis", "#3a2c28", "#8a7468")),  # gaya, warna, warna kilat
}
```

```python
# gambar/kain_baru.py
from kain import Kain, lengan


def badan():
    k = Kain("badan_apoteker", 2048, 2048, "#eef0ea")
    k.isi("0.40,-0.05! 0.60,-0.05! 0.5,0.34!", "#5f86a8").tinta("0.5,0.34 0.505,0.7 0.5,1.05", 24, "")
    k.lipat("0.30,0.60 0.38,0.64 0.46,0.62", 24, 60)  # garis, tebal garis, tebal bayangan
    k.simpan()


def kaki():
    Kain("kaki_apoteker", 1024, 1024, "#4e5a72").simpan()


KERJA = {"badan_apoteker": (badan,), "kaki_apoteker": (kaki,),
         "lengan_apoteker": (lengan, "lengan_apoteker", "#eef0ea", "#ffffff", None)}
```

- Titik ditulis sebagai `x,y` dan dihubungkan dengan lengkung halus. Tanda `!` membuat sudut tajam.
- Pada tekstur badan, x = 0,5 adalah bagian depan, y = 0 adalah leher, dan y = 1 adalah ujung bawah baju.
- `lipat` menggambar satu garis meruncing dengan bayangan di bawahnya. Mulai garis dari ketiak, pinggang, atau tepi baju. Lipatan di siku dan ketiak dibuat otomatis menurut pose.
- Gaya rambut baru ditambahkan ke `GAYA_RAMBUT` di [`kostum.py`](alat/kostum.py).
- Isi `silang=True` pada pose jika lengan menyentuh badan selain di bahu. Tanpa itu, lengan melebur ke badan di titik sentuhnya.
- Pakai `pegang` di `pose.py` jika tangan menggenggam gagang. Fungsi itu menghitung letak pergelangan dari titik dan arah gagang.
- Untuk papan nama dengan tulisan lain, daftarkan `"papan_manajer": (papan_nama, "papan_manajer", "MANAJER")` di `KERJA`. Fungsinya diimpor dari `benda`.
- Latar tambahan bisa ditulis di `ruang_baru.py` dengan susunan `KERJA` yang sama.
- Benda di `benda_baru.py` memerlukan `Lembar` di kode proyek, yang berisi ukuran gambar, titik pijak, dan piksel per T.

### Pahat untuk ruang 3D

`alat/pahat.sh <proyek> [nama ...]` menulis tokoh dan benda sebagai jaring yang dapat dilihat dari segala arah. Daftarkan pose di `PAHAT` pada `gambar/daftar.py`, dan bentuk buatan sendiri di `KERJA` pada `gambar/satwa_baru.py`. Susunannya ada di awal [`pahat.py`](alat/pahat.py).

Di proyek, buat satu `jar::Gudang::new(akar)` di konstruktor video, lalu pasang hasil `jaring("nama")` ke `Scene`. Pakai `jar::Mata` untuk mata goyang, `goyang` untuk sisa getaran pupil, dan `kedip` untuk kelopak.

## Uji pustaka

```bash
cd scripts/aset-bersama/hypoverum
cargo fmt --check
python3 -B -m unittest discover -s tests
cargo test --release --all-features
cargo clippy --release --all-targets --all-features -- -D warnings
```

Uji Python memeriksa siluet kepala, panjang tungkai dan pemilihan aset. Uji Rust memeriksa proyeksi, titik pijak, gerak, garis wajah, waktu raut dan shader. Untuk memeriksa geometri serta tinta dari folder pustaka, gunakan proyek sementara.

```bash
proyek=$(mktemp -d)
mkdir -p "$proyek/gambar" "$proyek/src"
cp contoh/tumpuan.py "$proyek/gambar/daftar.py"
alat/gambar.sh "$proyek" kain
HYPOVERUM_PROYEK="$proyek" "${BLENDER:-/Applications/Blender.app/Contents/MacOS/Blender}" -b --factory-startup --python-exit-code 1 -P tests/uji_blender.py
uv run --no-project --python 3.12 --with skia-python --with numpy --with scipy python -B tests/uji_rias.py
alat/gambar.sh "$proyek" tokoh
alat/gambar.sh "$proyek" wajah
```

Bandingkan `pindah.png`, `ayun.png` dan `tiba.png` di `film/` pada patokan tumit kiri. Periksa siku pada `dingin.png`, lutut pada `duduk.png` dan alis pada `atasan.png`. Untuk raut bergerak, jalankan [contoh dua tokoh](#coba-dua-tokoh).
