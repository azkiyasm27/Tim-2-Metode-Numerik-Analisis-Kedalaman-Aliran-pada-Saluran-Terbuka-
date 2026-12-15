"""Validasi: pustaka SciPy dan solusi analitik (penampang segitiga)."""
import numpy as np
from scipy.optimize import brentq, fsolve
import model


def y_brentq(Q):
    return brentq(lambda y: model.debit(y) - Q, 1e-6, 10.0, xtol=1e-12)


def y_fsolve(Q):
    return fsolve(lambda y: model.debit(y[0]) - Q, 1.0, xtol=1e-12)[0]


def y_analitik_segitiga(Q, m=model.M, s=model.S, n=model.N):
    """Penampang segitiga (b=0): Manning dapat dibalik secara eksak.
    A = m y^2, P = 2 y sqrt(1+m^2), Q = (1/n) sqrt(s) A R^(2/3)
    => y = [ Q n / ( sqrt(s) * m * (m / (2 sqrt(1+m^2)))^(2/3) ) ]^(3/8)"""
    k = np.sqrt(s) * m * (m / (2 * np.sqrt(1 + m ** 2))) ** (2.0 / 3.0)
    return (Q * n / k) ** (3.0 / 8.0)


def bisection_segitiga(Q, a=1e-6, b=20.0, tol=1e-10):
    """Bisection pada penampang segitiga, untuk dibandingkan dengan analitik."""
    fa = model.debit(a, b=0.0) - Q
    for _ in range(300):
        c = 0.5 * (a + b)
        fc = model.debit(c, b=0.0) - Q
        if abs(b - a) < tol:
            break
        if fa * fc < 0:
            b = c
        else:
            a, fa = c, fc
    return c


def debit_umum(y, b, m, s, n):
    """Debit Manning untuk penampang trapesium dengan parameter bebas."""
    A = (b + m * y) * y
    P = b + 2 * y * np.sqrt(1 + m ** 2)
    return (1.0 / n) * A * (A / P) ** (2.0 / 3.0) * np.sqrt(s)


def bisection_umum(Q, b, m, s, n, a=1e-6, c_atas=50.0, tol=1e-12):
    """Bisection untuk parameter bebas (dipakai pada kasus referensi eksternal)."""
    fa = debit_umum(a, b, m, s, n) - Q
    hi = c_atas
    for _ in range(300):
        c = 0.5 * (a + hi)
        fc = debit_umum(c, b, m, s, n) - Q
        if abs(hi - a) < tol:
            break
        if fa * fc < 0:
            hi = c
        else:
            a, fa = c, fc
    return c
