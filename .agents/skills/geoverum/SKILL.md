---
name: geoverum
description: >-
  Gunakan jika pengguna memilih profil Geoverum, meminta video pendek bernarasi
  dengan peta bergerak, atau meminta analisis maupun revisi profil ini.
  Topik geografi saja tidak cukup untuk memilih profil ini.
---

# Geoverum

Geoverum memakai peta bergerak dalam video pendek berbahasa Indonesia. Pertahankan peta selama penonton bisa mengikuti kejadian di sana. Jika penyebabnya tersembunyi di bawah permukaan atau ukurannya sulit dibayangkan, tunjukkan detail itu dari sudut yang sesuai.

Baca [aturan produksi bersama](../../bersama/produksi.md) terlebih dahulu. Ikuti [cakupan permintaan](../../bersama/produksi.md#cakupan-permintaan). Untuk analisis atau pemeliharaan profil, gunakan [aturan analisis](references/analisis.md).

## Berkas yang dibaca

Pilih [koleksi Geoverum dan aset bersama](../../bersama/aset.md#pilih-koleksi). Untuk mencari ID khusus, jalankan `just aset cari --profil geoverum`.

| Kebutuhan | Berkas |
|---|---|
| Membuat atau merevisi video | [Panduan produksi](references/panduan.md) |
| Memilih cara memperlihatkan perubahan di peta | [Contoh adegan](references/contoh.md) dan [gerak tiap lapisan](assets/gerak.rs) |
| Mencari aset, model 3D, tokoh, musik, dan efek suara | [Aset bersama](../../bersama/produksi.md#aset) |
| Mencari adegan pembanding atau memeriksa aturan | [Indeks video standar](../../../research/geoverum/README.md#video-standar) dan [asal aturan](../../../research/geoverum/dasar-aturan.md) |
| Memakai API, merender, dan memeriksa hasil | [fframes-video](../../../skills/fframes-video/SKILL.md) |
| Menilai susunan cerita dan potongan | [editing-decisions](../../../skills/editing-decisions/SKILL.md) |

## Urutan produksi video baru

Buat proyek dengan `just new NAMA --profil geoverum`. Gunakan peta tegak 9:16 pada 30 fps. Sebelum menggerakkan kamera, pilih patokan yang dapat ditemukan kembali setelah perpindahan sudut.

1. Jika rekaman narasi belum tersedia, minta rekamannya. Dengarkan seluruh narasi dan tandai waktu setiap kata.
2. Catat pertanyaan pembuka dan dugaan yang mungkin muncul. Tandai kata yang mengungkap jawaban dan kalimat penutup.
3. Cocokkan nama, tahun, satuan, dan status wilayah dengan sumber tepercaya. Periksa tahun data batas wilayah.
4. Tentukan [apa yang perlu dipahami penonton](references/panduan.md#susun-cerita) setelah tiap bagian narasi. Pilih gambar yang memperlihatkan buktinya.
5. Catat [gerak tiap lapisan](references/panduan.md#atur-gerak-tiap-lapisan) sesuai rekaman. Jika perlu berpindah sudut, pilih [patokan untuk kembali ke peta](references/panduan.md#pilih-latar).
6. Pilih aset sesuai dengan [aturan aset bersama](../../bersama/produksi.md#aset). Periksa ketajaman citra peta pada jarak kamera terdekat. Untuk peta SVG, gunakan [Camera2D](../../../skills/fframes-video/references/api.md#animation) pada kelompok peta. Letakkan caption di luar kelompok itu. Periksa tabrakan nama tempat saat kamera berhenti dan selama perpindahan.
7. Uji bagian yang paling mudah disalahpahami lebih dulu. Bandingkan hasilnya dengan adegan sejenis dari video standar.
8. Susun [suara](references/panduan.md#atur-suara) dengan `Profil::Geoverum`. Jalankan `just audio NAMA geoverum`. Periksa [keterbacaan peta](references/panduan.md#periksa-hasil) dan [berkas ekspor](../../bersama/produksi.md#pemeriksaan-akhir).
9. Buat [sampul](references/panduan.md#buat-sampul) dan laporkan hasil pemeriksaan.
