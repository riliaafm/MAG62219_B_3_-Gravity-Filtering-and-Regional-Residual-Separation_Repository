"""Jalankan: python tests/test_gravfilter.py  (dari folder utama paket)"""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
import numpy as np
from gravfilter import (poly_regional, upward_continue, rmse, buang_kemiringan, tambah_bingkai,
                        redam_detail, rakit_kembali)


def test_constant_unchanged():
    assert np.allclose(upward_continue(np.ones((32, 32)), 100.0, 500), 1.0)


def test_plane_recovered_order1():
    xx, yy = np.meshgrid(np.arange(32.), np.arange(32.)); pl = 2 + 3*xx - yy
    assert np.allclose(poly_regional(xx, yy, pl, 1), pl)


def test_quadratic_recovered_order2():
    xx, yy = np.meshgrid(np.arange(32.), np.arange(32.)); q = 1 + xx*0.1 + 0.01*xx*yy - 0.02*yy**2
    assert np.allclose(poly_regional(xx, yy, q, 2), q, atol=1e-8)


def test_upward_continuation_smooths():
    z = np.random.default_rng(0).normal(size=(64, 64))
    assert upward_continue(z, 100.0, 500).std() < z.std()


def test_output_shape_with_and_without_padding():
    z = np.random.default_rng(1).normal(size=(40, 40))
    assert upward_continue(z, 100.0, 300).shape == z.shape
    assert upward_continue(z, 100.0, 300, pad=0).shape == z.shape


def test_step1_plane_removed_completely():
    xx, yy = np.meshgrid(np.arange(32.), np.arange(32.)); pl = 5 + 2*xx - 3*yy
    kemiringan, sisa = buang_kemiringan(pl)
    assert np.allclose(sisa, 0, atol=1e-8) and np.allclose(kemiringan, pl)


def test_step2_frame_size():
    z = np.zeros((20, 20))
    assert tambah_bingkai(z, 5).shape == (30, 30) and tambah_bingkai(z, 0).shape == (20, 20)


def test_step3_no_height_changes_nothing():
    z = np.random.default_rng(2).normal(size=(32, 32))
    assert np.allclose(redam_detail(z, 100.0, 0.0), z)


def test_step4_undoes_steps_1_and_2():
    z = np.random.default_rng(3).normal(size=(24, 24)) + np.arange(24)[None, :]
    kemiringan, zd = buang_kemiringan(z)
    assert np.allclose(rakit_kembali(tambah_bingkai(zd, 12), kemiringan, 12), z)


def test_four_steps_equal_upward_continue():
    z = np.random.default_rng(4).normal(size=(32, 32))
    kemiringan, zd = buang_kemiringan(z)
    hasil = rakit_kembali(redam_detail(tambah_bingkai(zd, 16), 100.0, 400), kemiringan, 16)
    assert np.allclose(hasil, upward_continue(z, 100.0, 400, pad=16))


def test_rmse():
    a = np.array([1.0, 2.0, 3.0])
    assert rmse(a, a) == 0.0 and np.isclose(rmse(a, a + 2), 2.0)


if __name__ == "__main__":
    for n, f in list(globals().items()):
        if n.startswith("test_"): f(); print("OK", n)
