<div align="center">

# 🌍 Tutorial GravMag
### Gravity Filtering & Regional-Residual Separation

**Project Base · GravMag Digital Lab**
*Faculty of Science, Technology, and Mathematics*

![Mata Kuliah](https://img.shields.io/badge/MAG62219-Gravitasi_%26_Magnetik-1f6feb?style=for-the-badge)
![Kelas](https://img.shields.io/badge/Kelas-B-2da44e?style=for-the-badge)
![Kelompok](https://img.shields.io/badge/Kelompok-3-d29922?style=for-the-badge)

![Python](https://img.shields.io/badge/Python-3.10+-3776AB?logo=python&logoColor=white)
![Jupyter](https://img.shields.io/badge/Jupyter-Notebook-F37626?logo=jupyter&logoColor=white)
![Seed](https://img.shields.io/badge/SEED-62219-8957e5)
![Reproducible](https://img.shields.io/badge/Hasil-Reproducible-2da44e)
[![YouTube](https://img.shields.io/badge/Video-YouTube-FF0000?logo=youtube&logoColor=white)](https://youtu.be/1TjJ3FVWMu0?si=JBAH_ktrXIOjv88p)

[🎬 Tonton Video](https://youtu.be/1TjJ3FVWMu0?si=JBAH_ktrXIOjv88p) ·
[🧑‍🎓 Anggota](#-anggota-kelompok-3) ·
[🚀 Cara Menjalankan](#-cara-menjalankan-ulang) ·
[📁 Isi Repository](#-isi-repository) ·
[👥 Pembagian Peran](#-pembagian-peran-dan-alur-kerja)

</div>

---

> [!IMPORTANT]
> **Repository ini adalah luaran resmi Kelompok 3** untuk mata kuliah **MAG62219 Metode Gravitasi dan Magnetik** (Kelas B).
> Seluruh angka, tabel, dan gambar dapat direproduksi karena memakai seed tetap `SEED = 62219`.

## 🧑‍🎓 Anggota Kelompok 3

> [!NOTE]
> **MAG62219 Metode Gravitasi dan Magnetik** · Kelas **B** · Kelompok **3**

| No | 🧑‍🎓 Nama | 🪪 NIM |
|:---:|:---|:---:|
| 1 | Nurafiyah Syafa | `245090700111002` |
| 2 | Irga Putri Luciea Ramadhani | `245090700111013` |
| 3 | Amalya Ryka Febriana | `245090700111023` |
| 4 | Yufreza Ikhtiarif Sidik | `245090701111004` |
| 5 | Leynera Pramadita Ramadhani | `245090701111011` |
| 6 | Muhammad Alrizal Revaldi | `245090701111019` |
| 7 | Faiz Abrar | `245090707111014` |
| 8 | Q-ka Efrilia Mitfattul Jannah | `245090707111025` |

---

## 📌 Gambaran Singkat

Project ini membahas pemisahan anomali **regional** dan **residual** pada data gravitasi, melalui:

- 🧹 **QC data**: penanganan nilai hilang (NaN) dan lonjakan pada grid mentah
- 📐 **Polinomial**: uji orde polinomial untuk anomali regional
- ⬆️ **Upward Continuation (UC)**: uji tinggi kelanjutan ke atas
- 🗺️ **Interpretasi**: peta, profil, dan keterbatasan metode

### 🔄 Alur Pengolahan

```mermaid
flowchart LR
    A[📥 grid_mentah.csv] --> B[🧹 QC Data]
    B --> C[✅ grid_bersih.csv]
    C --> D[📐 Uji Orde Polinomial]
    C --> E[⬆️ Uji Tinggi Upward Continuation]
    D --> F[🧮 Regional & Residual]
    E --> F
    F --> G[🗺️ Peta, Profil & Interpretasi]
```

---

## 📁 Isi Repository

| 📂 Folder / File | 📝 Keterangan |
|:---|:---|
| 📓 `notebook` | Notebook utama format `.ipynb` dan file processing Python |
| 🗃️ `data` | `grid_mentah.csv` (sengaja berisi 1 NaN dan 1 lonjakan), `grid_bersih.csv`, `kunci_jawaban.csv` (regional dan residual sebenarnya), `METADATA.md` |
| 📤 `output` | `uji_orde_polinomial.csv`, `uji_tinggi_upward_continuation.csv`, `hasil_regional_residual.csv` |
| 📚 `docs` | `LAPORAN_QC.md`, `PENJELASAN_KODE.md` (asal usul, definisi, dan fungsi tiap kode di notebook) |
| 🖼️ `figures` | Hasil peta dan grafik |
| 📕 `modul` | Modul PDF Makalah Project Base |
| 🔖 `referensi` | Referensi dalam pengerjaan Project Base |

> [!NOTE]
> `grid_mentah.csv` **sengaja** berisi 1 NaN dan 1 lonjakan agar tahap QC dapat didemonstrasikan.

---

## 🎬 Video Penjelasan

[![Video Kelompok 3](https://img.shields.io/badge/▶_Tonton-Video_Kelompok_3-FF0000?style=for-the-badge&logo=youtube&logoColor=white)](https://youtu.be/1TjJ3FVWMu0?si=JBAH_ktrXIOjv88p)

---

## 🚀 Cara Menjalankan Ulang

1. Siapkan **Python 3.10+**, lalu jalankan:
   ```bash
   pip install -r requirements.txt
   ```
2. Buka Jupyter:
   ```bash
   jupyter notebook
   ```
   Buka notebook, lalu pilih **Kernel > Restart & Run All**.
3. Seed tetap (`SEED = 62219`), sehingga angka pada tabel dan gambar **identik di semua komputer**. Folder `data`, `output`, dan `hasil` dibuat ulang otomatis.
4. Uji unit: `test_gravfilter.py` (dari branch notebook).

> [!TIP]
> **Memakai data lapangan?** Siapkan data berbentuk **grid persegi dengan jarak sama** (anomali dalam **mGal**, koordinat dalam **m**), ganti sel pembuatan data di **Bagian 2** dan sel QC di **Bagian 3**, lalu isi `data/METADATA.md`.

---

## 👥 Pembagian Peran dan Alur Kerja

| 📅 Minggu | ⚙️ Aktivitas | 🧑‍💻 Pelaksana Utama | 📦 Hasil |
|:---:|:---|:---|:---|
| 1 | Rapat awal, pembagian peran, bagi topik literatur | Ketua, Literature lead | Jadwal, daftar referensi |
| 1 | Menetapkan format data, satuan, koordinat, metadata | **Data & QC Lead** | Skema data, `METADATA.md` |
| 1-2 | QC data (nilai hilang, lonjakan), validasi | **Data & QC Lead** | `grid_bersih.csv`, laporan QC |
| 2 | Fungsi polinomial dan UC (empat langkah) + uji unit | **Coding Lead** | Bagian 4 notebook (4.1-4.3), gambar 05, `gravfilter.py` |
| 2-3 | Menjalankan uji orde dan tinggi, membandingkan hasil | Testing lead, dibantu Coding Lead | Tabel dan grafik uji |
| 3 | Peta, profil, interpretasi, keterbatasan | Interpretation lead | Gambar 03-04, Bagian 7-8 |
| 3-4 | Modul PDF, storyboard dan rekaman video | Module & video lead | Modul, video YouTube |
| 4 | Cek kelengkapan, README, akses dosen, penamaan berkas | QA & repository lead | Repository final |

---

## 🏷️ Penamaan Berkas

> [!WARNING]
> Ikuti ketentuan tugas untuk penamaan berkas:
> `MAG62219_Kelas_Kelompok_Topik_JenisLuaran`

Contoh:

```text
MAG62219_B_K3_RegionalResidual_Notebook.ipynb
```

Ubah `KELAS` dan `KELOMPOK` pada nama notebook ini.

---

## ✅ Checklist Video (7-12 menit, YouTube Public/Unlisted)

- [ ] Menyebut mata kuliah, kelas, kelompok, topik, nama anggota yang berkontribusi
- [ ] Menampilkan input data, QC, tahapan pengolahan (layar notebook, bukan hanya slide)
- [ ] Menampilkan parameter yang diuji, hasil, interpretasi
- [ ] Audio jelas, tampilan terbaca, tautan dapat dibuka tanpa permintaan akses (bukan Private)
- [ ] Tautan dicantumkan di README dan dokumen pengumpulan

---

<div align="center">

**MAG62219 · Metode Gravitasi dan Magnetik · Kelas B · Kelompok 3**
*GravMag Digital Lab, Faculty of Science, Technology, and Mathematics*

</div>
