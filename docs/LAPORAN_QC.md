# Laporan QC Data (Data & QC Lead)

**Dataset:** anomali Bouguer sintetis, seed 62219 | **Berkas:** `data/grid_mentah.csv` -> `data/grid_bersih.csv`

## 1. Kamus data
| Kolom | Tipe | Satuan | Keterangan |
|---|---|---|---|
| `x_m`, `y_m` | desimal | m | Koordinat Kartesian lokal (grid persegi, jarak 100 m) |
| `abl_mgal` | desimal | mGal | Anomali Bouguer lengkap |

Grid: 64 x 64 titik (4.096 titik). `kunci_jawaban.csv` (regional dan residual sebenarnya) hanya untuk validasi data sintetis; **tidak ada pada data lapangan**. Rincian ada di `data/METADATA.md`.

## 2. Hasil pemeriksaan
| Pemeriksaan | Hasil | Tindakan |
|---|---|---|
| Ukuran dan bentuk grid | 64 x 64, jarak seragam 100 m | - |
| Nilai hilang (NaN) | 1 titik (baris 10, kolom 20) | diisi rata-rata tetangga yang ada |
| Lonjakan (selisih terhadap nilai tengah 3x3 > 2 mGal) | 1 titik (baris 30, kolom 40), selisih ≈ 7,9 mGal | diganti nilai tengah tetangganya |
| Selisih terbesar pada titik lain | 0,55 mGal | wajar, tidak ditandai |
| Rentang nilai | -25,34 sampai -6,56 mGal | wajar untuk mGal (tidak ada indikasi satuan salah) |
| Galat data setelah QC terhadap model sebenarnya | 0,050 mGal (derau input 0,05) | diterima |

## 3. Keputusan dan alasan
- Lonjakan dicari dengan membandingkan tiap titik dengan **nilai tengah (median) tetangga**, karena median tidak terpengaruh satu nilai yang salah.
- Ambang **2 mGal** dipilih karena selisih wajar pada data ini paling besar 0,55 mGal, sedangkan lonjakan yang disisipkan ≈ 7,9 mGal. Jaraknya lebar, jadi pemisahannya jelas.
- Cacat pada data mentah **sengaja disisipkan** (1 NaN dan 1 lonjakan) agar tahap QC dapat didemonstrasikan. Setiap perbaikan dicatat di laporan ini, tidak ada koreksi manual diam-diam.

## 4. Catatan untuk data lapangan
- Data harus berbentuk **grid persegi dengan jarak sama**. Data titik acak perlu di-*gridding* (interpolasi) dulu dan galat interpolasinya diperiksa.
- Ambang 2 mGal hanya cocok untuk data ini. Periksa sebaran `selisih` pada data Anda dan sesuaikan ambangnya.
- Periksa satuan (µGal atau m/s² perlu dikonversi ke mGal) dan pastikan izin distribusi data. Bila data tidak boleh dibagikan, sertakan metadata dan petunjuk akses yang sah (ketentuan nomor 10 tugas).
