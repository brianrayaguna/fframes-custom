# Kamera dan aksi

## Rancang bidikan

Tentukan apa yang tampak pada awal, saat bukti terbaca dan sesudahnya. Tandai titik perhatian setiap tahap pada kanvas. Pilih gerakan yang menghubungkan titik tersebut.

| Perubahan | Sudut dan gerak | Hal yang dijaga |
|---|---|---|
| Orang memasuki ruang | Ikuti pandangannya setinggi mata. Turunkan pandangan ke objek yang disentuh. | Tepi pintu, tangan atau meja menjadi petunjuk jarak. |
| Tokoh kehilangan kendali | Lihat dari atas untuk menunjukkan sempitnya ruang. Untuk ancaman dari sudut korban, rendahkan kamera dan biarkan pelaku menutup cahaya. | Pertahankan arah tatapan saat berpindah sudut. |
| Identitas berubah | Tahan latar dan sejajarkan mata atau tangan. Ganti atribut dalam urutan yang dapat dikenali. | Jangan biarkan pergeseran kamera menyamarkan pembanding. |
| Rangkaian bukti | Geser menyusuri kertas atau meja. Sisakan bagian bukti lama di sisi keluar saat bukti baru mulai terbentuk. | Perlambat ketika angka, nama atau arah harus dibaca. |
| Akibat meluas | Mundur dari benda ke pemiliknya. Sambung garis pandang ke tempat lain, lalu pindah skala. | Tunjukkan hubungan ukuran sebelum menghilangkan penanda lama. |
| Reaksi atau demonstrasi | Kunci kamera saat mata, pena atau isi wadah berubah. | Pertahankan titik kontak dan arah gerak. |

## Perspektif dan lensa

Untuk lukisan, gambar garis horizon, titik hilang dan ukuran benda berulang sesuai tinggi mata. Jika jarak dekat harus terasa besar, dekatkan titik pandang dan lebarkan bidang pandang. Jika subjek perlu tampak berdekatan, mundurkan titik pandang dan sempitkan bidang pandang untuk mempertahankan ukuran subjek. Untuk membaca bentuk, pilih tampak tegak lurus atau proyeksi ortografis. Hindari distorsi wajah di tepi bidang lebar.

Jika membuat acuan 3D, coba sudut pandang vertikal 50 sampai 60 derajat untuk ruang dekat, 35 sampai 45 derajat untuk percakapan, atau 20 sampai 30 derajat untuk detail dari jauh. Sesuaikan jarak kamera dan periksa ulang perspektif. Jika sisi baru objek harus terlihat, buat proyeksi atau pose baru. Perbesaran lukisan hanya mengubah bingkai.

## Lintasan

1. Hitung frame dari waktu absolut. Untuk bukti yang belum boleh terlihat, ambil frame pertama pada atau sesudah waktu kata. Untuk kontak yang sudah ditentukan, gunakan nomor frame gambar sebagai acuan bunyi.
2. Susun [Kunci](../../../../scripts/aset-bersama/inverium/src/gerak.rs) dengan waktu meningkat dan nilai `[x, y, zum]`. Gunakan zum positif. Pakai waktu lokal yang sama untuk kamera dan aksi. Hindari mengulang gerak masuk setiap kali kalimat berganti.
3. Panggil [Kamera::pada dan Panggung::new](../../../../scripts/aset-bersama/inverium/src/panggung.rs) dengan pusat awal, biasanya `(960., 540.)`. Untuk bergerak ke kanan, naikkan x kamera. Gambar akan bergeser ke kiri. Tentukan laju dari jarak ke bukti dibagi waktu tersedia. Jika belum ada patokan, coba 75 sampai 95 piksel per detik untuk penelusuran biasa. Jika lintasan terlalu jauh, pindahkan batas potongan atau ubah posisi bukti.
4. Untuk langit diam, gunakan kedalaman 0. Untuk subjek, gunakan 1. Coba 0,3 untuk latar jauh dan 1,3 untuk latar depan. Untuk label yang menempel ke bangunan, pakai kedalaman bangunan. Periksa semua tepi lapisan selama pan dan zum. Untuk satu lembar kertas, samakan kedalaman isi dan tekstur.
   Untuk tanah atau laut yang membentang ke kamera, pakai `Panggung::letak_tanah` dengan garis cakrawala dan baris tapak dari `Kamera` Python. Setiap baris bergeser menurut kedalamannya, jadi orang, guci dan bayangan tetap menempel. Hitung kedalaman lapisan tegak dari `dalam((0, LANTAI, 0)) / dalam((0, LANTAI, z))`. Fungsi ini untuk geseran mendatar dengan zum 1.
5. Jika tokoh mengantisipasi aksi, gerakkan mata, bahu dan pusat berat sebelum tangan. Gunakan `Urutan` untuk pose utuh ketika bentuk atau tumpuan berubah. Pakai `Lentur` hanya untuk perubahan kecil seperti ujung kain. Tetapkan poros dalam piksel PNG. Kunci kaki, genggaman dan bayangan kontak. Lewatkan kedipan saat penonton perlu membaca arah tatapan.
6. Jika ada gerak berulang, beri fase dan panjang siklus berbeda sesuai bahan. Uji satu siklus penuh dan sambungannya. Hilangkan gerak yang mengalahkan aksi utama.

