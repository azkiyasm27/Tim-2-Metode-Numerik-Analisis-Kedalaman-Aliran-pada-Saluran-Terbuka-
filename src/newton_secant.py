"""Metode Newton Raphson dan secant untuk mencari kedalaman normal y."""
from model import f, df


def newton_raphson(Q, y0=0.5, tol=1e-8, maks_iter=100):
    """Mengembalikan (y, jumlah_iterasi, riwayat_galat_relatif)."""
    y, riwayat = y0, []
    for i in range(1, maks_iter + 1):
        y_baru = y - f(y, Q) / df(y, Q)
        ea = abs((y_baru - y) / y_baru)
        riwayat.append(ea)
        y = y_baru
        if ea < tol:
            return y, i, riwayat
    return y, maks_iter, riwayat


def secant(Q, y0=0.3, y1=0.7, tol=1e-8, maks_iter=100):
    """Mengembalikan (y, jumlah_iterasi, riwayat_galat_relatif)."""
    riwayat = []
    y2 = y1
    for i in range(1, maks_iter + 1):
        f0, f1 = f(y0, Q), f(y1, Q)
        y2 = y1 - f1 * (y1 - y0) / (f1 - f0)
        ea = abs((y2 - y1) / y2)
        riwayat.append(ea)
        y0, y1 = y1, y2
        if ea < tol:
            return y2, i, riwayat
    return y2, maks_iter, riwayat
