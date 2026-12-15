"""Metode bisection (bagi dua) untuk mencari kedalaman normal y."""
from model import f

def bisection(Q, a=1e-6, b=10.0, tol=1e-8, maks_iter=200):
    """Mengembalikan (y, jumlah_iterasi, riwayat_galat_relatif)."""
    fa, fb = f(a, Q), f(b, Q)
    if fa * fb > 0:
        raise ValueError("Akar tidak terkurung di [a, b]")
    riwayat, y_lama = [], a
    c = a
    for i in range(1, maks_iter + 1):
        c = 0.5 * (a + b)
        fc = f(c, Q)
        ea = abs((c - y_lama) / c)
        riwayat.append(ea)
        if fc == 0 or ea < tol:
            return c, i, riwayat
        if fa * fc < 0:
            b, fb = c, fc
        else:
            a, fa = c, fc
        y_lama = c
    return c, maks_iter, riwayat
