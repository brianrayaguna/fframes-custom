---
name: geografi
description: >-
  Gunakan jika pengguna memilih profil Geografi, meminta revisi profil Geografi,
  atau meminta video pendek bernarasi dengan gaya peta bergerak seperti video
  Nauru, Britania, Great Lakes, Belanda, Falkland, Tristan da Cunha, Laut Kaspia,
  Zona Waktu, Virginia, Florida, Dingo Fence, atau Halifax.
  Topik geografi saja tidak cukup untuk memilih profil ini.
---

# Geografi

Profil ini mengatur video pendek bernarasi yang menjelaskan hubungan tempat lewat peta bergerak.

## Berkas yang dibaca

| Kebutuhan | Berkas |
|---|---|
| Aturan produksi. Baca sebelum menyusun adegan. | [Panduan produksi](references/panduan.md) |
| API, render, dan pemeriksaan hasil | [fframes-video](../../../skills/fframes-video/SKILL.md) |
| Susunan cerita dan penilaian potongan | [editing-decisions](../../../skills/editing-decisions/SKILL.md) |
| Cara mengukur video dan angka referensi | [Catatan pengukuran](references/pengukuran.md) |
| Contoh adegan menurut fungsinya | [Indeks adegan](../../../research/geografi/penyutradaraan/adegan.csv) |

## Urutan kerja

1. Dengarkan seluruh narasi. Catat pertanyaan pembuka, jawabannya, dan kalimat penutup.
2. Periksa nama, tahun, satuan, dan status wilayah dengan sumber. Bedakan klaim, kendali aktual, dan hasil pemungutan suara.
3. Susun adegan dengan [aturan memilih gambar](references/panduan.md#pilih-gambar-dari-narasi).
4. Buat dua sketsa untuk bagian tersulit dengan rekaman yang sama. Sketsa pertama menahan kamera. Sketsa kedua mengubah jarak atau sudut. Pilih dengan [aturan kamera](references/panduan.md#tentukan-kamera).
5. Pilih aset dan periksa izinnya.
6. Render, lalu jalankan [pemeriksaan akhir](references/panduan.md#periksa-hasil).
7. Laporkan masalah beserta waktunya, perbaikannya, dan hal yang belum diperiksa.

## Aset

1. Cari musik, efek, dan gambar di `projects/geografi-assets/katalog.html`. Jika koleksi belum ada, ikuti [petunjuk pemulihan](../../../scripts/geografi-assets/README.md).
2. Periksa [lisensi aset](../../../scripts/geografi-assets/credits.md), tahun data batas, dan resolusi citra pada jarak kamera terdekat.
3. Salin kredit lagu dari `projects/geografi-assets/licenses/audio.md` ke proyek.
4. Jika kamera mengitari objek, periksa sisi samping dan belakang objek sebelum memilihnya.

## Cakupan revisi

| Permintaan | Tindakan |
|---|---|
| Analisis | Laporkan temuan. Jangan ubah panduan. |
| Revisi satu episode | Ubah proyek episode itu saja. |
| Perubahan untuk semua video berikutnya | Ubah panduan. Jika angka referensi berubah, ubah juga catatan pengukuran. |

## Pemeliharaan profil

- Tulis aturan di panduan. Tulis angka referensi dan metode di catatan pengukuran. Tulis temuan per video dan hasil uji di `research/geografi/`.
- Uji perubahan profil di direktori sementara dengan gambar dan suara sintetis. Jangan pakai proyek produksi terdahulu.
- Ikuti [cara menambah video](../../../research/geografi/penyutradaraan/analisis.md#menambah-video) untuk memperluas data.
- Simpan media sumber di luar Git.
