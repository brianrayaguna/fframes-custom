# Properti untuk video penjelasan

Koleksi ini memuat 40 ilustrasi PNG. Sisi terpanjang setiap gambar berukuran
1.536 piksel. Gunakan kata kunci seperti *suhu*, *kaca pembesar*, *komputer*,
*medis*, *biologi*, *hewan*, *volume*, dan *tumbuhan* di katalog. Salin PNG yang akan dipakai dari
`projects/aset-bersama/ready/properti/` ke folder media episode.

## Sumber dan penggunaan

Pada 30 Desember 2026, kami mencocokkan setiap ilustrasi dengan
[indeks resmi Bioicons](https://github.com/duerrsimon/bioicons/blob/30f1dd71314bf99d22668318769e5f91834660ee/static/icons/icons.json)
dan memeriksa hasil rasterisasi. Hanya ilustrasi dari
[bagian CC0](https://github.com/duerrsimon/bioicons/tree/30f1dd71314bf99d22668318769e5f91834660ee/static/icons/cc-0)
yang masuk paket ini. Bioicons juga menyediakan karya dengan ketentuan berbeda.

[CC0 1.0](https://creativecommons.org/publicdomain/zero/1.0/) mengizinkan
penyalinan, perubahan, dan penggunaan komersial tanpa syarat atribusi.
Ketentuan tersebut tidak mencakup hak merek atau izin untuk menyiratkan dukungan
pembuat. Jika ingin memberi kredit, ambil nama pembuat dan tautan sumber dari
`licenses/packs/visual.json` di koleksi lokal. Contoh kredit untuk laptop
adalah “Ilustrasi laptop oleh Simon Dürr melalui Bioicons, CC0 1.0”.

## Pasang dan pulihkan

Siapkan Cairo dan lingkungan Python sesuai [panduan aset bersama](../README.md).
Jalankan dari akar repositori. Perintah pertama memakai sumber lokal jika ada
dan mengambil berkas yang belum tersedia dari GitHub melalui HTTPS.

```sh
python3 scripts/aset-bersama/visual/properti.py projects/aset-bersama
```

Untuk memulihkan tanpa jaringan, berikan lokasi koleksi yang menyimpan salinan
sumber di `licenses/properti/`. Uji di folder terpisah.

```sh
python3 scripts/aset-bersama/visual/properti.py projects/uji-properti --cache projects/aset-bersama
```

Skrip memeriksa batas ukuran 1 MB per berkas dan SHA-256 indeks serta tiap SVG.
Skrip menolak entri di luar CC0 dan memblokir pemuatan sumber eksternal ketika
merender. Berkas `.bin` menyimpan isi indeks dan SVG untuk pemeriksaan ulang.
Gunakan PNG untuk video. Pemasangan ulang melewati isi yang sama dan berhenti
jika nama tujuan sudah dipakai untuk isi yang berbeda. Jika versi Cairo di
mesin lain menghasilkan PNG berbeda, simpan salinan PNG dan metadata asli
untuk produksi lama.

## Tambah properti

Pilih gambar tanpa merek di [Bioicons](https://bioicons.com/). Cocokkan
judul, pembuat, dan kategori dengan entri `cc-0` pada revisi yang sama.
Tambahkan nama pendek, lokasi relatif, SHA-256 sumber, kegunaan, dan tag di
[bioicons.json](bioicons.json). Jika ilustrasi memiliki ruang transparan
berlebih, tentukan batas tampilan lewat `frame` dalam koordinat SVG.
Bangun ulang paket di folder kosong dan tinjau hasil gambarnya. Pertahankan
cadangan versi lama saat memperbarui katalog dan metadata.
