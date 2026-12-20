# Metadata Data

| Item | Isi |
|---|---|
| Judul | Anomali Bouguer sintetis untuk pemisahan regional-residual |
| Sumber | Dibangkitkan oleh notebook (Bagian 2), seed = 62219. Bukan data lapangan. |
| Lisensi | Data sintetis, bebas dibagikan |
| Satuan | Anomali: mGal. Koordinat: meter (Kartesian lokal) |
| Grid | 64 x 64 titik (4.096 titik), jarak 100 m, area 0 sampai 6300 m pada x dan y |

## Berkas
Setiap berkas berisi 4.096 baris data ditambah 1 baris judul kolom (4.097 baris pada berkas).

| Berkas | Isi |
|---|---|
| `grid_mentah.csv` | `x_m, y_m, abl_mgal`: data sebelum QC. Sengaja berisi 1 nilai hilang (baris 10, kolom 20; indeks mulai dari 0) dan 1 lonjakan +8 mGal (baris 30, kolom 40; indeks mulai dari 0). |
| `grid_bersih.csv` | `x_m, y_m, abl_mgal`: data setelah QC. Dipakai untuk semua pengolahan. |
| `kunci_jawaban.csv` | `x_m, y_m, regional_mgal, residual_mgal`: regional dan residual sebenarnya. Hanya ada pada data sintetis, **tidak ada pada data lapangan**. |

## Model pembangkit
- Regional: permukaan polinomial orde 2 ditambah satu gundukan Gauss yang lebar (lemah).
- Residual: efek gravitasi tiga bola bawah tanah (kedalaman 400 sampai 500 m, radius 300 sampai 400 m, kontras densitas +700, -500, +600 kg/m3).
- Derau acak: sebaran normal, simpangan baku 0,05 mGal.

Berkas ini dibuat ulang otomatis setiap notebook dijalankan (hasil identik karena seed tetap).
