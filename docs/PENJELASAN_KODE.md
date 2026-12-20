# Penjelasan Kode Notebook: Asal Usul, Definisi, dan Fungsi

Setiap kode di notebook dijelaskan dengan tiga hal:
- **Asal usul**: dari mana konsep, rumus, atau alat itu berasal.
- **Definisi**: apa itu, dalam bahasa sederhana.
- **Fungsi di notebook**: untuk apa kita memakainya di sini.

Ada dua jenis asal usul. **[Baku]** berarti konsep ilmiah atau alat yang memang dipakai umum. **[Pilihan kelompok]** berarti angka atau desain yang kita tentukan sendiri, sehingga jawabannya "kami memilihnya karena ...", bukan "ini aturan".

> Catatan sumber: nama tokoh dan tahun di bawah adalah fakta sejarah yang umum. Untuk sitasi di modul, rujuklah Blakely (1995) dan Telford dkk. (1990) yang sudah ada di daftar referensi notebook, dan cek ulang halaman yang tepat.

---

## Bagian 1. Persiapan

### `import numpy, pandas, matplotlib, scipy.ndimage.median_filter, os`
- **Asal usul [Baku]:** pustaka (library) Python yang dipakai luas di sains. NumPy untuk hitungan array, pandas untuk tabel, Matplotlib untuk grafik, SciPy untuk fungsi ilmiah tambahan. Semuanya sumber terbuka dan sudah tersedia di Google Colab.
- **Definisi:** kumpulan fungsi siap pakai supaya kita tidak menulis ulang dari nol.
- **Fungsi:** `numpy` menyimpan peta sebagai tabel angka 64 x 64, `pandas` membuat tabel hasil uji dan menyimpan CSV, `matplotlib` menggambar, `median_filter` dipakai untuk QC, `os` membuat folder.

### `SEED = 62219`, `rng = np.random.default_rng(SEED)`
- **Asal usul:** komputer tidak benar-benar acak. Ia memakai rumus pembangkit angka acak semu yang hasilnya ditentukan oleh angka awal (seed). `default_rng` adalah pembangkit acak modern bawaan NumPy. **[Baku]** untuk mekanismenya; **[Pilihan kelompok]** untuk angka 62219 (kita memakai kode mata kuliah).
- **Definisi:** seed adalah "kunci" yang membuat urutan angka acak bisa diulang persis.
- **Fungsi:** derau acak pada data selalu sama di komputer siapa pun, sehingga angka di notebook, modul, dan video selalu cocok.

### `DX = 100.0`, `ORDE_UJI`, `TINGGI_UJI`
- **Asal usul [Pilihan kelompok]:** jarak grid 100 m, orde 0 sampai 6, dan tinggi 100 sampai 2000 m ditentukan agar rentang ujinya cukup lebar (ada yang terlalu kecil, pas, dan terlalu besar).
- **Definisi:** pengaturan percobaan yang bisa diubah di satu tempat.
- **Fungsi:** menentukan jarak antar titik data dan daftar parameter yang akan diuji di Bagian 5.

### `os.makedirs(...)`, `plt.rcParams.update(...)`
- **Asal usul [Baku]:** perintah standar Python dan Matplotlib.
- **Definisi:** membuat folder `data`, `figures`, `output`, dan mengatur ukuran serta kerapatan gambar.
- **Fungsi:** menyiapkan tempat menyimpan hasil, dan membuat gambar seragam.

---

## Bagian 2. Data sintetis

### `G = 6.674e-11`
- **Asal usul [Baku]:** konstanta gravitasi dari hukum gravitasi Newton (Newton, 1687). Nilainya pertama kali diukur di laboratorium oleh Cavendish (1798). Nilai 6,674 x 10⁻¹¹ m³ kg⁻¹ s⁻² adalah nilai terukur modern.
- **Definisi:** angka yang menyatakan seberapa kuat dua massa saling tarik.
- **Fungsi:** dipakai untuk menghitung tarikan gravitasi benda bawah tanah.

