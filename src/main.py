"""Menjalankan seluruh analisis dan menyimpan tabel serta grafik ke hasil/.

Cara menjalankan (dari folder src/):  python main.py
"""
import os
import numpy as np
import pandas as pd
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

import model
from bisection import bisection
from newton_secant import newton_raphson, secant
import interpolasi_regresi as ir
import validasi as val

HASIL = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "hasil")
os.makedirs(HASIL, exist_ok=True)
pd.set_option("display.width", 200)

semua_Q = sorted(model.KALIBRASI + model.UJI)

# 1. Akar persamaan untuk setiap debit -------------------------------------
baris = []
for Q in semua_Q:
    yb, ib, _ = bisection(Q)
    yn, in_, _ = newton_raphson(Q)
    ys, is_, _ = secant(Q)
    yref = val.y_brentq(Q)
    baris.append({
        "Q (m3/s)": Q,
        "y bisection (m)": yb, "iter bisection": ib,
        "y Newton (m)": yn, "iter Newton": in_,
        "y secant (m)": ys, "iter secant": is_,
        "y brentq (m)": yref,
        "galat Newton vs brentq": abs(yn - yref),
        "Fr": model.froude(yref),
        "aliran": "subkritis" if model.froude(yref) < 1 else "superkritis",
        "meluap?": "YA" if yref > model.H else "tidak",
    })
tabel = pd.DataFrame(baris)
tabel.to_csv(os.path.join(HASIL, "tabel_kedalaman.csv"), index=False)
print("\n=== Kedalaman aliran tiap debit ===")
print(tabel.round(6).to_string(index=False))

ringkas = tabel[["Q (m3/s)", "iter bisection", "iter Newton", "iter secant"]]
print("\nRata-rata iterasi:", ringkas.iloc[:, 1:].mean().round(1).to_dict())

# 2. Grafik konvergensi (Q = 0,5 m3/s) -------------------------------------
Qk = 0.5
_, _, r_b = bisection(Qk)
_, _, r_n = newton_raphson(Qk)
_, _, r_s = secant(Qk)
plt.figure(figsize=(6, 4))
plt.semilogy(range(1, len(r_b) + 1), r_b, "o-", ms=3, label="Bisection")
plt.semilogy(range(1, len(r_n) + 1), r_n, "s-", label="Newton Raphson")
plt.semilogy(range(1, len(r_s) + 1), r_s, "^-", label="Secant")
plt.axhline(1e-8, color="gray", ls="--", lw=0.8)
plt.xlabel("Iterasi"); plt.ylabel("Galat relatif perkiraan")
plt.title(f"Konvergensi akar persamaan (Q = {Qk} m3/s)")
plt.legend(); plt.grid(alpha=0.3); plt.tight_layout()
plt.savefig(os.path.join(HASIL, "konvergensi.png"), dpi=150); plt.close()

# 3. Interpolasi dan regresi -----------------------------------------------
Qn = np.array(model.KALIBRASI, float)
yn = np.array([val.y_brentq(q) for q in Qn])
Qu = np.array(model.UJI, float)
yu = np.array([val.y_brentq(q) for q in Qu])

a, b, r2 = ir.regresi_pangkat(Qn, yn)
print(f"\nRegresi pangkat: y = {a:.4f} * Q^{b:.4f}   (R2 pada ln y = {r2:.6f})")

pred = {
    "Linear": ir.linear(Qn, yn, Qu),
    "Lagrange": ir.lagrange(Qn, yn, Qu),
    "Spline kubik": ir.spline_kubik(Qn, yn, Qu),
    "Regresi pangkat": a * Qu ** b,
}
uji = pd.DataFrame({"Q uji (m3/s)": Qu, "y eksak (m)": yu})
for nama, p in pred.items():
    uji[f"{nama} (m)"] = p
    uji[f"galat % {nama}"] = 100 * np.abs(p - yu) / yu
uji.to_csv(os.path.join(HASIL, "tabel_interpolasi.csv"), index=False)
print("\n=== Uji interpolasi pada debit yang tidak dipakai membangun kurva ===")
print(uji.round(5).to_string(index=False))
rmse = {k: np.sqrt(np.mean((v - yu) ** 2)) for k, v in pred.items()}
print("\nRMSE (m):", {k: f"{v:.2e}" for k, v in rmse.items()})
pd.Series(rmse, name="RMSE (m)").to_csv(os.path.join(HASIL, "rmse_interpolasi.csv"))

# Kurva Q - y
Qd = np.linspace(0.15, 1.0, 300)
yd = np.array([val.y_brentq(q) for q in Qd])
fig, ax = plt.subplots(1, 2, figsize=(11, 4))
ax[0].plot(Qd, yd, "k-", lw=1, label="Eksak (brentq)")
ax[0].plot(Qd, ir.spline_kubik(Qn, yn, Qd), "--", label="Spline kubik")
ax[0].plot(Qd, a * Qd ** b, ":", label=f"Regresi y={a:.3f}Q^{b:.3f}")
ax[0].plot(Qn, yn, "ko", label="Titik kalibrasi")
ax[0].plot(Qu, yu, "r^", label="Titik uji")
ax[0].axhline(model.H, color="gray", ls="--", lw=0.8)
ax[0].text(0.17, model.H + 0.01, "tinggi saluran H", fontsize=8, color="gray")
ax[0].set_xlabel("Debit Q (m3/s)"); ax[0].set_ylabel("Kedalaman y (m)")
ax[0].set_title("Kurva debit dan kedalaman"); ax[0].legend(fontsize=8); ax[0].grid(alpha=0.3)
Qs = np.linspace(0.15, 1.0, 300)
ax[1].plot(Qs, ir.lagrange(Qn, yn, Qs) - yd, label="Lagrange")
ax[1].plot(Qs, ir.linear(Qn, yn, Qs) - yd, label="Linear")
ax[1].plot(Qs, ir.spline_kubik(Qn, yn, Qs) - yd, label="Spline kubik")
ax[1].plot(Qs, a * Qs ** b - yd, label="Regresi pangkat")
ax[1].set_xlabel("Debit Q (m3/s)"); ax[1].set_ylabel("Galat (taksiran - eksak) (m)")
ax[1].set_title("Galat tiap metode"); ax[1].legend(fontsize=8); ax[1].grid(alpha=0.3)
plt.tight_layout(); plt.savefig(os.path.join(HASIL, "kurva_Q_y.png"), dpi=150); plt.close()

