"""gravfilter.py - fungsi pemisahan regional-residual (MAG62219).

Salinan persis dari fungsi di Bagian 4 notebook, supaya bisa diimpor ulang dan diuji.

Pemakaian:
    from gravfilter import poly_regional, upward_continue, rmse
Grid harus persegi dan reguler (array 2D numpy, jarak antar titik dx dalam meter, nilai dalam mGal).

Upward continuation dibagi menjadi empat langkah kecil:
    1. buang_kemiringan  2. tambah_bingkai  3. redam_detail  4. rakit_kembali
"""
import numpy as np


def poly_regional(X, Y, Z, orde):
    """Regional = permukaan polinomial 2D orde `orde` yang paling pas dengan data (kuadrat terkecil)."""
    xn = 2*(X - X.min())/(X.max() - X.min()) - 1       # skala -1 .. 1
    yn = 2*(Y - Y.min())/(Y.max() - Y.min()) - 1
    suku = [xn**i * yn**j for i in range(orde+1) for j in range(orde+1-i)]   # 1, x, y, x^2, xy, y^2, ...
    A = np.column_stack([s.ravel() for s in suku])
    koef, *_ = np.linalg.lstsq(A, Z.ravel(), rcond=None)
    return (A @ koef).reshape(Z.shape)


# ---------- empat langkah upward continuation ----------
def buang_kemiringan(Z):
    """Langkah 1: cari kemiringan umum (permukaan orde 1) lalu kurangkan dari data."""
    ny, nx = Z.shape
    kol, bar = np.meshgrid(np.arange(nx, dtype=float), np.arange(ny, dtype=float))
    kemiringan = poly_regional(kol, bar, Z, 1)
    return kemiringan, Z - kemiringan


def tambah_bingkai(Zd, pad):
    """Langkah 2: tambah bingkai cermin setebal `pad` sel di sekeliling data."""
    return np.pad(Zd, pad, mode="reflect") if pad > 0 else Zd


def redam_detail(Zp, dx, h):
    """Langkah 3: turunkan gelombang halus, pertahankan gelombang lebar (seperti equalizer)."""
    fx = np.fft.fftfreq(Zp.shape[1], d=dx); fy = np.fft.fftfreq(Zp.shape[0], d=dx)
    FX, FY = np.meshgrid(fx, fy)
    k = 2*np.pi*np.hypot(FX, FY)           # k besar = gelombang halus, k kecil = gelombang lebar
    faktor = np.exp(-h*k)                  # nilai 0..1: gelombang halus -> mendekati 0, gelombang lebar -> mendekati 1
    return np.real(np.fft.ifft2(np.fft.fft2(Zp) * faktor))   # pecah jadi gelombang, kalikan faktor, gabung lagi


def rakit_kembali(Zu, kemiringan, pad):
    """Langkah 4: buang bingkai, lalu pasang kembali kemiringan umum."""
    ny, nx = kemiringan.shape
    if pad > 0:
        Zu = Zu[pad:pad+ny, pad:pad+nx]
    return Zu + kemiringan


def upward_continue(Z, dx, h, pad=None):
    """Regional = data yang "diangkat" setinggi h meter. pad = tebal bingkai cermin (sel); default setengah grid."""
    pad = Z.shape[1]//2 if pad is None else pad
    kemiringan, Zd = buang_kemiringan(Z)        # 1
    Zp = tambah_bingkai(Zd, pad)                # 2
    Zu = redam_detail(Zp, dx, h)                # 3
    return rakit_kembali(Zu, kemiringan, pad)   # 4


def rmse(a, b):
    """Rata-rata galat (akar rata-rata kuadrat selisih). Makin kecil makin baik."""
    return float(np.sqrt(np.mean((a - b)**2)))
