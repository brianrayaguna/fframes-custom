# Suara per adegan

Ikuti [panduan audio](../../../bersama/audio.md) dan gunakan `Profil::Inverium` dari [modul produksi](../../../../scripts/aset-bersama/audio/README.md#campuran-episode). Masukkan narasi dan waktu kata yang sama dengan daftar adegan. Pilih musik orisinal atau berizin untuk episode. Gunakan referensi untuk mempelajari hubungan antarunsur.

## Tentukan apa yang terdengar jelas

Pada tiap perubahan, catat kata yang harus terdengar, sumber bunyi, jarak, awal, waktu aksen, akhir gema dan lapisan yang mengalah. Jika pendengar sudah mengenali ruang dan tidak ada perubahan penting, teruskan suara yang ada.

| Momen | Hubungan musik, ruang dan aksi |
|---|---|
| Masuk ke suatu tempat | Awali dengan suara ruang. Saat pandangan mendekat ke tangan, naikkan detail bahan dan kurangi pantulan jauh. Jika kembali ke bidikan luas, pulihkan jarak. |
| Rasa ingin tahu | Pilih pola pendek bersela. Sisakan ruang frekuensi tengah untuk narasi. Pertahankan pola saat sudut berubah tetapi pertanyaan masih sama. |
| Ancaman mendekat | Bangun tekanan lewat nada rendah panjang, jarak ketukan yang menyempit atau hilangnya bunyi lingkungan. Pilih satu perubahan yang mengikuti tindakan. |
| Koreksi atau lelucon | Lepas satu lapisan sebelum kata penentu. Tempatkan aksen singkat saat atribut berubah. Jika jeda dan ekspresi sudah menjelaskan koreksi, hilangkan aksen. |
| Perhitungan atau bukti berurutan | Pakai bunyi alat saat operasi penting terjadi. Lewati bunyi untuk setiap karakter, pan dan pergeseran label. |
| Kehilangan | Pindahkan perhatian ke sisa ruang. Biarkan satu ekor bunyi memudar. Ikuti [aturan korban](../../../bersama/produksi.md#topik-sensitif-dan-korban). |
| Judul bab | Jika aksi berakhir, biarkan aksen terakhir mereda sebelum judul dibaca. Jika latar baru perlu diperkenalkan, masukkan warna bunyi baru ketika judul terbentuk. Tunda pola penuh sampai kalimat berikutnya. |
| Penutup | Jika motif lama kembali dengan arti baru, ubah register, kepadatan atau jaraknya. Biarkan bunyi selesai setelah kalimat terakhir jika durasi memungkinkan. |

## Pasang aksen

Jika kontak terjadi pada pemicu gambar, pasang aksen di `Arahan` yang sama. Misalnya, baut menyentuh lantai pada kata "jatuh". Ukur waktu puncak dari awal efek. Tentukan gain dengan mendengarkan campuran.

```rust
jatuh.aksen = Some(inverium::Aksen {
    berkas: "baut.wav", puncak: 0.08, antisipasi: true, gain_db: -7.,
});
```

Untuk kontak di F72, awalan efek di atas mulai pada 2,92 detik dan puncaknya pada 3,00 detik. Jika bunyi dapat membocorkan jawaban, gunakan `antisipasi: false`. Trek mulai tepat di F72. Sistem menyisakan hingga 5 ms sebelum puncak untuk peredam klik mixer. Jika kontak terjadi di tengah aksi, gunakan `p.kontak` pada frame global hasil penjumlahan awal bidikan dan frame lokal kontak. Hindari memasang bunyi yang sama dua kali.

Gunakan [modul produksi](../../../../scripts/aset-bersama/audio/README.md#campuran-episode) dan transkrip yang dipakai untuk menyusun rangkaian. Contoh ini memasang narasi dan semua kontak terpilih. Tambahkan musik dan suasana menurut kebutuhan bab.

```rust
fn audio(&self) -> fframes::AudioMap<'_> {
    let p = Profil::Inverium;
    let suara = p.narasi(self.adegan.narasi("narasi.wav"), Some(&self.caption));
    std::iter::once(suara).chain(self.adegan.aksen()).collect()
}
```

Untuk gerakan di luar layar, tempatkan bunyi sebelum sumber terlihat hanya jika penonton boleh menduganya. Untuk benda yang sama di dua sudut, lanjutkan ekor rekaman pertama. Jika kamera beralih dari ruangan ke ingatan, coba redam suara luar dan sisakan satu bunyi penghubung. Bandingkan versi dengan dan tanpa bunyi itu.

Putar dalam mono tanpa gambar. Jika angka atau akhir kata tertutup, kurangi lapisan penyebabnya pada frasa tersebut. Jika musik naik turun di antara kata, periksa waktu bicara dan jeda sebelum mengubah level seluruh trek. Ukur ulang AAC. Jangan menyimpulkan level trek terpisah dari kenyaringan master referensi.