## Kunci sasaran

Untuk `Rangkaian`, tentukan titik lukisan dan posisi layar yang harus dipertahankan pada kedalaman 1. Contoh ini mulai dengan kamera di pusat dan mata di sepertiga kiri atas.

```rust
let mut a = Arahan::baru(Saat::Awal, "mata",
    Sambung::Potong(Kamera::bidik((640., 360.), (640., 360.), 1.)), Nada::SIANG);
a.tujuan = Some(Kamera::bidik((640., 360.), (640., 360.), 1.4));
a.tahan = 6;
```

`Rangkaian` memakai `Kamera::menuju` untuk menginterpolasi transformasi layar. Pakai cara ini juga untuk satu lintasan khusus dengan `u` dari 0 sampai 1. `Kamera::pada` mengikuti kurva pusat dunia dan zum tersendiri untuk lintasan bebas. Sisakan dua frame gerak setelah rembesan dan sebelum `tahan`. Enam frame diam tambahan pada 24 fps memberi seperempat detik untuk membaca reaksi. Sesuaikan dengan aksi dan ucapan.

Sebelum melukis, ambil `adegan.pada(i).panggung.bidang_terlihat(dalam)` di setiap frame bidikan. Ambil minimum sudut kiri atas dan maksimum sudut kanan bawah per lapisan penuh. Gunakan hasil sebagai batas lukisan, termasuk koordinat negatif. Sisakan ruang ekstra untuk kabut, tepi kuas dan guncangan. Periksa juga frame tengah ketika benda di depan melewati bukti.

## Pose bertahap

1. Susun satu aksi sebagai tatapan, kepala, ancang, naik, lewat lalu tenang. Pada uji 24 fps, ancang ditahan 5 frame, dua pose naik masing-masing 2 frame dan lewat 3 frame. Pose akhir ditahan. Tokoh kedua bereaksi beberapa frame sesudahnya.
2. Buat kedipan, lirikan dan raut dari pose badan yang sama, lalu gabungkan dengan [ganti_wajah](../../../../scripts/aset-bersama/inverium/kuas/lukis_tokoh.py). Tanpa langkah ini lipatan kain dan arsiran ikut bergetar.
3. Lukis di kanvas penuh lalu potong pada kelipatan 4 piksel supaya butir menempel ke kertas.

## Peralihan

Pilih potongan langsung untuk loncatan sebab, waktu atau kejutan. Jika ruang bersambung, ikuti gerak benda atau potong saat latar depan menutup seluruh sambungan. Jika narasi beralih ke konsep, ambil bentuk dari adegan lama sebagai pusat rembesan.

Untuk potongan yang ditutup benda dekat lensa, buat siluet lebih lebar daripada layar dan taruh batas bidikan saat siluet menutup seluruh kanvas. Untuk bagian tanpa ucapan, gunakan `Saat::Frame`.

Untuk `Kuas::rembes`, berikan ID unik dan radius yang mencapai sudut terjauh. Hitung jarak vertikal dengan pengali 1,2. Gunakan `judul` untuk sapuan, `gambar` untuk judul yang hadir seketika dan lapisan terpisah untuk kata yang muncul bertahap. Sisakan waktu baca sebelum gerakan berikutnya.

## Uji sambungan dua lukisan

Untuk memeriksa [contoh reaksi](../../../../scripts/aset-bersama/inverium/examples/reaksi.rs), jalankan perintah berikut dari akar repositori. Gunakan folder kosong agar penyedia media hanya membaca bahan uji.

```sh
uji=$(mktemp -d)
alat=scripts/aset-bersama/inverium
py=projects/aset-bersama/.venv/bin/python
"$py" "$alat/contoh/adegan_lain.py" bidikan "$uji/bidikan.json"
blender -b -t 4 --factory-startup --python-exit-code 1 -P "$alat/blender/manusia.py" -- "$uji/bidikan.json" "$uji/umpan"
mkdir "$uji/gambar"
"$py" "$alat/contoh/adegan_lain.py" lukis "$uji/umpan" "$uji/gambar"
"$py" "$alat/kuas/derau.py" "$uji/gambar" --benih 397
cargo run --manifest-path "$alat/Cargo.toml" --example reaksi -- "$uji/gambar"
echo "$uji/gambar/tinjauan"
```

Contoh memakai waktu kata simulasi. Pada 24 fps, "api" memicu rembesan di F48 dan "takut" memicu potongan ke wajah di F108. Periksa tiga belas gambar dari uji 144 frame tanpa suara. Pastikan rembesan mulai di telapak pada F48 dan menyebar ke luar pada F55 dan F60. Pastikan sisa kertas hilang tanpa loncatan pada F71 dan F72. Kamera berhenti sebelum potongan. Bandingkan keraguan di F108, lirikan di F113 dan rasa takut di F117. Latar harus tetap diam. Kamera wajah memakai satu lukisan ruang untuk ketiga gambar.

Untuk menguji penggantian rekaman, berikan jalur JSON `CaptionTrack` sebagai argumen kedua setelah folder gambar. Contoh memerlukan dua kata pemicu tersebut dalam enam detik. Jika kedua kata mundur setengah detik, batas gambar dan nomor frame tinjauan ikut bergeser 12 frame. Buat pemeran, gerak dan suara episode dari narasi sendiri.
