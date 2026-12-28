# Riset setelan ekspor

Laporan ini memuat dasar bagian [Ekspor](../../.agents/bersama/produksi.md#ekspor) di aturan bersama. Diukur pada 27 Desember 2026.

## Anjuran YouTube

[Halaman setelan encoding](https://support.google.com/youtube/answer/1722171?hl=en) menganjurkan MP4 dengan `moov` di depan, H.264 High, 4:2:0, 2 B-frame, GOP setengah frame rate, BT.709, serta AAC-LC stereo 48 kHz 384 kbps. Bitrate SDR pada 30 fps: 8 Mbps untuk 1080p dan 16 Mbps untuk 1440p, tanpa batas atas.

Halaman itu tidak menyebut ukuran khusus Shorts maupun resolusi tayangnya.

## Uji kompresi

Bahan: animasi 3D 5 detik pada 30 fps, dirender pada 1080 × 1920 dan 1440 × 2560. Tiap unggahan dikompres ulang dengan VP9 dua tahap untuk meniru YouTube. PSNR luma dihitung terhadap render 1440 × 2560 pada tiap frame kedua.

| Unggahan | CRF | Mbps | PSNR, tayang 1080p 1,46 Mbps | PSNR, tayang 1440p 2,8 Mbps |
|---|---:|---:|---:|---:|
| 1080p | 23 | 8,6 | 31,58 | – |
| 1080p | 18 | 19 | 31,69 | – |
| 1080p | 12 | 57 | 31,64 | – |
| 1080p diperbesar ke 1440p | 18 | 31 | 31,70 | 33,32 |
| 1440p asli | 18 | 33 | 32,19 | 35,20 |

- Bitrate unggahan di atas CRF 18 tidak menaikkan mutu setelah kompresi ulang.
- Render asli 1440p lebih baik daripada 1080p di kedua keadaan.
- Preset `slow` pada CRF 18 menghasilkan bitrate dan SSIM yang hampir sama dengan `medium`, dengan waktu enkode hampir dua kali lipat.

## Batas

- YouTube hanya ditiru. Belum ada unggahan nyata yang diukur.
- Bitrate 1080p berasal dari [pengukuran Sera Studio](https://serastudio.app/insights/shorts-reels-quality-loss). Bitrate 1440p adalah perkiraan.
- Acuannya render 1440p, sehingga angka 1080p memuat kehilangan akibat ukurannya.
- Hanya satu potongan video tegak yang diuji. Ukuran mendatar 2560 × 1440 memakai jumlah piksel dan setelan yang sama, tetapi belum diuji.
