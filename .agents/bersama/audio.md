# Audio lintas profil

## Pilih lapisan

1. Dengarkan narasi dahulu. Cari [aset yang sesuai](aset.md) berdasarkan tindakan, suasana, durasi, atau tempo. Periksa lisensinya.
2. Untuk [musik orisinal](../../scripts/aset-bersama/audio/README.md), gunakan campuran utuh atau pilih lapisan instrumen yang dibutuhkan. Mulai semua lapisan dari posisi sumber dan waktu yang sama. Hindari menumpuk versi utuh dengan lapisan penyusunnya.
3. Gunakan [efek dan latar](../../scripts/aset-bersama/audio/efek.md) sesuai konteks. Periksa sambungan latar berulang dengan mendengarkan dua putaran. Beri ruang untuk konsonan dan akhir kata narator.

## Tempatkan dan ukur

1. Untuk aksi dengan kontak, letakkan aksen bunyi pada frame kontak. Jika kontak terjadi pada detik 2,400 dan aksen berada 0,085 detik dari awal berkas, mulai trek pada detik 2,315.
2. Jika berkas memakai `offset` atau `rate`, ikuti [rumus waktu aksen](../../skills/fframes-video/references/audio.md#timing-an-accent).
3. Jika satu gerak melintasi beberapa sudut, teruskan satu bunyi.
4. Pertahankan jeda dalam rekaman narasi.
5. Ikuti target kenyaringan proyek atau platform. Jika tidak ada, pakai target di panduan profil.
6. Ukur ulang puncak sejati setelah enkode AAC. Jaga nilainya di bawah −1 dBTP.

Nilai `accent` di katalog memakai detik dari awal berkas. Gunakan sebagai titik awal. Dengarkan hasilnya saat efek memiliki beberapa puncak. Hitung posisi kontak dengan FPS episode. Periksa campuran pada pengeras suara kecil dan dalam mono.
