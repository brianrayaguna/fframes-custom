# Ruang, cahaya, dan kamera pada empat video pendek

Analisis ini menjadi dasar [tabel narasi dan kamera](../../.agents/skills/hypoverum/references/panduan.md#pilih-kamera-dari-narasi), cahaya, dan ekspresi di kedua profil bertinta. Video sumber disimpan di luar Git. Cocokkan SHA-256 sebelum mengukur ulang.

| Kode | Judul | ID YouTube | Fps | Detik | SHA-256 |
|---|---|---|---:|---:|---|
| roma | Don't cut down a tree in Ancient Rome | `WZKDv4oMnrg` | 60 | 55,2 | `589a3d4d56b0da7d9fb0eed62e210f77b35988cc8d0a226b3d1d79266172d169` |
| caesar | The True Life of Mr Ceasar | `mNUK-eiBXiU` | 30 | 56,3 | `0530bde6cccf030476585bddf5d0b69e577d5211c0bdafb29351cf45820be938` |
| ledakan | What caused the HUGE explosion? | `zVXBVQc70qk` | 30 | 58,0 | `f81c55017248457eb227201796749d9115a12598420515907ee54793ff409ec0` |
| jerman | What if Germany won WW2 | `WpiDMC9HGB8` | 60 | 89,5 | `4f801994a54e804849446a3313eb9bac05afd6c31e216eeac3f8d888d35cbec3` |

Keempatnya berukuran 1080 × 1920. Transkrip diambil lewat Monid. Waktunya per potongan kalimat, bukan per kata.

## Narasi dan kamera

| Isi narasi | Yang terlihat | Contoh |
|---|---|---|
| Sebab yang belum diketahui tokoh | Mulai dekat pada tokoh, lalu mundur sampai sebabnya terlihat | caesar 0:36 |
| Ancaman bertambah | Sosok muncul satu per satu di belakang tokoh dan cahaya meredup | roma 0:42 |
| Kekuasaan mutlak | Susunan simetris dan kamera maju pelan | caesar 0:48 |
| Hubungan dua tempat | Kamera naik sampai kedua tempat berada dalam satu bidang | roma 0:07 |
| Skala atau kekosongan | Kamera mundur cepat dan tokoh mengecil | ledakan 0:41 |
| Reaksi warga | Wajah besar di depan, kejadian kecil di belakang | roma 0:18 |
| Daftar alasan | Satu meja, kamera hampir diam, benda berganti | jerman 0:06 sampai 0:18 |

Laju skala diukur dari titik yang cocok di antara dua frame dan ditulis dalam persen per detik. Nilai negatif berarti mundur.

| Video | Laju |
|---|---|
| caesar, 0:53,8 | −27 sampai −31 |
| ledakan, 0:40,8 | −18 sampai −29 |
| ledakan, 0:52,8 | −26 |
| roma | umumnya maju 2 sampai 17 |
| jerman | di bawah 5, kecuali −11 sampai −13 pada bagian akhir |

## Kedalaman dan perspektif

- Satu bidikan memuat tiga sampai lima lapisan. Benda terdepan terpotong tepi gambar.
- Papan lantai, rak, dan deretan rumah menuju titik hilang yang sama. Garis itu mengarahkan mata ke tokoh atau sebab kejadian.
- Kontur benda jauh lebih tipis dan kontrasnya lebih rendah.

## Cahaya dan warna

`y10`, `y50`, dan `y90` adalah persentil terang pada skala 0 sampai 255. Bagian gelap adalah piksel di bawah 45.

| Video | y10 | y50 | y90 | Gelap | Kejenuhan rata-rata |
|---|---:|---:|---:|---:|---:|
| roma | 18 | 135 | 227 | 23% | 43% |
| caesar | 18 | 99 | 215 | 23% | 36% |
| ledakan | 29 | 92 | 222 | 19% | 29% |
| jerman | 45 | 132 | 210 | 10% | 26% |

Tubuh memakai dua nada dengan batas tegas. Sisi yang menghadap jendela, api, atau lampu mendapat garis tepi berwarna. Wajah tetap menjadi bidang paling terang walau ruangan gelap.

## Wajah

- Garis mata tidak selalu di tengah. Letaknya naik saat tokoh mendongak, turun saat menunduk, dan mendekati tepi kepala saat menoleh.
- Raut terkejut memakai bayang ungu dari dahi dengan garis tegak. Raut cemas memakai alis dan mulut bergelombang.

## Tempo dan suara

| Video | Potongan | LUFS terintegrasi |
|---|---:|---:|
| roma | 16 | −20,0 |
| caesar | 14 | −14,7 |
| ledakan | 17 | −15,6 |
| jerman | 17 | −14,7 |

Potongan dihitung dengan ambang perubahan gambar 0,25, jadi jumlahnya perkiraan. Rentang kenyaringan 1,8 sampai 2,6 LU. Tidak ada jeda di bawah −35 dB. Hanya video jerman yang menampilkan caption untuk seluruh ucapan.

## Batas pengamatan

Suara diukur tanpa didengarkan, jadi pilihan musik dan efeknya belum dinilai. Klaim sejarah dalam video tidak diperiksa. Tokoh, kostum, dan adegan sumber tidak disalin ke pustaka.