# 4. Validasi ----------------------------------------------------------------
v = []
for Q in semua_Q:
    yr = val.y_brentq(Q)
    v.append({"Q (m3/s)": Q, "y brentq": yr, "y fsolve": val.y_fsolve(Q),
              "|brentq - fsolve|": abs(yr - val.y_fsolve(Q)),
              "residu Manning |Q(y)-Q|": abs(model.debit(yr) - Q)})
v = pd.DataFrame(v)
v.to_csv(os.path.join(HASIL, "tabel_validasi_scipy.csv"), index=False)
print("\n=== Validasi terhadap SciPy ===")
print(v.to_string(index=False, float_format=lambda x: f"{x:.3e}" if abs(x) < 1e-3 else f"{x:.6f}"))

w = []
for Q in [0.5, 1, 2, 5, 10]:
    ya = val.y_analitik_segitiga(Q)
    yb = val.bisection_segitiga(Q)
    w.append({"Q (m3/s)": Q, "y analitik": ya, "y bisection": yb,
              "galat relatif": abs(yb - ya) / ya})
w = pd.DataFrame(w)
w.to_csv(os.path.join(HASIL, "tabel_validasi_analitik_segitiga.csv"), index=False)
print("\n=== Validasi analitik (penampang segitiga, solusi eksak) ===")
print(w.to_string(index=False, float_format=lambda x: f"{x:.3e}" if x < 1e-3 else f"{x:.6f}"))

# 5. Validasi eksternal ------------------------------------------------------
# (a) Contoh di catatan kuliah Istiarto (UGM), saluran segiempat:
#     b = 20 m, n = 0,03, S = 0,001, Q = 50 m3/s, hasil di slide h = 1,793467 m
y_ist = val.bisection_umum(50.0, b=20.0, m=0.0, s=0.001, n=0.03)
ist = pd.DataFrame([{"kasus": "Istiarto segiempat", "y slide (m)": 1.793467,
                     "y bisection (m)": y_ist, "selisih (m)": abs(y_ist - 1.793467)}])
ist.to_csv(os.path.join(HASIL, "tabel_validasi_istiarto.csv"), index=False)
print("\n=== Validasi terhadap contoh Istiarto (UGM) ===")
print(ist.to_string(index=False, float_format=lambda x: f"{x:.6f}"))

# (b) Uji bolak balik (pendekatan Shirley dan Lopes 1991): pilih y, hitung Q dari
#     Manning, lalu cari y kembali dengan tiga metode. Selisih = galat prosedur.
rt = []
for y_benar in [0.05, 0.1, 0.2, 0.3, 0.5, 0.7, 0.9]:
    Q = float(model.debit(y_benar))
    yb, _, _ = bisection(Q)
    yn, _, _ = newton_raphson(Q)
    ys, _, _ = secant(Q)
    rt.append({"y benar (m)": y_benar, "Q (m3/s)": Q,
               "galat bisection": abs(yb - y_benar),
               "galat Newton": abs(yn - y_benar),
               "galat secant": abs(ys - y_benar)})
rt = pd.DataFrame(rt)
rt.to_csv(os.path.join(HASIL, "tabel_validasi_bolakbalik.csv"), index=False)
print("\n=== Uji bolak balik (y benar -> Q -> y hasil) ===")
print(rt.to_string(index=False, float_format=lambda x: f"{x:.3e}" if x < 1e-3 else f"{x:.6f}"))

# 6. Validasi terhadap contoh perhitungan KP-03 (Tabel A.2.2 dan A.2.3, hlm. 117) --
# Masukan: Q, m, k (Strickler), I, b dari tabel. Dicari: h. Bandingkan dengan kolom h tabel.
kp = []
for garis, data in [("A", val.KP03_A), ("B", val.KP03_B)]:
    for Q, mm, kk, I, bb, h_tab, v_tab in data:
        h_hit = val.bisection_umum(Q, b=bb, m=mm, s=I, n=1.0 / kk)
        v_hit = Q / ((bb + mm * h_hit) * h_hit)
        kp.append({"garis": garis, "Q (m3/dt)": Q, "m": mm, "k": kk, "I": I, "b (m)": bb,
                   "h tabel (m)": h_tab, "h hitung (m)": h_hit, "selisih h (m)": abs(h_hit - h_tab),
                   "v tabel": v_tab, "v hitung": v_hit})
kp = pd.DataFrame(kp)
kp.to_csv(os.path.join(HASIL, "tabel_validasi_kp03.csv"), index=False)
print("\n=== Validasi terhadap KP-03 Tabel A.2.2 dan A.2.3 ===")
print(kp.to_string(index=False, float_format=lambda x: f"{x:.5f}"))
print("Selisih h maksimum (m):", round(kp["selisih h (m)"].max(), 4))

print("\nSelesai. Tabel dan grafik tersimpan di folder hasil/")
