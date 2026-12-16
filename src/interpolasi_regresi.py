"""Interpolasi dan regresi untuk kurva y = g(Q)."""
import numpy as np
from scipy.interpolate import CubicSpline


def linear(Qn, yn, Q):
    return np.interp(Q, Qn, yn)
    
def lagrange(Qn, yn, Q):
    """Interpolasi Lagrange derajat (n-1) memakai seluruh titik."""
    Qn, yn = np.asarray(Qn, float), np.asarray(yn, float)
    hasil = []
    for q in np.atleast_1d(Q):
        total = 0.0
        for i in range(len(Qn)):
            L = 1.0
            for j in range(len(Qn)):
                if j != i:
                    L *= (q - Qn[j]) / (Qn[i] - Qn[j])
            total += yn[i] * L
        hasil.append(total)
    return np.array(hasil)


def spline_kubik(Qn, yn, Q):
    return CubicSpline(Qn, yn)(Q)


def regresi_pangkat(Qn, yn):
    """Regresi y = a * Q^b lewat regresi linier pada ln y = ln a + b ln Q.
    Mengembalikan (a, b, r2)."""
    x, z = np.log(Qn), np.log(yn)
    n = len(x)
    b = (n * np.sum(x * z) - np.sum(x) * np.sum(z)) / (n * np.sum(x ** 2) - np.sum(x) ** 2)
    ln_a = (np.sum(z) - b * np.sum(x)) / n
    z_hat = ln_a + b * x
    r2 = 1 - np.sum((z - z_hat) ** 2) / np.sum((z - np.mean(z)) ** 2)
    return np.exp(ln_a), b, r2
