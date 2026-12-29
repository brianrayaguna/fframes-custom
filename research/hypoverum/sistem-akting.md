# Akting dan kamera Hypoverum

[Pengamatan per frame](bedah-akting.md) · [Metode ukur](ukur-akting/README.md) · [Contoh dua tokoh](../../scripts/aset-bersama/hypoverum/README.md#coba-dua-tokoh)

Pada F39143 video acuan, satu mata terlipat dan mulut terbuka dalam satu frame. Di adegan lain, tokoh mempertahankan satu raut selama beberapa putaran tawa. Pustaka memisahkan gambar tubuh, bentuk raut dan waktu gerak agar satu pose bisa dipakai dalam kedua keadaan.

## Urutan informasi dalam bidikan

Di aula, kamera di sisi kanan sudah terlihat sebelum tokoh menyadarinya. Di pasar, penonton mengikuti arah pandang pedagang ke pembeli. Pada peta, mundurnya kamera mengungkap orang yang mengamati papan. Dalam ketiga contoh ini, urutan melihat, menyadari dan bereaksi menentukan waktu perpindahan fokus.

[Daftar adegan](../../.agents/skills/hypoverum/references/panduan.md#buat-daftar-adegan) mencatat kata penentu dan kapan jawabannya boleh terlihat. Tabel berikut menunjukkan penerapan pada film bisu *Kiriman Bersayap*. Setiap rentang mencakup kedua ujungnya. Waktu reaksi mengikuti tindakan yang terlihat.

| Frame film | Tubuh | Raut | Perubahan yang terbaca |
|---|---|---|---|
| 0 sampai 40 | `KURIR` | `Senyum` | Tangan mengangkat amplop. Tepi depan kertas menutup lengan, tetapi jari masih terlihat. |
| 41 sampai 104 | `KURIR` | `Girang` | Mata terlipat saat amplop membuka. Kupu-kupu keluar dari balik lipatan. |
| 105 sampai 133 | `ATASAN` | `Tegas` | Sudut balik memperlihatkan kepala kantor. Surat masih terlihat di depan. |
| 134 sampai 150 | `ATASAN` | `Reda` | Alis terpisah dari kelopak. Gerak turun berakhir pada F139. |
| 151 sampai 169 | `ATASAN` | `Bicara` | Rahang membuka sebentar lalu menutup. |
| 170 sampai 249 | `ATASAN` | `Tawa` | Dua putaran rahang menggerakkan kumis dan bahu. |
| 250 sampai 293 | `ATASAN` | `Murka` | Pupil bergerak ke atas lalu ke samping mengikuti kupu-kupu. |
| 294 sampai 367 | `TEGURAN` | `Teriak` | Sudut rendah memperlihatkan telunjuk. Lidah bergerak di dalam batas mulut. |
| 368 sampai 479 | `GUGUP` | `Panik` | Tangan sudah menempel ke pipi saat gambar berganti. Keringat menyusul. |

Nomor frame film dan nomor frame acuan memiliki titik awal masing-masing. Perubahan `Reda` dimulai pada F134 film. Nilai `Raut::Reda.pada(0)` berlaku pada F134 dan `Raut::Reda.pada(5)` pada F139. Pencarian langsung ke F139 memberi pose yang sama dengan pemutaran sejak awal.

## Biaya menggambar

Keempat [pose tubuh](../../scripts/aset-bersama/hypoverum/contoh/daftar.py) memakai dua kostum dan lima tekstur dasar. Hasilnya empat PNG dengan ukuran total 9.756.342 byte. Dua gambar cukup untuk membandingkan sembilan raut pada wajah berkumis dan tanpa kumis.

| Perubahan | Bagian yang dipakai kembali | Bagian yang dihitung ulang |
|---|---|---|
| Menggeser puncak tawa atau arah pupil | Gambar tubuh, rambut dan cahaya | Nilai `Mimik` pada waktu lokal |
| Mengubah ekspresi tetap atau letak tinta | PNG tubuh polos dan patokan kepala | Rias dan daftar Rust |
| Mengubah sudut hingga sisi lain terlihat | Kostum dan tekstur | Tubuh, proyeksi patokan dan rias |
| Mengubah warna atau lipatan jas | Bentuk tubuh dan arah pose | Tekstur terkait, tubuh yang memakainya dan rias |

[Blender](../../scripts/aset-bersama/hypoverum/alat/tokoh.py) memproyeksikan pusat kepala, arah atas, radius, titik pijak dan patokan benda. [Rias](../../scripts/aset-bersama/hypoverum/alat/rias.py) mengurangi semua posisi dengan batas kiri atas potongan PNG. [Tokoh](../../scripts/aset-bersama/hypoverum/src/wajah/mod.rs) menerapkan pencerminan, putaran, perubahan tinggi dan kabur pada satu kelompok. Dengan begitu, kumis tetap berada di atas bibir saat kepala miring.

## Garis dan jarak

Pada gambar jauh, massa rambut dan sudut bahu menentukan siluet. Pada jarak sedang, sela putih antara alis dan kelopak membedakan mata terbuka dan tertutup. Pada jarak dekat, ketebalan pangkal alis, tarikan sudut bibir dan arah kerut pipi membedakan dua ekspresi dengan bukaan mulut serupa.

Di [modul gambar](../../scripts/aset-bersama/hypoverum/src/wajah/gambar.rs), kekuatan detail sekunder mengikuti `(lebar_wajah - 70) / 83` dengan batas 0 dan 1. Satuannya piksel kanvas. Lebar 70 menyisakan bentuk utama. Pada 153, detail sekunder tampil penuh. Lebar kepala berambut yang dipakai dalam [pengukuran tinta](hasil-wajah.md) mencakup bagian di luar bidang wajah ini.

## Proyeksi dan perpindahan fokus

[Kamera](../../scripts/aset-bersama/hypoverum/src/panggung.rs) memakai x ke kanan, y menjauh dan z ke atas. Untuk kamera tanpa rotasi, jarak maju `d` sama dengan `y_benda - y_kamera`. Posisi horizontal pada kanvas adalah `pusat_x + f × (x_benda - x_kamera) / d`. Saat kamera bergeser dan panjang fokus tetap, benda diam pada jarak 1 T bergeser dua kali sejauh benda pada jarak 2 T.

Di pasar, empat [nat lantai](ukur-akting/nat.csv) pada F19800 bertemu dekat x531 dan y175. Satu kelompok garis memberi satu titik hilang. Arah cakrawala masih memerlukan kelompok kedua atau informasi kemiringan kamera. [Perpindahan lapisan](ukur-akting/ruang.csv) memperlihatkan perubahan skala lokal selama kamera bergerak.

Pada [bidikan pasar](ukur-akting/pasar.csv), tepi kuat di wilayah pembeli naik dari 0% pada F20079 menjadi 7,546% pada F20086. Tepi pedagang masih terbaca pada F20086 dan hilang pada F20096. Selama beberapa frame, penonton bisa melihat reaksi pembeli dan penyebabnya sekaligus. Di [aula](ukur-akting/aula.csv), kedua wilayah hampir kehilangan semua tepi sebelum kamera di kanan terlihat tajam. Kontras dan gerak juga memengaruhi [ukuran tepi](ukur-akting/README.md#fokus).

## Ketepatan waktu tawa

Pengukuran memakai jarak vertikal dari bawah kumis ke bibir bawah pada video acuan. Kalibrasi memakai F66662 sampai F66701. Kedua model memakai sampel yang sama. Model dua pose berganti tinggi tiap tujuh frame. Model delapan titik mengikuti puncak, lembah, jeda dan penutupan rahang. Parameter tetap selama 120 frame berikutnya.

| Galat mutlak dalam piksel sumber | Dua pose | Delapan titik |
|---|---:|---:|
| Rata-rata F66702 sampai F66741 | 20,15 | 2,08 |
| Rata-rata F66742 sampai F66781 | 19,80 | 4,03 |
| Rata-rata F66782 sampai F66821 | 20,43 | 4,22 |
| Rata-rata seluruh sampel uji | 20,13 | 3,44 |
| Galat terbesar | 63 | 8 |

Galat rata-rata turun 82,9% untuk satu ukuran bukaan pada satu bidikan. Perubahan skala kepala dan amplitudo ikut memengaruhi galat. [Hasil ekspor](hasil-wajah.md#tawa) membandingkan puncak dan bukaan yang tampak pada gambar setelah kompresi.
