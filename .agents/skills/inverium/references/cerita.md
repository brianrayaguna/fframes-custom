# Cerita

## Waktu kata

Setelah tempo final, jalankan kedua perintah dari akar repositori. Ganti `NAMA` dan nama berkas sesuai proyek. Buat folder `output` terlebih dahulu.

```sh
just transkrip projects/NAMA/film/narasi.wav --lang id --pause-split 0.4 -o projects/NAMA/media/caption.json
just transkrip projects/NAMA/film/narasi.wav --lang id --pause-split 0.4 --max-chars 42 -o projects/NAMA/output/NAMA.srt
```

Periksa ucapan nama, angka, satuan, negasi dan jeda terhadap rekaman di kedua hasil. Simpan jeda asli di JSON untuk `Saat::Jeda` dan `p.narasi`. Opsi `--hold-word` menyambungkan akhir kata ke kata berikutnya dan dapat menghilangkan jeda. Jika ucapan melintasi potongan, biarkan SRT mengikuti kalimat. Jika rekaman dipasang sesudah F0, masukkan frame awalnya ke `Rangkaian::susun` dan geser SRT sekali. Pertahankan waktu sumber di JSON.

## Peta cerita

1. Ringkas perubahan pemahaman penonton dalam satu kalimat. Tandai kesan pertama, hal yang menggagalkannya, bukti dan akibat akhir.
2. Untuk tiap bab, tulis siapa yang menginginkan apa, apa yang menghalangi, tindakan yang mengubah keadaan, dan akibat yang memicu bab berikutnya. Ikuti durasi cerita dan rekaman.
3. Pisahkan kejadian terdokumentasi, klaim yang diperdebatkan, legenda dan rekaan. Periksa nama, waktu, pakaian, tempat, batas dan angka. Simpan tautan, tahun data dan batas kepastian klaim di proyek. Ikuti [aturan rekonstruksi](../../../bersama/produksi.md#label-rekaan).
4. Pilih pembuka berdasarkan informasi yang dapat diketahui penonton pada saat itu.

| Bentuk narasi | Pembuka | Perubahan pertama |
|---|---|---|
| Membantah keyakinan umum | Peragakan versi populer dengan penanda legenda. | Pertahankan posisi subjek saat bukti mengubah identitas atau fungsi benda. |
| Menelusuri sebab yang jauh | Tempatkan penonton di tengah akibat yang bisa dilihat. | Ikuti satu bentuk yang menghubungkan akibat itu dengan gagasan berikutnya. |
| Membahas sistem melalui pengalaman orang | Batasi pandangan pada apa yang dilihat atau disentuh tokoh. | Mundurkan kamera atau pindah ke peta setelah pilihan pribadi menimbulkan konsekuensi luas. |

5. Jika narasi memberi jawaban di awal, bangun ketegangan berikutnya lewat pertanyaan tentang sebab atau harga yang dibayar. Jika bab mengulang informasi, gabungkan visualnya dan pertahankan narasi.
6. Pilih satu benda yang berubah fungsi, pemilik, jumlah atau arti. Saat benda itu kembali, pertahankan ciri yang membuatnya dikenali. Akhiri dengan akibat yang dapat diamati pada skala baru.

## Batas bab

Letakkan judul ketika penonton sudah memahami mengapa pembahasan berpindah. Jika ruang adegan masih berguna, kosongkan pusat perhatian untuk judul. Jika lokasi berubah, pakai bagian judul sebagai pengantar ruang baru. Ukur waktu baca sejak huruf terakhir utuh. Jika narator langsung melanjutkan kalimat, pendekkan judul atau hilangkan kartu bab. Pertahankan jeda alami dan bunyi yang menjembatani pergantian.
