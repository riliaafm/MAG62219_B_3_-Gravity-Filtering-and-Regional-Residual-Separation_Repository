# MAG62219_B_3_-Gravity-Filtering-and-Regional-Residual-Separation_Repository
Project Base - GravMag Digital Lab - Faculty of Science, Technology, and Mathematics
# Tutorial GravMag: Gravity Filtering dan Regional-Residual Separation

MAG62219 Metode Gravitasi dan Magnetik | Kelas: `Metode Gravitasi dan Magnetik B` | Kelompok: `3`

## Isi repository
| Berkas / folder | Keterangan |
|---|---|
| `MAG62219_KELAS_KELOMPOK_RegionalResidual_Notebook.ipynb` | Notebook utama (1 persiapan, 2 data, 3 QC, 4 fungsi (4.1 polinomial, 4.2 upward continuation empat langkah, 4.3 gambar langkah demi langkah), 5 uji parameter, 6 hasil, 7 interpretasi, 8 keterbatasan, 9 masalah umum, 10 ringkasan satu menit, 11 cakupan) |
| `data/` | `grid_mentah.csv` (sengaja berisi 1 NaN dan 1 lonjakan), `grid_bersih.csv`, `kunci_jawaban.csv` (regional dan residual sebenarnya), `METADATA.md` |
| `output/` | `uji_orde_polinomial.csv`, `uji_tinggi_upward_continuation.csv`, `hasil_regional_residual.csv` |
| `figures/` | 01 data dan QC, 02 uji parameter, 03 peta regional-residual, 04 profil, 05 langkah demi langkah upward continuation |
| `gravfilter.py`, `tests/` | Fungsi pengolahan (salinan dari Bagian 4 notebook) yang bisa diimpor ulang + uji unit (`python tests/test_gravfilter.py`) |
| `docs/` | `HANDOFF.md` (serah terima), `LAPORAN_QC.md`, `PENJELASAN_KODE.md` (asal usul, definisi, dan fungsi tiap kode di notebook) |
| `docs/video/` | Panduan rekam di Google Colab dan naskah video per peran: Data & QC Lead, Coding / Processing Lead, Testing & Parameter Lead |
| `modul/` | Modul PDF 8-15 halaman (diisi kelompok) |
| `logbook/` | Template logbook dan entri awal Data & QC / Coding |
| Tautan video YouTube | `<tempel tautan Public/Unlisted di sini>` |

## Cara menjalankan ulang
1. Python 3.10+ lalu `pip install -r requirements.txt`
2. `jupyter notebook`, buka notebook, pilih **Kernel > Restart & Run All**
3. Seed tetap (`SEED = 62219`), sehingga angka pada tabel dan gambar identik di semua komputer. Folder `data/`, `output/`, dan `figures/` dibuat ulang otomatis.
4. Uji unit: `python tests/test_gravfilter.py` (dari folder utama).
5. Untuk data lapangan: siapkan data berbentuk **grid persegi dengan jarak sama** (anomali dalam mGal, koordinat dalam m), ganti sel pembuatan data di Bagian 2 dan sel QC di Bagian 3, lalu isi `data/METADATA.md`. Kunci jawaban tidak tersedia pada data lapangan sehingga RMSE tidak bisa dihitung; gunakan peta, profil, dan geologi untuk memilih parameter (lihat Bagian 5 dan 8 notebook).

## Pembagian peran dan alur kerja
| Minggu | Aktivitas | Pelaksana utama | Hasil |
|---|---|---|---|
| 1 | Rapat awal, pembagian peran, bagi topik literatur | Ketua, Literature lead | Jadwal, daftar referensi |
| 1 | Menetapkan format data, satuan, koordinat, metadata | **Data & QC Lead** | Skema data, `METADATA.md` |
| 1-2 | QC data (nilai hilang, lonjakan), validasi | **Data & QC Lead** | `grid_bersih.csv`, laporan QC |
| 2 | Fungsi polinomial dan UC (empat langkah) + uji unit | **Coding Lead** | Bagian 4 notebook (4.1-4.3), gambar 05, `gravfilter.py` |
| 2-3 | Menjalankan uji orde dan tinggi, membandingkan hasil | Testing lead, dibantu Coding Lead | Tabel dan grafik uji |
| 3 | Peta, profil, interpretasi, keterbatasan | Interpretation lead | Gambar 03-04, Bagian 7-8 |
| 3-4 | Modul PDF, storyboard dan rekaman video | Module & video lead | Modul, video YouTube |
| 4 | Cek kelengkapan, README, akses dosen, penamaan berkas | QA & repository lead | Repository final |

**Checklist Data & QC Lead:** grid persegi dan reguler, satuan (mGal), sistem koordinat, nilai hilang, lonjakan, rentang nilai wajar, galat data setelah QC, metadata dan lisensi data, bukti perbaikan data tercatat.
**Checklist Coding Lead:** fungsi dengan penjelasan singkat, uji unit, seed tetap, tidak ada path absolut, `requirements.txt`, notebook jalan dari **Restart & Run All**, sumber dan lisensi library/kode pihak lain tercantum.

## Penamaan berkas (ketentuan tugas)
`MAG62219_Kelas_Kelompok_Topik_JenisLuaran`, misalnya `MAG62219_A_K3_RegionalResidual_Notebook.ipynb`. Ubah `KELAS` dan `KELOMPOK` pada nama notebook ini.

## Video (7-12 menit, YouTube Public/Unlisted)
- [ ] Menyebut mata kuliah, kelas, kelompok, topik, nama anggota yang berkontribusi
- [ ] Menampilkan input data, QC, tahapan pengolahan (layar notebook, bukan hanya slide)
- [ ] Menampilkan parameter yang diuji, hasil, interpretasi, keterbatasan
- [ ] Audio jelas, tampilan terbaca, tautan dapat dibuka tanpa permintaan akses (bukan Private)
- [ ] Tautan dicantumkan di README dan dokumen pengumpulan

## Tautan video
https://youtu.be/1TjJ3FVWMu0