### `efek_bola(x, y, x0, y0, kedalaman, radius, kontras_densitas)`
- **Asal usul [Baku]:** hukum gravitasi Newton. Newton menunjukkan bahwa bola homogen menarik benda di luarnya seolah-olah seluruh massanya terkumpul di pusat bola (teorema kulit bola). Rumus gravitasi vertikal di atas bola ada di buku teks geofisika, misalnya Telford dkk. (1990).
- **Definisi:** menghitung seberapa besar tarikan gravitasi vertikal (dalam mGal) di permukaan akibat satu bola bawah tanah. Massa bola = 4/3 x π x radius³ x kontras densitas. Faktor `1e5` mengubah m/s² menjadi mGal (1 mGal = 0,00001 m/s²).
- **Fungsi:** membuat "gundukan kecil" (residual) pada data buatan.

### `BOLA = [(...), (...), (...)]`
- **Asal usul [Pilihan kelompok]:** tiga bola dengan kedalaman 400-500 m, radius 300-400 m, kontras densitas +700, -500, +600 kg/m³. Nilainya kita tentukan agar anomalinya jelas terlihat dan ada yang positif dan negatif.
- **Definisi:** daftar posisi, kedalaman, ukuran, dan kontras densitas tiap benda.
- **Fungsi:** menjadi "kunci jawaban" untuk residual.

### `regional_sebenarnya(x, y)`
- **Asal usul [Pilihan kelompok]:** regional kita buat dari permukaan polinomial orde 2 ditambah satu gundukan Gauss yang lebar dan lemah. Fungsi Gauss mengikuti kurva lonceng (Gauss).
- **Definisi:** bentuk "bukit besar yang landai". Koordinat diubah ke skala sekitar -1 sampai 1 (`xn`, `yn`) supaya angkanya mudah diatur.
- **Fungsi:** membuat regional buatan. Bagian Gauss sengaja ditambahkan agar regional tidak persis polinomial, supaya ujinya lebih jujur (tetapi polinomial tetap diuntungkan, seperti dicatat di keterbatasan).

### `residual_sebenarnya(x, y)`
- **Asal usul:** gabungan dari `efek_bola`. Prinsip superposisi dalam gravitasi: efek beberapa benda dijumlahkan **[Baku]**.
- **Definisi:** jumlah efek ketiga bola.
- **Fungsi:** residual yang benar. Dipakai nanti untuk menghitung galat.

### `g = np.arange(0, 6301, DX)`, `X, Y = np.meshgrid(g, g)`
- **Asal usul [Baku]:** operasi standar NumPy.
- **Definisi:** `arange` membuat daftar posisi 0, 100, ..., 6300 m (64 titik). `meshgrid` mengubahnya menjadi dua tabel 64 x 64 yang berisi koordinat x dan y setiap titik.
- **Fungsi:** membentuk grid daerah survei 6,4 km x 6,4 km.

### `regional_benar`, `residual_benar`, `Z_bagus = regional_benar + residual_benar + rng.normal(0, 0.05, X.shape)`
- **Asal usul:** data gravitasi adalah jumlah regional, residual, dan derau **[Baku]**. Derau berdistribusi normal (Gauss), simpangan baku 0,05 mGal, meniru ketidakpastian alat ukur **[Pilihan kelompok]**.
- **Definisi:** `Z_bagus` adalah "hasil pengukuran ideal".
- **Fungsi:** data utama yang akan kita olah. `regional_benar` dan `residual_benar` disimpan sebagai kunci jawaban.

---

## Bagian 3. QC (pemeriksaan kualitas data)

### `Z_mentah[10, 20] = np.nan`, `Z_mentah[30, 40] += 8.0`
- **Asal usul [Pilihan kelompok]:** dua cacat sengaja disisipkan (satu nilai hilang, satu lonjakan +8 mGal) untuk mendemonstrasikan QC. `np.nan` adalah nilai khusus "bukan angka" untuk data hilang.
- **Definisi:** data mentah yang berisi cacat.
- **Fungsi:** bahan latihan QC.

### Mengisi nilai hilang: `np.isnan`, `np.nanmean`, `zip(*np.where(...))`
- **Asal usul:** mengisi data hilang dengan rata-rata tetangga adalah teknik interpolasi sederhana **[Baku]**.
- **Definisi:** `np.isnan` menandai titik hilang, `np.where` mencari posisinya, `np.nanmean` merata-ratakan tetangga yang ada (mengabaikan yang hilang), dan `zip(*...)` hanya mengubah daftar posisi menjadi pasangan (baris, kolom).
- **Fungsi:** mengisi nilai hilang agar peta tidak berlubang.

