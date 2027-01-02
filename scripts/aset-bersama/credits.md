# Sumber dan kredit aset bersama

Sesuaikan kredit dengan judul musik, sumber peta, tahun dan perubahan yang benar-benar dipakai. Pertahankan berkas lisensi ketika meneruskan paket aset.

Nama berkas di bawah mengacu pada folder `licenses/` di koleksi lokal.

## Musik, bunyi, huruf, dan gambar

- Musik Scott Buckley tersedia gratis dengan [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Salin kredit lagu dari `licenses/audio.md` ke deskripsi YouTube. Cantumkan tautan sumber, lisensi, dan perubahan yang dilakukan. Lihat [ketentuan pencipta](https://www.scottbuckley.com.au/library/using-this-music/).
- Halaman sumber setiap rekaman Freesound dan lisensinya tercantum di `licenses/audio.md`. Sebelas MP3 di `audio/tambahan/` cocok dengan SHA-256 pratinjau HQ dan [CC0](https://creativecommons.org/publicdomain/zero/1.0/) pada `sources.json`. Lihat contoh [kain oleh IENBA](https://freesound.org/people/IENBA/sounds/701647/). Suara `studio-netral.wav` merupakan olahan [room tone oleh pushkin](https://freesound.org/people/pushkin/sounds/146435/). Rincian Selat dan studio tersimpan di `licenses/selat.md` pada koleksi lengkap.
- Efek `sfx-buka-peta` berasal dari [Unfold a map oleh Breviceps](https://freesound.org/people/Breviceps/sounds/447931/), CC0. Simpan MP3 asli di `licenses/sumber/`. [Berkas produksi](buka_peta.py) memakai WAV stereo 24 bit, 48 kHz dengan pengurangan 4 dB sebelum konversi.
- Label **Orisinal** mencatat asal sintesis internal tanpa rekaman pihak ketiga. Label ini tidak memberikan lisensi publik kepada pihak lain. Periksa sumber per berkas saat mengimpor audio baru.
- PNG di `ready/properti/` berasal dari bagian CC0 [Bioicons](https://bioicons.com/). Cocokkan nama, pembuat, tautan, dan checksum di `licenses/packs/visual.json`. Periksa merek dan konteks pemakaian sebelum menerbitkan.
- Font statis berasal dari berkas variabel Google Fonts. Teks SIL OFL 1.1 tersedia untuk Inter (`Inter-OFL.txt`), Montserrat (`Montserrat-OFL.txt`), dan Source Serif 4 (`SourceSerif4-OFL.txt`). Sertakan pemberitahuan hak cipta dan OFL jika berkas font ikut dibagikan. Nama-nama ini pilihan produksi berdasarkan bentuk huruf yang terlihat di referensi.
- Rock Salt dan Permanent Marker berasal dari Google Fonts dengan Apache License 2.0 (`RockSalt-Apache-2.0.txt`, `PermanentMarker-Apache-2.0.txt`). Keduanya dipakai untuk pita nama dan judul Inverium.
- Manusia dasar di `manusia-cc0/` berasal dari [MakeHuman](https://github.com/makehumancommunity/makehuman) pada commit `a8bc2d54`. Jala, target bentuk, ekspresi, rangka, dan bobotnya dirilis dengan CC0 1.0 (`manusia-cc0/LICENSE.ASSETS.md`), jadi tidak wajib atribusi. Kode MakeHuman yang berlisensi AGPL tidak disalin. Unduh dengan `python3 scripts/aset-bersama/inverium/blender/ambil_manusia.py`.
- Bendera berasal dari [flag-icons](https://github.com/lipis/flag-icons), termasuk bendera pada karakter. Ikon berasal dari [Tabler Icons](https://github.com/tabler/tabler-icons) 3.60.0. Pertahankan pemberitahuan MIT flag-icons (`flag-icons-MIT.txt`) dan MIT Tabler (`tabler-MIT.txt`) saat membagikan materi terkait. Periksa juga ketentuan merek atau lambang yang ditampilkan.
- [Paper004](https://ambientcg.com/view?id=Paper004) dari ambientCG berlisensi [CC0](https://docs.ambientcg.com/license/). Untuk latar 2D, ambil berkas Color. Displacement, Normal dan Roughness dipakai bila membuat pencahayaan material.
- Komponen karakter, ilustrasi dan lapisan visual di `art.py` digambar secara programatis. Karakter negara menggabungkan bagian orisinal dengan bendera berlisensi MIT.

## Peta dan citra

| Sumber | Jika dipakai dalam episode |
| --- | --- |
| [Blue Marble Next Generation](https://science.nasa.gov/earth/earth-observatory/blue-marble-next-generation/base-topography-bathymetry/) | Tulis "Blue Marble Next Generation, Agustus 2004, Reto Stöckli, NASA Earth Observatory / NASA GSFC". Sebutkan pemotongan atau pewarnaan. Ikuti [pedoman NASA](https://science.nasa.gov/earth/faq/). Hindari kesan bahwa NASA mendukung produksi. |
| [Natural Earth](https://www.naturalearthdata.com/about/terms-of-use/) | Vektor dan raster berada di domain publik. Kredit yang disarankan "Made with Natural Earth". |
| [GEBCO 2026](https://www.gebco.net/data-products/gridded-bathymetry-data) | Cantumkan sitasi di bawah. Beri tahu pembaca bila data berubah. Perhatikan syarat dan batas penggunaan (`GEBCO-2026.pdf`). Hindari penggunaan untuk navigasi. |
| [Sentinel-2 L2A](https://dataspace.copernicus.eu/terms-and-conditions) | Untuk JPEG olahan, gunakan "Contains modified Copernicus Sentinel data 2024". Untuk data asli, gunakan "Contains Copernicus Sentinel data 2024". Citra 15 Juni 2024 diambil dari Earth Search dan Sentinel COGs. |
| [OpenAerialMap](https://openaerialmap.org/about/) | "Causeway Nusa Penida Port, Mangtoya, 7 Januari 2026, contributors of Open Imagery Network, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/), [sumber](https://api.openaerialmap.org/meta/69785682fe42e7342413c2e0)." Untuk PNG, sebutkan pengecilan ukuran dan penerapan mask transparansi. Periksa lisensi setiap citra baru. |
| [Terrain Tiles](https://registry.opendata.aws/terrain-tiles/) | Tile Skadi S09E115. Untuk relief Bali, tulis "Terrain Tiles, Mapzen. SRTM and GMTED2010 terrain data courtesy of the U.S. Geological Survey." Lihat daftar atribusi sumber (`terrain.md`) dan sesuaikan bila memakai wilayah lain. |
| [geoBoundaries gbOpen](https://www.geoboundaries.org/api/current/gbOpen/IDN/ADM1/) | Indonesia ADM1, 2017, 34 unit. Tulis "geoBoundaries, OpenStreetMap contributors, Wambacher, [ODbL 1.0](https://www.openstreetmap.org/copyright)". Sertakan metadata sumber (`../maps/boundaries/IDN-ADM1.json`). Jika menerbitkan basis data turunan, perhatikan kewajiban berbagi dengan lisensi serupa. Data ini ditujukan untuk konteks historis. |

GEBCO Bathymetric Compilation Group 2026 (2026). The GEBCO_2026 Grid – a continuous terrain model for oceans and land at 15 arc-second intervals. [doi.org/10.5285/4f68d5c7-45eb-f999-e063-7086abc036fa](https://doi.org/10.5285/4f68d5c7-45eb-f999-e063-7086abc036fa)

## Model, tekstur, dan suara tambahan

Gunakan [cadangan koleksi](README.md) untuk memulihkan seluruh bahan tambahan.

| Bahan | Sumber dan lisensi |
| --- | --- |
| Tokoh dan gerakan | [Microsoft Rocketbox](https://github.com/microsoft/Microsoft-Rocketbox), MIT. Tulis "Tokoh dan gerakan: Microsoft Rocketbox (MIT)" dan sebutkan perubahan warna atau pakaian. |
| Batu, tumbuhan, benda, tekstur, dan langit | [Poly Haven](https://polyhaven.com/license), CC0. |
| Ikan | Khronos glTF Sample Assets, BarramundiFish, CC0. |
| Karang | Smithsonian 3D Digitization, CC0. |
| Pesawat Sikorsky S-38 dan jemuran kain | Dibuat sendiri. |
| Rekaman MP3 di `audio/tambahan` | Freesound, CC0. Halaman setiap berkas tercantum di `licenses/audio.md`. WAV di folder yang sama adalah sintesis lokal. |
| Elevasi dan citra dari `alat/medan.py` | Tulis "Terrain Tiles, Mapzen/AWS Open Data" dan "Sentinel-2 cloudless 2016 oleh EOX IT Services GmbH, CC BY 4.0, s2maps.eu (berisi data Copernicus Sentinel 2016 yang dimodifikasi)". |

## Pelacakan

Sumber dan checksum unduhan (`sources.json`) · Ukuran dan SHA-256 (`inventory.csv`). Inventaris memuat berkas asli, hasil olahan, dan salinan dalam folder media. Jumlah barisnya mencakup beberapa versi objek yang sama.
