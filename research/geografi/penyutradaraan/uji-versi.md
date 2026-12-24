# Perbandingan antarversi Iquitos dan Märket

Laporan ini mencatat hasil audit produksi sendiri. Aturan produksi ada di [panduan Geografi](../../../.agents/skills/geografi/references/panduan.md). Metodenya ada di [catatan pengukuran](../../../.agents/skills/geografi/references/pengukuran.md#audit-lokasi-dan-akibat). Interval `[awal, akhir)` mengecualikan frame akhir.

## Iquitos

Kedua versi berjalan pada 30 fps. Batas adegan ditandai secara manual dalam [catatan adegan](ruang-iquitos.csv).

| Versi | Frame peta | Penduduk | Pengiriman barang |
|---|---|---|---|
| v02 | 821 dari 1.326 (61,9%) | Pada F57, ikon warga muncul di atas foto tanpa penanda lokasi kota. | Pada F1216, kapal keluar dari bingkai dengan muatan yang masih utuh. |
| v03 | 1.224 dari 1.326 (92,3%) | Pada F54, ikon warga dan jumlah penduduk tampak di peta kota. | Pada F1185, kapal membawa tiga barang. Pada F1236, ketiga barang sudah di darat. |

Pada v02, peta muncul dalam `[0, 37)`, `[162, 632)`, `[706, 854)`, `[1003, 1076)`, dan `[1233, 1326)`. Sebanyak 24 dari 72 pasangan frame yang bergerak lolos uji perspektif. Uji itu tidak menunjukkan apakah barang sampai ke warga.

Pada v03, kapal mendekati warga pada F1206 dan karung terakhir berpindah ke darat pada F1224. Dua sisipan di luar peta memperlihatkan perakitan dan wujud rumah besi.

## Märket

Kedua pengambilan gambar memakai rekaman yang sama sepanjang 1.584 frame.

| Pengambilan gambar | Peta kawasan (frame) | Tampak atas pulau (frame) | Adegan di permukaan (frame) | Pasangan terlacak | Gerak median (px) | Median selisih skala absolut (poin persentase) |
|---|---:|---:|---:|---:|---:|---:|
| Kamera datar | 268 | 1.316 | 0 | 228 | 7,71 | 0,005 |
| Kamera perspektif dan tampak atas | 646 | 573 | 365 | 172 | 15,14 | 0,206 |

Pada pengambilan kedua, bagian mercusuar terpasang pada detik 21 sampai 22. Kedua bidang tanah dapat dibandingkan pada detik 40. Kapal mendekat pada detik 46 sampai 47.
