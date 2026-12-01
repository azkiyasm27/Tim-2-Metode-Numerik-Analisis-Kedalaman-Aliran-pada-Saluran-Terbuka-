# Model saluran trapesium dengan persamaan Manning (satuan SI).
import numpy as np

# Parameter saluran (lihat data/parameter.md)
B = 1.0         # lebar dasar (m)
M = 1.0         # talud (H:V)
S = 0.0005      # kemiringan dasar
N = 1.0 / 70.0  # Manning n = 1/k, k = 70 (KP-03)
H = 0.9         # tinggi saluran (m)
G = 9.81        # gravitasi (m/s^2)

KALIBRASI = [0.15, 0.2, 0.3, 0.4, 0.5, 0.6, 0.8, 1.0]
UJI = [0.175, 0.25, 0.35, 0.45, 0.55, 0.7, 0.9]
