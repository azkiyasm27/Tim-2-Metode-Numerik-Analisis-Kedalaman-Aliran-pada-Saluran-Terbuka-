# Parameter Saluran dan Acuan Referensi

Proyek: Analisis Kedalaman Aliran pada Saluran Terbuka (Tim 2)
Mata kuliah: Metode Numerik, Universitas Esa Unggul, Semester Ganjil 2026/2027

## 1. Gambaran Saluran

Saluran irigasi pasangan beton berpenampang trapesium. Lebar dasar, talud, dan kemiringan diambil dari
contoh perhitungan KP-03 (Lampiran II, Tabel A.2.2 Garis A, baris debit 0,50 m^3/dt). Koefisien kekasaran
diganti dengan nilai pasangan beton dari KP-03 (k = 70). Aliran dianggap seragam permanen (kedalaman normal),
saluran prismatik, dan kekasaran dinding konstan terhadap kedalaman.

## 2. Parameter dan Sumbernya

| Parameter | Simbol | Nilai | Sumber di KP-03 |
|---|---|---|---|
| Bentuk penampang | - | Trapesium | Bab IV, rumus A = (b + m*h)*h |
| Lebar dasar | b | 0,88 m | Tabel A.2.2 (Garis A), baris Q = 0,50, kolom B, hlm. 117 |
| Kemiringan talud | m | 1,0 | Tabel A.2.2 baris yang sama, kolom m. Sesuai Tabel 4-3 untuk pasangan dengan h < 0,75 m, hlm. 55 |
| Kemiringan dasar | S (= I) | 0,0005 | Tabel A.2.2 baris yang sama, kolom I (0,50 x 10^-3) |
| Koefisien Strickler | k | 70 | Subbab 4.3.2, pasangan beton, hlm. 54 |
| Koefisien Manning | n = 1/k | 0,0143 | Konversi dari k. Chow (1959) Tabel 5-6 beton troweled 0,011 sampai 0,015 |
| Tinggi jagaan pasangan | F1 | 0,20 m | Tabel 4-4, kolom Pasangan (F1), Q < 0,5 dan 0,5 sampai 1,5, hlm. 56 |
| Tinggi saluran | H | 1,0 m | y pada Q maksimum 0,731 m ditambah F1 0,20 m = 0,931 m, dibulatkan ke 1,0 m |
| Gravitasi | g | 9,81 m/s^2 | Konstanta fisika |

Catatan penting: baris Q = 0,50 pada Tabel A.2.2 adalah saluran tanah (k = 35, h = 0,73 m, v = 0,42 m/s).
Tim memakai b, m, dan I dari baris itu, lalu mengganti k menjadi 70 untuk pasangan beton. Gabungan ini adalah
komposisi tim, bukan satu baris KP-03. Prosedur KP-03 subbab 4.3.3 untuk saluran pasangan (kedalaman air sama
dengan saluran tanah dan lebar dasar lebih kecil) tidak diterapkan penuh.

Catatan simbol: KP-03 memakai koefisien Strickler k, sedangkan model Manning memakai n. Keduanya berkebalikan,
n = 1/k. Kedalaman air y pada model ini sama dengan h (tinggi air) di KP-03. Tinggi saluran H adalah y ditambah
tinggi jagaan.

## 3. Daftar Simbol dan Keterangan

### Data masukan

| Simbol | Nama | Satuan | Keterangan |
|---|---|---|---|
| Q | Debit aliran | m^3/s | Volume air yang lewat di saluran setiap detik. Ini data yang diketahui dari skenario |
| b | Lebar dasar saluran | m | Lebar bagian bawah saluran yang datar |
| m | Kemiringan talud | - | Dinding saluran miring. Nilai m = 1 berarti setiap naik 1 m ke atas, dinding bergeser 1 m ke samping |
| S | Kemiringan dasar saluran | m/m | Turunnya dasar saluran untuk setiap 1 m panjang. Di KP-03 simbol ini ditulis I. Di tabel KP-03 satuannya 10^-3, jadi 0,50 dibaca 0,0005 |
| k | Koefisien Strickler | m^(1/3)/s | Ukuran kehalusan dinding menurut KP-03. Makin besar k, makin halus dinding |
| n | Koefisien Manning | s/m^(1/3) | Ukuran kekasaran dinding. Makin besar n, makin kasar dinding. Hubungannya dengan Strickler adalah n = 1/k |
| H | Tinggi saluran | m | Jarak dari dasar sampai tepi atas saluran. Air yang melewati tinggi ini berarti meluap |
| g | Percepatan gravitasi | m/s^2 | Konstanta sebesar 9,81 |

### Besaran yang dicari atau dihitung

| Simbol | Nama | Satuan | Keterangan |
|---|---|---|---|
| y | Kedalaman aliran | m | Tinggi air di dalam saluran. Ini yang dicari dengan metode numerik. Di KP-03 dan catatan Istiarto ditulis h |
| A | Luas penampang basah | m^2 | Luas bagian penampang yang terisi air, dihitung dari A = (b + m*y)*y |
| P | Keliling basah | m | Panjang dinding dan dasar yang bersentuhan dengan air, dihitung dari P = b + 2*y*sqrt(1 + m^2) |
| R | Jari jari hidrolis | m | Perbandingan luas dan keliling basah, R = A/P. Nilai ini menggambarkan seberapa efisien bentuk penampang |
| T | Lebar permukaan air | m | Lebar muka air bagian atas, T = b + 2*m*y |
| V | Kecepatan rata rata aliran | m/s | Kecepatan air, dihitung dari V = Q/A. Di KP-03 ditulis v |
| Fr | Bilangan Froude | tanpa satuan | Ukuran ketenangan aliran. Nilai di bawah 1 berarti aliran tenang (subkritis). KP-03 menganjurkan di bawah 0,55 agar stabil |
| F1 | Tinggi jagaan | m | Sisa tinggi saluran di atas muka air. Dibutuhkan agar air tidak meluap saat debit naik sedikit |

