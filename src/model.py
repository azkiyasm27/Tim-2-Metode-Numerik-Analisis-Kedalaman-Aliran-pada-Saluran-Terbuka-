# Model saluran trapesium dengan persamaan Manning (satuan SI).
import numpy as np

# Parameter saluran (lihat data/parameter.md)
B = 0.88         # lebar dasar (m)
M = 1.0         # talud (H:V)
S = 0.0005      # kemiringan dasar
N = 1.0 / 70.0  # Manning n = 1/k, k = 70 (KP-03)
H = 1.0         # tinggi saluran (m)
G = 9.81        # gravitasi (m/s^2)

KALIBRASI = [0.15, 0.2, 0.3, 0.4, 0.5, 0.6, 0.8, 1.0]
UJI = [0.175, 0.25, 0.35, 0.45, 0.55, 0.7, 0.9]

def luas(y, b=B, m=M):
    return (b + m * y) * y


def keliling(y, b=B, m=M):
    return b + 2 * y * np.sqrt(1 + m ** 2)


def lebar_atas(y, b=B, m=M):
    return b + 2 * m * y


def debit(y, b=B, m=M, s=S, n=N):
    """Debit Manning Q untuk kedalaman y."""
    A, P = luas(y, b, m), keliling(y, b, m)
    return (1.0 / n) * A * (A / P) ** (2.0 / 3.0) * np.sqrt(s)


def d_debit(y, b=B, m=M, s=S, n=N):
    """Turunan dQ/dy."""
    A, P, T = luas(y, b, m), keliling(y, b, m), lebar_atas(y, b, m)
    dP = 2 * np.sqrt(1 + m ** 2)
    return debit(y, b, m, s, n) * ((5.0 / 3.0) * T / A - (2.0 / 3.0) * dP / P)


def f(y, Q):
    """f(y) = debit Manning dikurangi Q rencana. Akarnya adalah y."""
    return debit(y) - Q


def df(y, Q):
    return d_debit(y)


def froude(y, b=B, m=M):
    A, T = luas(y, b, m), lebar_atas(y, b, m)
    V = debit(y, b, m) / A
    return V / np.sqrt(G * A / T)
