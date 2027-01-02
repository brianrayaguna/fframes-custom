# Pemeriksaan Inverium

Ikuti [pemeriksaan akhir bersama](../../../bersama/produksi.md#pemeriksaan-akhir). Setelah media dimuat, panggil `film.periksa(SEMUA)?` untuk mencari PNG yang hilang dan `adegan.periksa_media(&media)?` untuk mengecek tekstur, berkas label, batas kanvas dan puncak efek. Periksa sendiri semua lapisan buatan episode dan durasi rekaman termasuk ekornya. Gunakan `adegan.batas()` sebagai acuan. Periksa awal, titik perubahan dan akhir setiap gerak, termasuk satu frame di kedua sisi potongan.

| Gejala | Periksa dan perbaiki |
|---|---|
| Jawaban tertebak terlalu cepat | Bekukan frame sebelum kata kunci. Cari bocoran pada label, bayangan, bunyi dan pinggir topeng. Tunda hanya bagian yang menjawab. |
| Gerak terasa acak | Tandai pusat perhatian sebelum dan sesudah. Jika keduanya sama, coba kamera diam. Jika layar meloncat, selaraskan mata, arah atau benda penghubung. |
| Lukisan bergetar | Bandingkan dua pose pada titik yang seharusnya diam. Pertahankan benih, ukuran kanvas, poros dan posisi kertas. |
| Judul sulit dibaca | Tinjau pada lebar 360 piksel. Periksa huruf yang saling menempel, tepi terpotong dan kontras setelah gradasi. Sisakan satu pembacaan utuh tanpa gerak yang bersaing. |
| Mirip gambar komputer yang halus | Cari gradien, bercak awan dan tepi yang sama tajam di semua sisi. Kembalikan ke [tata gambar](gaya.md#kenali-tata-gambarnya). |
| Kain terlihat berlubang atau kaku | Periksa umpan `_id.png`. Naikkan `longgar` bila baju menembus bawahan. Naikkan `lebih` bila lipatan kurang. |
| Tubuh terasa melayang | Periksa arah bayangan, tumpuan kaki, telapak dan sisi depan gagang. Perbesar sendi sampai 200 persen. Cocokkan siluet lintas gaya. |
| Efek langsung terbuka atau warna datar | Periksa penyedia `derau.png`, backend Skia, pusat, radius, ID topeng dan urutan lapisan. |
| Bunyi mendahului aksi atau tertinggal | Periksa laju proyek, frame global, posisi aksen sumber dan awal trek. Dengarkan dengan dan tanpa narasi. |

Tahap `pose` di `gambar.sh` memeriksa sendi setiap pose baru. Perintah di bawah memeriksa ulang seluruh folder. Periksa jumlah sendi terukur. Jaga selisih panjang lengan di bawah 5 persen. Periksa sendi yang tertutup secara terpisah dari sudut lain.

```sh
projects/aset-bersama/.venv/bin/python scripts/aset-bersama/inverium/kuas/periksa_tokoh.py projects/NAMA/gambar/umpan
```

Ukur kepadatan gambar dengan [ukur_gaya.py](../../../../scripts/aset-bersama/inverium/kuas/ukur_gaya.py). Gambar harus sudah diratakan dengan latar.

```sh
projects/aset-bersama/.venv/bin/python scripts/aset-bersama/inverium/kuas/ukur_gaya.py GAMBAR.png FILM.mp4@12.5
```

| Kolom | Gouache acuan | Tinta acuan | Jika meleset |
|---|---|---|---|
| `rata_persen` | 59 sampai 84 | 46 sampai 76 | Nilai rendah berarti gosokan atau butir terlalu luas. |
| `tepi_persen` | 2 sampai 6 | 7 sampai 23 | Nilai tinggi berarti latar terlalu rinci. Pucatkan latar jauh, kurangi jumlah orang atau pola. |

Adegan ramai boleh melewati batas bila pelaku tetap terbaca pada lebar 360 piksel.

Setelah merender satu bab ke `bab.mp4` di folder proyek, jalankan audit dari akar repositori. Ganti `NAMA` dengan nama proyek.

```sh
just audio NAMA inverium
just visual NAMA inverium --video projects/NAMA/bab.mp4
just mandiri NAMA
```

Jika berkas uji ada di lokasi lain, sesuaikan `--video`. Periksa jumlah gambar yang diaudit. Secara baku, pemeriksa sambungan memilih `film/tokoh_*.png` dan tokoh di `gambar/polos/daftar.json`. Jika jumlahnya nol, periksa nama dan lokasi PNG. Periksa judul, pulau dan lapisan terpisah secara visual. Gunakan `--semua-png` untuk meninjau komponen semua PNG di `film/`.

Setelah perakitan, ikuti [pemeriksaan ekspor](../../../bersama/produksi.md#pemeriksaan-akhir) pada MP4 akhir. Periksa frame dan suara di kedua sisi setiap sambungan potongan. Cocokkan durasi, 24 fps, rasio 16:9, setelan ekspor, kenyaringan dan puncak AAC. Jika pemeriksa menandai gambar diam, bedakan jeda baca yang dirancang dari pose yang gagal berganti. Putar SRT bersama ekspor. Catat waktu masalah, tindakan dan hasil uji ulang.

## Bandingkan dua wilayah

Jika fokus masih meragukan, pilih dua kotak sama besar di pratinjau 384 × 216. Isi CSV dengan tajuk `film,detik,fokus,sekitar,x1,y1,x2,y2,w,h`. Kolom `film` adalah nama MP4 tanpa ekstensi. Koordinat adalah sudut kiri atas setiap kotak. Ulangi dengan koordinat sama sesudah revisi bila komposisi tetap.

```sh
projects/aset-bersama/.venv/bin/python scripts/aset-bersama/inverium/kuas/ukur_fokus.py KOTAK.csv FOLDER_VIDEO > HASIL.csv
```

[Ukur fokus](../../../../scripts/aset-bersama/inverium/kuas/ukur_fokus.py) membandingkan median luma, rentang P90 dikurangi P10 dan detail lokal. Jika latar lebih ramai, coba matikan guratan kecil atau lunakkan batas di belakang bukti. Putar lagi dari awal aksi. Pertahankan hasil yang paling terbaca. Skala, siluet, warna dan gerak bisa mengarahkan perhatian meski rentang fokus lebih kecil.