## 4. Skenario Debit

Rentang 0,15 sampai 1,0 m^3/s adalah skenario tim. Kapasitas saluran pada y = H sekitar 1,87 m^3/s.

| Kelompok | Debit Q (m^3/s) | Fungsi |
|---|---|---|
| Kalibrasi | 0,15 / 0,2 / 0,3 / 0,4 / 0,5 / 0,6 / 0,8 / 1,0 | Membangun kurva Q dan y |
| Uji | 0,175 / 0,25 / 0,35 / 0,45 / 0,55 / 0,7 / 0,9 | Tidak dipakai membangun kurva, untuk menguji galat interpolasi |

## 5. Pengecekan Terhadap Kriteria KP-03

| Kriteria | Batas KP-03 | Hasil desain | Status |
|---|---|---|---|
| Kecepatan maksimum pasangan beton | 3 m/s (subbab 4.3.1, hlm. 53) | 0,51 sampai 0,85 m/s | Terpenuhi |
| Bilangan Froude | kurang dari 0,55 (hlm. 53 sampai 54) | 0,35 sampai 0,38 | Terpenuhi |
| Talud pasangan, h < 0,75 m | 1,00 (Tabel 4-3, hlm. 55) | m = 1,0, y maks = 0,731 m | Terpenuhi |
| Tinggi jagaan pasangan | 0,20 m (Tabel 4-4, hlm. 56) | H - y maks = 0,269 m | Terpenuhi |
| Tidak meluap | y < H | 0,731 m < 1,0 m | Terpenuhi |

## 6. Rujukan Hasil Perkiraan

Dipakai untuk mengecek kode. Nilai dihitung dengan persamaan Manning dan `scipy.optimize.brentq`.

| Q (m^3/s) | y (m) | V (m/s) | Froude |
|---|---|---|---|
| 0,15 | 0,260 | 0,51 | 0,35 |
| 0,3 | 0,385 | 0,62 | 0,36 |
| 0,5 | 0,508 | 0,71 | 0,37 |
| 0,8 | 0,652 | 0,80 | 0,38 |
| 1,0 | 0,731 | 0,85 | 0,38 |

## 7. Persamaan yang Dipakai

```
Q = (1/n) * A * R^(2/3) * S^(1/2)        (KP-03: Q = k * A * R^(2/3) * I^(1/2))
A = (b + m*y) * y
P = b + 2*y*sqrt(1 + m^2)
R = A / P
T = b + 2*m*y
V = Q / A
Fr = V / sqrt(g*A/T)
n = 1/k
```

## 8. Batasan Model

- Hanya aliran seragam permanen.
- n dianggap konstan terhadap kedalaman.
- Panjang saluran tidak dipakai karena Manning hanya bergantung pada penampang.
- Rentang debit 0,15 sampai 1,0 m^3/s adalah skenario tim. b, m, dan I berasal dari baris saluran tanah KP-03, lalu k diganti 70 (menyesuaikan dengan nilai k beton).

## 9. Kasus Pembanding Eksternal untuk Validasi

| Kasus | Sumber | Hasil acuan |
|---|---|---|
| 26 baris profil saluran (Q, m, k, I, b diketahui, h dicari) | KP-03 Tabel A.2.2 dan A.2.3, hlm. 117 | h pada tabel, selisih maksimum 0,005 m (tabel dibulatkan dua desimal) |
| Saluran segiempat, b = 20 m, n = 0,03, S = 0,001, Q = 50 m^3/s | Istiarto (UGM), "Akar Persamaan", slide 7 dan 14 | h = 1,793467 m |
| Uji bolak balik: pilih y, hitung Q, cari y kembali | Pendekatan uji Shirley dan Lopes (1991) | galat mendekati nol |
| Penampang segitiga, solusi tertutup | Diturunkan sendiri dari A dan P segitiga | galat sekitar 1e-11 |

## 10. Referensi

1. Direktorat Jenderal Sumber Daya Air (2013). Standar Perencanaan Irigasi, Kriteria Perencanaan Bagian Saluran (KP-03). Jakarta: Kementerian Pekerjaan Umum. 
2. Chow, V.T. (1959). Open-Channel Hydraulics. McGraw-Hill. Tabel 5-6 (salinan PDF halaman 64).
3. Shirley, E.D. dan Lopes, V.L. (1991). Normal-Depth Calculations in Complex Channel Sections. Journal of Irrigation and Drainage Engineering 117(2), 220 sampai 232.
4. Istiarto (UGM). Akar Persamaan, catatan kuliah Metode Numerik.
5. Chapra, S.C. Applied Numerical Methods with MATLAB for Engineers and Scientists, 4th ed.: bisection (subbab 5.4), Newton Raphson (6.2), secant (6.3), Brent (6.4), Lagrange (17.3), osilasi interpolasi (17.5), spline kubik (18.4), linearisasi regresi (14.4).
6. Dokumentasi SciPy: scipy.optimize.brentq, scipy.optimize.fsolve, scipy.interpolate.CubicSpline.