### `median_filter`, `nilai_tengah`, `selisih`, `lonjakan`
- **Asal usul:** median adalah nilai tengah dari sekumpulan angka. Menggunakan median untuk membersihkan data dikenal dalam analisis data eksplorasi (John Tukey, 1970-an), dan gagasan membandingkan titik dengan median tetangganya mirip filter Hampel dalam statistik robust **[Baku]**. Ambang **2 mGal** adalah **[Pilihan kelompok]**: selisih wajar data ini paling besar 0,55 mGal, sedangkan lonjakannya ≈ 7,9 mGal.
- **Definisi:** `median_filter(Z, size=3)` mengganti tiap titik dengan nilai tengah kotak 3 x 3 di sekitarnya (9 titik). `selisih` adalah jarak titik dari nilai tengah itu. `lonjakan` bernilai benar bila selisih > 2 mGal.
- **Fungsi:** menemukan titik yang jauh melenceng dari tetangganya, lalu menggantinya (`Z[lonjakan] = nilai_tengah[lonjakan]`). Median dipakai (bukan rata-rata) karena tidak ikut terseret oleh satu angka yang salah.

### `galat = np.sqrt(np.mean((Z - (regional_benar + residual_benar))**2))`
- **Asal usul [Baku]:** akar rata-rata kuadrat selisih (RMSE), ukuran galat yang umum.
- **Definisi:** rata-rata seberapa jauh data kita dari data ideal tanpa derau.
- **Fungsi:** bukti QC berhasil. Hasil 0,050 mGal sama dengan besar derau, jadi kerusakannya sudah terperbaiki.

### `plt.pcolormesh(...)`, `plt.savefig(...)`
- **Asal usul [Baku]:** fungsi Matplotlib.
- **Definisi:** `pcolormesh` menggambar peta berwarna dari tabel angka, `savefig` menyimpan gambar ke berkas.
- **Fungsi:** menghasilkan gambar 01 (data mentah dan data setelah QC).

### `simpan(nama, **kolom)`
- **Asal usul [Pilihan kelompok]:** fungsi pembantu kecil agar tidak menulis tiga kali kode yang hampir sama.
- **Definisi:** meratakan tabel 64 x 64 menjadi daftar (x, y, nilai) lalu menyimpannya sebagai CSV.
- **Fungsi:** menyimpan `grid_mentah.csv`, `grid_bersih.csv`, dan `kunci_jawaban.csv`.

---

## Bagian 4. Fungsi pengolahan

### `poly_regional(X, Y, Z, orde)`
- **Asal usul:** metode kuadrat terkecil diperkenalkan oleh Legendre (1805) dan Gauss (1809). Memakai permukaan polinomial sebagai regional dikenal sebagai analisis permukaan tren (*trend surface*) dan sudah lama dipakai di geofisika dan geologi. Sumber dan tahun pastinya sebaiknya dicek di Telford dkk. (1990) atau Blakely (1995) sebelum dikutip **[Baku]**.
- **Definisi:** mencari permukaan melengkung `R(x,y)` = jumlah suku `a_ij x^i y^j` (i + j ≤ orde) yang membuat jumlah kuadrat selisih ke data sekecil mungkin. Orde 0 = bidang datar, orde 1 = bidang miring, orde 2 = mangkuk atau pelana, dst.
- **Fungsi:** menghasilkan regional versi polinomial. Residual = data dikurangi hasil ini.
- **Bagian dalam:**
  - `xn`, `yn`: koordinat diskalakan ke -1 sampai 1 agar hitungan stabil (angka pangkat besar tidak membuat galat pembulatan).
  - `suku`: daftar suku 1, x, y, x², xy, y², dst.
  - `A = np.column_stack(...)`: tabel yang tiap kolomnya adalah satu suku (disebut matriks desain).
  - `np.linalg.lstsq`: fungsi NumPy yang menyelesaikan kuadrat terkecil untuk mencari koefisien terbaik.

