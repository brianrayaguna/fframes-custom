# Durian di Hotel

Seorang tamu hotel menduga durian dilarang karena durinya tajam. Ia mengayunkan buah itu seperti senjata. Begitu kulitnya terbuka, ia mencium aromanya dan menutup hidung.

Contoh ini berdurasi 15 detik, terdiri atas 450 frame pada 30 fps. Audio memakai 15,12 detik pertama video acuan dengan tempo 0,8 persen lebih cepat agar kata "kubis" terdengar utuh. Nomor frame di bawah mengacu pada hasil render Flofarana.

## Urutan gambar pada 30 fps

| Frame | Ucapan atau kejadian | Gambar |
| --- | --- | --- |
| F0 sampai F47 | "Banyak hotel benci buah durian." | Tamu membawa durian di depan tubuh. Kedua telapak terlihat di depan buah. |
| F48 sampai F79 | "Kalian bakal didenda." | Tamu berhenti tersenyum dan melirik ke kanan. Tagihan mulai masuk pada F51. |
| F80 sampai F148 | Dugaan tentang duri yang tajam | Tamu mengangkat durian. Mulai F101, kedua tangan dan buah berpindah serentak. Kaki tetap menapak. |
| F149 sampai F244 | Alasan larangan | Durian menggelinding ke atas meja. Tangan mengangkat kulit pada F188. Jejak aroma naik dari buah yang diam. |
| F245 sampai F310 | Angka 44 | Label menyebut 44 senyawa aroma pada sampel durian Monthong. Caption hilang sampai F279 agar angka tidak muncul dua kali. |
| F311 sampai F382 | Karamel dan buah-buahan | Mata mengikuti gambar bahan. Kedua mata tertutup pada F337 dan F346. |
| F383 sampai F429 | Telur busuk, bawang, dan kubis | Telur muncul pada F383. Tamu menutup hidung pada F388. Bawang menyusul pada F407 dan kubis pada F429. |
| F430 sampai F449 | Reaksi terakhir | Tamu terjungkal ke kanan. Kelima gambar bahan tetap mengelilingi durian. |

Di [video acuan](../../../../research/flofarana/animasi.md#mata-goyang-dan-kedipan), mata paling sempit pada F340 dan F349. Di versi Flofarana, kedua kedipan terjadi tiga frame lebih awal. Jarak antarkedipan tetap sembilan frame. Tamu juga menutup hidung tiga frame lebih awal, pada F388 dibandingkan dengan F391 di acuan.

## Pemilihan aset

Ilustrator membuat tamu baru di Blender dengan alat Hypoverum. Rambut bergelombang, kemeja merah bermotif daun, dan tali tas hijau tetap terlihat saat kamera berganti sudut. Dari sepuluh pose yang dirender, lima dipakai untuk ayunan.

Foto lobi menunjukkan tempat kejadian. Foto durian utuh memperlihatkan duri yang membuat dugaan tamu masuk akal. Foto belahan durian memperlihatkan sumber aroma. Tagihan dalam adegan ini rekaan. Kebijakan hotel yang tampak di foto tidak diketahui.

Caption episode ini memakai Inter ExtraBold 66 px dengan garis dasar y = 1565 agar jari dan buah tetap terlihat. Papan, tagihan, dan label memakai Montserrat Black. [Setelan awal untuk episode baru](panduan.md#gaya-caption) tetap mengikuti panduan produksi.

## Genggaman dan ekspresi

| Pose | Susunan gambar |
| --- | --- |
| Membawa durian dan melirik | Di fframes, foto buah berada di depan badan dan lengan. Jari hasil render terpisah berada di depan foto. Render tubuh dan jari memakai kamera Blender yang sama. |
| Mengayun | Kedua tangan menggenggam satu tangkai di Blender. Foto mengikuti proyeksi pusat dan tepi buah. Saat tangkai berputar, jarak antara genggaman dan buah tetap mengikuti pose. |
| Menutup hidung | Tinta wajah mengikuti posisi dan kemiringan kepala. Lapisan tangan menutupi sebagian pipi dan mulut. Garis jari masih terlihat ketika mata berkedip. |

[Uji sambungan](../../../../research/flofarana/sambungan.md) memeriksa kontak tangan dengan manset dan tangkai di Blender. Posisi jari terhadap foto dan ekspresi baru bisa dinilai setelah semua lapisan tersusun di fframes.

## Gerak yang dapat dipakai ulang

Penyunting menyalin [gerak.rs](../assets/gerak.rs) ke proyek yang membutuhkan pola ini. Untuk episode lain, waktu mulai mengikuti kata atau tindakan yang baru. Kamera, jejak aroma, dan caption memakai waktu masing-masing.

| Fungsi | Hasil dan pemakaian |
| --- | --- |
| `pose(frame, mulai)` | Sebelum `mulai`, fungsi mengembalikan indeks 4. Mulai F101, pose dengan indeks 0, 1, 2, dan 3 masing-masing bertahan dua frame. Indeks 4 bertahan empat frame. Urutan berulang setiap 12 frame. |
| `bukaan(frame, tutup)` | Nilai 1 berarti terbuka penuh. Nilai 0 berarti hanya garis kelopak yang terlihat. Untuk kedipan ganda, penyunting memakai nilai terkecil dari dua panggilan. |
| `simpangan(frame, berhenti)` | Dalam satuan jari-jari mata, simpangan dari sasaran bernilai +0,18 selama dua frame, lalu −0,08 selama dua frame, lalu nol. Penyunting membatasi posisi pupil agar tetap di bidang putih. |

Uji Rust memakai waktu kedipan video acuan. Perintah berikut berjalan dari akar repositori tanpa foto, fon, atau rekaman.

```sh
uji=$(mktemp -d)
rustc --edition=2024 --test .agents/skills/flofarana/assets/gerak.rs -o "$uji/gerak"
"$uji/gerak"
```
