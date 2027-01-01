# Durian di Hotel

Seorang tamu hotel menduga durian dilarang karena durinya tajam. Ia mengayunkan buah itu seperti senjata. Begitu kulitnya terbuka, ia mencium aromanya dan menutup hidung.

Contoh ini berdurasi 15 detik (450 frame pada 30 fps) untuk memperlihatkan susunan lapisan, genggaman, dan gerak patah-patah Flofarana.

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

Untuk pola kedipan ganda dan jarak antarkedipan sembilan frame, lihat [analisis mata goyang](../../../../research/flofarana/animasi.md#mata-goyang-dan-kedipan).

## Pemilihan aset

Buat pemeran baru di Blender dengan alat Hypoverum. Pertahankan siluet rambut, kemeja bermotif daun, dan tali tas saat kamera berganti sudut. Dari sepuluh pose yang dirender, gunakan lima pose untuk siklus ayunan.

Gunakan foto lobi untuk tempat kejadian, foto durian utuh untuk memperlihatkan duri, dan foto belahan durian untuk sumber aroma. Beri catatan bahwa tagihan dalam adegan ini rekaan.

Contoh ini memakai `Inter-ExtraBold.ttf` 66 px dengan garis dasar y = 1565 agar jari dan buah tetap terlihat, serta `Montserrat-Black.ttf` untuk papan, tagihan, dan label. Ikuti [setelan awal panduan produksi](panduan.md#gaya-caption) untuk episode baru.

## Genggaman dan ekspresi

| Pose | Susunan gambar |
| --- | --- |
| Membawa durian dan melirik | Tempatkan foto buah di depan badan dan lengan. Render jari secara terpisah dengan kamera Blender yang sama lalu letakkan di depan foto. |
| Mengayun | Genggam satu tangkai dengan kedua tangan di Blender. Ikuti proyeksi pusat dan tepi buah untuk menempatkan foto agar jarak genggaman dan buah tetap terjaga. |
| Menutup hidung | Ikuti posisi dan kemiringan kepala untuk tinta wajah. Letakkan lapisan tangan di atas sebagian pipi dan mulut sehingga garis jari tetap terlihat saat mata berkedip. |

Jalankan [uji sambungan](../../../../research/flofarana/sambungan.md) di Blender dan `just visual` sesudah komposisi fframes untuk memeriksa posisi jari terhadap foto dan ekspresi.

## Gerak yang dapat dipakai ulang

Salin [gerak.rs](../assets/gerak.rs) ke proyek yang membutuhkan pola ini. Sesuaikan waktu mulai dengan kata atau tindakan pada rekaman baru. Atur waktu kamera, jejak aroma, dan caption secara terpisah.

| Fungsi | Hasil dan pemakaian |
| --- | --- |
| `pose(frame, mulai)` | Sebelum `mulai`, kembalikan indeks 4. Mulai frame acuan, tahan indeks 0, 1, 2, dan 3 masing-masing dua frame dan indeks 4 empat frame dalam putaran 12 frame. |
| `bukaan(frame, tutup)` | Nilai 1 berarti terbuka penuh dan 0 berarti garis kelopak saja. Ambil nilai terkecil dari dua panggilan untuk kedipan ganda. |
| `simpangan(frame, berhenti)` | Dalam satuan jari-jari mata, tambah +0,18 selama dua frame lalu −0,08 selama dua frame sebelum kembali ke nol. Batasi pupil agar tetap di bidang putih. |

Jalankan uji Rust dari akar repositori tanpa aset media.

```sh
uji=$(mktemp -d)
rustc --edition=2024 --test .agents/skills/flofarana/assets/gerak.rs -o "$uji/gerak"
"$uji/gerak"
```
