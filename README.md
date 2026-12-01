

# Analisis Kedalaman Aliran pada Saluran Terbuka





## 1. PROJECT INFORMATION

- Project Title       : Analisis Kedalaman Aliran pada Saluran Terbuka

- Course            : Metode Numerik (Semester Ganjil 2026/2027)

- Group Number      : Kelompok 2

- Project Description : Tugas Besar Metode Numerik (Tim 2) : menentukan kedalaman aliran normal pada saluran tebuka dari persamaan Manning yang nonlinier. Membandingkan konvergensi bisection, Newton-Raphson, dan secant, menyusun kurva debit dan kedalaman dengan interpolasi dan regresi.







## 2. TEAM

| No | Nama Lengkap | GitHub | Tugas / Bagian | NIM |
| :-: | :--- | :--- | :--- | :--- |
| 1 | AZKIYA SATYA MADYANTARA | [@azkiyasm27](https://github.com) | Readme.md , Parameter.md, Model.py | 20250204048 |
| 2 | VATLYSIUS MARKUS LUMBAN GAOL | [@vatlysiusmarkus-eng](https://github.com) | Bisection | 20250204056 |
| 3 | JIHAN ARIYANTI | [@aryntijihan25-ops](https://github.com) | Newton-Raphson | 20250204037 |
| 4 | GALANG ARYA RAMADHAN | [@galangganteng123](https://github.com) | Interpolasi & Regresi | 20250204022 |
| 5 | KAFKA AZRAEI WIDIATMOKO | [@kafkaazraei-av](https://github.com) | Validasi dan Hasil | 20250204057 |




## 3. PROJECT PROGRESS

| Minggu | Deskripsi Pekerjaan | PIC | Status |
| :---: | :--- | :---: | :---: |
| **Week P8** | Penentuan geometri penampang saluran, parameter kekasaran, dan skenario debit | All members | In progress |
| **Week P8** | Readme.md , Parameter.md, Model.py | Azkiya Satya Madyantara | In progress |
| **Week P9 - P12** | Bisection | Jihan Ariyanti | In progress |
| **Week P9 - P12** | Newton-Raphson | Galang Arya Ramadhan | In progress |
| **Week P9 - P12** | Interpolasi & Regresi | Vatlysius Markus Lumban Gaol | In progress |
| **Week P9 - P12** | Validasi dan Hasil | Kafka Azraei Widiatmoko | In progress |

## 4. LATAR MASALAH

Saluran irigasi harus mengalirkan debit rencana tanpa meluap. Jika debit Q diketahui, kedalaman aliran y harus
dicari. Hubungan Q dan y tidak linier sehingga y tidak bisa dicari dengan aljabar biasa, melainkan secara numerik
(Shirley dan Lopes, 1991, Istiarto).

## 5. ASUMSI & DATA YANG DIPAKAI

Rincian, justifikasi, nomor tabel sumber, dan daftar simbol ada di [`data/parameter.md`](data/parameter.md).

| Parameter | Nilai | Dasar |
|---|---|---|
| Penampang | Trapesium | KP-03 |
| Lebar dasar b | 1,0 m | b/h = 1,44 pada Q maks (KP-03 Tabel A.2.1) |
| Talud m | 1,0 | KP-03 Tabel 4-3 (h < 0,75 m) |
| Kemiringan dasar S | 0,0005 | Orde kemiringan KP-03 Tabel A.2.2, Froude < 0,55 |
| Strickler k, Manning n | 70, n = 1/70 = 0,0143 | KP-03 subbab 4.3.2 (pasangan beton) |
| Tinggi saluran H | 0,9 m | y maks 0,696 m + jagaan 0,20 m (KP-03 Tabel 4-4) |
| Debit | 0,15 sampai 1,0 m3/s | Mengikuti rentang Tabel A.2.1 KP-03 |

Asumsi: aliran seragam permanen (kedalaman normal), saluran prismatik, n konstan terhadap kedalaman.

## 6. MODEL MATEMATIS

Persamaan Manning (SI):

```
Q = (1/n) * A * R^(2/3) * S^(1/2)
A = (b + m*y) * y
P = b + 2*y*sqrt(1 + m^2)
R = A / P
```

Untuk debit rencana Q, dicari akar dari:

```
f(y) = Q_manning(y) - Q = 0
```

Turunan analitik untuk Newton Raphson (T = b + 2my adalah lebar permukaan air):

```
dQ/dy = Q * [ (5/3) * T/A - (2/3) * (dP/dy)/P ],   dP/dy = 2*sqrt(1 + m^2)
```

## 7. METODE NUMERIK YANG DIGUNAKAN

| Metode | Tujuan | Alasan dipilih |
|---|---|---|
| Bisection | Akar f(y) = 0 | Selalu konvergen jika akar terkurung |
| Newton Raphson | Akar f(y) = 0 | Cepat, turunan Manning tersedia secara analitik |
| Secant | Akar f(y) = 0 | Cepat tanpa perlu turunan |
| Interpolasi (linear, Lagrange, spline kubik) | Kurva y = g(Q) | Menaksir y pada Q baru tanpa menyelesaikan ulang akar |
| Regresi pangkat y = a Q^b | Model ringkas kurva | Bentuk pangkat sesuai sifat Manning |

Kriteria berhenti sama untuk ketiga metode akar: galat relatif perkiraan < 1e-8.
Tebakan awal: bisection pada [1e-6, 10] m, Newton y0 = 0,5 m, secant y0 = 0,3 dan y1 = 0,7 m.

## 8. CARA MENJALANKAN KODE

## 9. RINGKASAN HASIL

## 10. DOCUMENTATION

## 11. KNOWN ISSUES

## 12. REFERENSI

1. Kementerian Pekerjaan Umum, Ditjen Sumber Daya Air (2013). Standar Perencanaan Irigasi, KP-03 Saluran.
2. Chow, V.T. (1959). Open-Channel Hydraulics. McGraw-Hill. Tabel 5-6.
3. Shirley, E.D. dan Lopes, V.L. (1991). Normal-Depth Calculations in Complex Channel Sections. Journal of Irrigation and Drainage Engineering 117(2), 220 sampai 232.
4. Istiarto (UGM). Akar Persamaan, catatan kuliah Metode Numerik.
5. Chapra, S.C. Applied Numerical Methods with MATLAB for Engineers and Scientists, 4th ed.