### `buang_kemiringan(Z)` (langkah 1 upward continuation)
- **Asal usul:** transformasi Fourier menganggap data berulang tanpa putus. Bila ada kemiringan, tepi kiri dan kanan tidak sambung, sehingga muncul efek tepi. Membuang tren sebelum FFT (*detrending*) adalah praktik umum **[Baku]**.
- **Definisi:** mencari bidang miring (polinomial orde 1) dari data lalu mengurangkannya.
- **Fungsi:** mengembalikan `kemiringan` dan `Zd` (data tanpa kemiringan). Tanpa langkah ini galat residual naik dari 0,357 menjadi sekitar 1,10 mGal (h = 600 m).
- **Bagian dalam:** `kol`, `bar` adalah nomor kolom dan baris sebagai koordinat; fungsi `poly_regional` dipakai ulang dengan orde 1.

### `tambah_bingkai(Zd, pad)` (langkah 2)
- **Asal usul:** *padding* dengan pantulan cermin (*reflect*) adalah cara umum meredam efek tepi pada FFT dan pengolahan citra **[Baku]**. Tebal bingkai default setengah grid (32 sel) adalah **[Pilihan kelompok]**.
- **Definisi:** menambah pinggiran di sekeliling data yang isinya pantulan data itu sendiri.
- **Fungsi:** membuat tepi data tersambung mulus saat dihitung. Galat regional turun dari 0,471 ke 0,355 mGal.

### `redam_detail(Zp, dx, h)` (langkah 3)
- **Asal usul:** medan gravitasi di atas sumber memenuhi persamaan Laplace (Laplace, akhir abad ke-18). Dari situ diturunkan bahwa mengangkat medan setinggi *h* berarti mengalikan spektrum Fourier dengan `exp(-h·k)`. Teori transformasi Fourier berasal dari Fourier (1822), dan algoritma cepatnya (FFT) dari Cooley dan Tukey (1965). Rumus ini ada di Blakely (1995) **[Baku]**.
- **Definisi:** memecah data menjadi gelombang lebar dan halus, mengalikan tiap gelombang dengan faktor antara 0 dan 1, lalu menggabungkannya lagi. Gelombang halus mendapat faktor mendekati 0, gelombang lebar mendekati 1.
- **Fungsi:** menghasilkan data "yang dipotret dari ketinggian *h*", yaitu cikal bakal regional.
- **Bagian dalam:**
  - `np.fft.fftfreq`: daftar frekuensi tiap komponen gelombang (siklus per meter).
  - `k = 2π·√(fx²+fy²)`: bilangan gelombang. `k` besar = gelombang halus, `k` kecil = gelombang lebar.
  - `faktor = np.exp(-h*k)`: "tombol equalizer". Makin besar `h`, makin kuat gelombang halus diredam.
  - `np.fft.fft2` memecah menjadi gelombang, `np.fft.ifft2` menggabungkannya kembali, `np.real` membuang sisa bilangan kompleks yang hanya galat pembulatan.

### `rakit_kembali(Zu, kemiringan, pad)` (langkah 4)
- **Asal usul [Pilihan kelompok]:** kebalikan dari langkah 1 dan 2, ditulis sebagai fungsi tersendiri agar jelas.
- **Definisi:** memotong bingkai dan menambahkan kembali kemiringan.
- **Fungsi:** mengembalikan data ke ukuran asli. Hasilnya adalah regional versi upward continuation.

### `upward_continue(Z, dx, h, pad=None)`
- **Asal usul:** gabungan empat langkah di atas. Upward continuation adalah teknik baku untuk memisahkan anomali dangkal dari dalam **[Baku]**.
- **Definisi:** fungsi utama yang memanggil keempat langkah berurutan.
- **Fungsi:** mengangkat data setinggi `h` meter dan mengembalikannya sebagai regional.

### `rmse(a, b)`
- **Asal usul [Baku]:** *root mean square error*, dipakai luas untuk mengukur kedekatan hasil dengan nilai benar.
- **Definisi:** akar dari rata-rata kuadrat selisih. Makin kecil makin baik.
- **Fungsi:** satu-satunya ukuran penilaian di Bagian 5 dan 6.

### Uji cepat (`assert np.allclose(...)`)
- **Asal usul [Baku]:** *unit test*, praktik rekayasa perangkat lunak untuk memeriksa fungsi dengan kasus yang jawabannya sudah pasti.
- **Definisi:** `assert` menghentikan program bila kondisinya salah. `np.allclose` memeriksa dua tabel sama dalam toleransi kecil.
- **Fungsi:** bukti bahwa data datar tidak berubah oleh upward continuation, dan bidang miring dikenali tepat oleh orde 1. Uji lengkap ada di `tests/`.

### Demo 4.3 (`h_demo`, `imshow`, kurva peredam)
- **Asal usul [Pilihan kelompok]:** dibuat untuk keperluan penjelasan.
- **Definisi:** menjalankan keempat langkah satu per satu dan menggambar hasilnya. Kurva `exp(-h·2π/λ)` memakai `λ` (lebar gelombang), karena `k = 2π/λ`.
- **Fungsi:** menunjukkan secara visual apa yang terjadi di setiap langkah. `np.allclose(hasil, upward_continue(...))` membuktikan keempat langkah sama dengan fungsi utamanya.

---

## Bagian 5. Uji parameter

### Loop `for orde in ORDE_UJI` dan `for h in TINGGI_UJI`
- **Asal usul [Baku]:** menguji beberapa nilai parameter dan membandingkan galatnya disebut uji sensitivitas parameter.
- **Definisi:** mengulang pengolahan untuk setiap orde atau tinggi, lalu mencatat RMSE residual.
- **Fungsi:** mencari pengaturan terbaik. Hasil dikumpulkan di `tabel_poli` dan `tabel_uc` (tabel pandas) dan disimpan ke CSV.

### Konsep *underfit* dan *overfit*
- **Asal usul [Baku]:** istilah dari statistik dan pembelajaran mesin.
- **Definisi:** *underfit* berarti model terlalu kaku sehingga tidak menangkap pola besar (orde 0-1). *Overfit* berarti model terlalu lentur sehingga ikut menangkap hal yang bukan bagiannya (orde ≥ 3 memakan anomali residual).
- **Fungsi:** menjelaskan mengapa kurva RMSE terhadap orde dan terhadap `h` berbentuk huruf U.

### Uji padding (`for pad in [0, 16, 32]`)
- **Asal usul [Pilihan kelompok]:** percobaan untuk membuktikan bahwa bingkai cermin memang membantu.
- **Definisi:** membandingkan galat regional dengan bingkai 0, 16, dan 32 sel pada h = 500 m.
- **Fungsi:** bukti kuantitatif (0,471 → 0,359 → 0,355 mGal).

---

## Bagian 6. Parameter terbaik, peta, dan profil

### `idxmin`, `orde_terbaik`, `tinggi_terbaik`
- **Asal usul:** memilih parameter dengan galat terkecil **[Baku]**, hanya mungkin karena ada kunci jawaban **[batasan data sintetis]**.
- **Definisi:** `idxmin` mencari baris tabel dengan RMSE paling kecil.
- **Fungsi:** menentukan orde 2 dan h = 600 m.

### `reg_poli`, `res_poli`, `reg_uc`, `res_uc`
- **Asal usul:** definisi dasar pemisahan, **residual = observasi - regional** **[Baku]**.
- **Definisi:** regional dan residual dari kedua metode dengan parameter terbaik.
- **Fungsi:** bahan peta dan profil.

### `panel`, `batas`, `fig, ax = plt.subplots(2, 3, ...)`
- **Asal usul [Pilihan kelompok]:** rentang warna residual dibuat sama (`batas`) agar peta bisa dibandingkan adil.
- **Definisi:** `panel` adalah daftar judul, data, dan palet warna. Loop menggambar enam peta dalam satu gambar.
- **Fungsi:** menghasilkan gambar 03 (peta regional dan residual).

### Profil (`j = np.argmin(np.abs(g - 2400))`)
- **Asal usul [Pilihan kelompok]:** garis y = 2400 m dipilih karena melewati anomali utama.
- **Definisi:** `argmin` mencari nomor baris grid yang paling dekat dengan y = 2400 m. `Z[j]` mengambil satu baris sebagai profil.
- **Fungsi:** menghasilkan gambar 04 (membandingkan regional dan residual sepanjang satu garis).

### `ringkas` (tabel ringkasan) dan `to_csv`
- **Asal usul [Pilihan kelompok]:** merangkum RMSE dan puncak residual kedua metode.
- **Definisi:** tabel pandas berisi RMSE, puncak positif, dan puncak negatif (termasuk nilai sebenarnya).
- **Fungsi:** bahan angka untuk interpretasi di Bagian 7, dan `hasil_regional_residual.csv` menyimpan seluruh hasil.