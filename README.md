# Analisis Kedalaman Aliran pada Saluran Terbuka

## 1. PROJECT INFORMATION

- Project Title       : Analisis Kedalaman Aliran pada Saluran Terbuka
- Course              : Metode Numerik (Semester Ganjil 2026/2027)
- Group Number        : Kelompok 2
- Project Description : Tugas Besar Metode Numerik (Tim 2): menentukan kedalaman aliran normal pada saluran terbuka dari persamaan Manning yang nonlinier. Ukuran saluran mengacu pada contoh perhitungan KP-03. Membandingkan konvergensi bisection, Newton Raphson, dan secant, menyusun kurva debit dan kedalaman dengan interpolasi dan regresi, serta memvalidasi hasil terhadap tabel KP-03, SciPy, solusi analitik, dan contoh referensi.

## 2. TEAM

| No | Nama Lengkap |  Username GitHub | Tugas / Bagian | NIM | Posisi |
| :-: | :--- | :--- | :--- | :--- | :--- |
| 1 | AZKIYA SATYA MADYANTARA | [@azkiyasm27](https://github.com) | Readme.md, Parameter.md, Model.py | 20250204048 | Ketua |
| 2 | VATLYSIUS MARKUS LUMBAN GAOL | [@vatlysiusmarkus-eng](https://github.com) | Interpolasi dan Regresi | 20250204056 | Anggota |
| 3 | JIHAN ARIYANTI | [@aryntijihan25-ops](https://github.com) | Bisection | 20250204037 | Anggota |
| 4 | GALANG ARYA RAMADHAN | [@galangganteng123](https://github.com) | Newton-Raphson | 20250204022 | Anggota | 
| 5 | KAFKA AZRAEI WIDIATMOKO | [@kafkaazraei-av](https://github.com) | Validasi dan Hasil | 20250204057 | Anggota |

## 3. PROJECT PROGRESS

| Minggu | Deskripsi Pekerjaan | PIC | Status |
| :---: | :--- | :---: | :---: |
| **Week P8** | Penentuan geometri penampang saluran, parameter kekasaran, dan skenario debit | All members | Done |
| **Week P8 - P12** | Readme.md, Parameter.md, Model.py, Bisection, Newton-Raphson, Validasi dan Hasil | Azkiya Satya Madyantara | Done |
| **Week P9 - P12** | Bisection | Jihan Ariyanti | Done |
| **Week P9 - P12** | Newton-Raphson | Galang Arya Ramadhan | - |
| **Week P9 - P12** | Interpolasi & Regresi, Persamaaan.md, Validasi dan Hasil | Vatlysius Markus Lumban Gaol | Done |
| **Week P9 - P12** | Validasi dan Hasil | Kafka Azraei Widiatmoko | - |

## 4. LATAR MASALAH

Saluran irigasi harus mengalirkan debit rencana tanpa meluap. Jika debit Q diketahui, kedalaman aliran y harus
dicari. Hubungan Q dan y tidak linier sehingga y tidak bisa dicari dengan aljabar biasa, melainkan secara numerik
(Shirley dan Lopes, 1991, Istiarto).

## 5. ASUMSI & DATA YANG DIPAKAI

Rincian, justifikasi, nomor tabel sumber, dan daftar simbol ada di [`data/parameter.md`](data/parameter.md).
Penurunan persamaan dan hasil kedalaman per debit ada di [`data/persamaan.md`](data/persamaan.md).

| Parameter | Nilai | Sumber di KP-03 |
|---|---|---|
| Penampang | Trapesium | KP-03 |
| Lebar dasar b | 0,88 m | Tabel A.2.2 Garis A, baris Q = 0,50, hlm. 117 |
| Talud m | 1,0 | Tabel A.2.2 baris yang sama, sesuai Tabel 4-3 (h < 0,75 m) |
| Kemiringan dasar S (= I di KP-03) | 0,0005 | Tabel A.2.2 baris yang sama (0,50 x 10^-3) |
| Strickler k, Manning n | 70, n = 1/70 = 0,0143 | Subbab 4.3.2 (pasangan beton) |
| Tinggi jagaan F1 | 0,20 m | Tabel 4-4, kolom Pasangan (F1) |
| Tinggi saluran H | 1,0 m | y maks 0,731 m + F1 0,20 m = 0,931 m, dibulatkan ke 1,0 m |
| Debit | 0,15 sampai 1,0 m3/s | Skenario tim |

Baris Q = 0,50 pada Tabel A.2.2 adalah saluran tanah (k = 35). Tim memakai b, m, dan I dari baris itu lalu mengganti
k menjadi 70 untuk pasangan beton, sehingga gabungan ini adalah komposisi tim. Kedalaman air y pada model ini sama
dengan h (tinggi air) di KP-03. Tinggi saluran H adalah y ditambah tinggi jagaan.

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

**Kebutuhan:** Python 3 dengan library NumPy, SciPy, Matplotlib, dan Pandas (daftar ada di `requirements.txt`).

**Di laptop**

```bash
git clone https://github.com/USERNAME/NAMA-REPO
cd NAMA-REPO
pip install -r requirements.txt
cd src
python main.py
```

**Di Google Colab** (library sudah terpasang)

```
!git clone https://github.com/USERNAME/NAMA-REPO
%cd NAMA-REPO/src
!python main.py
```

Catatan:
- Jalankan dari folder `src/` karena file kode saling memanggil dengan `from model import ...`.
- Folder `hasil/` dibuat otomatis, berisi tabel (`.csv`), grafik (`.png`), dan log eksekusi.
- Untuk mengganti ukuran saluran atau daftar debit, ubah angka di bagian atas `src/model.py`, lalu jalankan ulang.

## 9. RINGKASAN HASIL

### 9.1 Kedalaman aliran tiap debit (tabel lengkap: `hasil/tabel_kedalaman.csv`)

| Q (m3/s) | y (m) | Iter. bisection | Iter. Newton | Iter. secant | Froude |
|---|---|---|---|---|---|
| 0,15 | 0,2602 | 32 | 5 | 6 | 0,35 |
| 0,3 | 0,3847 | 32 | 5 | 6 | 0,36 |
| 0,5 | 0,5084 | 31 | 3 | 6 | 0,37 |
| 0,8 | 0,6516 | 31 | 5 | 5 | 0,38 |
| 1,0 | 0,7310 | 31 | 5 | 5 | 0,38 |

Semua debit menghasilkan aliran subkritis dengan Froude 0,35 sampai 0,38 (batas KP-03: kurang dari 0,55) dan
kecepatan 0,51 sampai 0,85 m/s (batas pasangan beton: 3 m/s). Kapasitas saluran pada y = H sekitar 1,87 m3/s,
sehingga debit tertinggi tidak meluap dan masih menyisakan jagaan 0,269 m.

### 9.2 Perbandingan konvergensi

Rata-rata iterasi pada 15 debit sampai galat kurang dari 1e-8:

| Metode | Rata-rata iterasi | Catatan |
|---|---|---|
| Bisection | 31,5 | Paling lambat, paling aman |
| Newton Raphson | 4,5 | Paling cepat, butuh turunan |
| Secant | 5,8 | Hampir secepat Newton, tanpa turunan |

Grafik konvergensi ada di `hasil/konvergensi.png`.

### 9.3 Kurva debit dan kedalaman

![Kurva Q dan y](figures/kurva_Qy.md)

Regresi pangkat: **y = 0,7376 Q^0,5449** (R2 pada ln y = 0,99971).

Uji pada 7 debit yang tidak dipakai membangun kurva (`hasil/tabel_interpolasi.csv`):

| Metode | RMSE (m) | Galat maksimum (%) |
|---|---|---|
| Spline kubik | 4,9e-5 | 0,021 |
| Lagrange (8 titik) | 1,8e-4 | 0,070 |
| Interpolasi linear | 1,3e-3 | 0,56 |
| Regresi pangkat | 2,4e-3 | 0,62 |

Spline kubik paling akurat. Lagrange sangat baik di tengah rentang tetapi galatnya paling besar di ujung.
Regresi pangkat paling ringkas, namun hanya pendekatan karena penampang trapesium tidak persis berbentuk pangkat.

### 9.4 Validasi

| No | Pembanding | Hasil | Berkas |
|---|---|---|---|
| 1 | Contoh KP-03 Tabel A.2.2 dan A.2.3 (26 baris) | Selisih h paling besar 0,005 m | `tabel_validasi_kp03.csv` |
| 2 | SciPy (`brentq`, `fsolve`) | Selisih di bawah 1e-15 m | `tabel_validasi_scipy.csv` |
| 3 | Contoh Istiarto (saluran segiempat) | 1,793467 m, sama dengan slide | `tabel_validasi_istiarto.csv` |
| 4 | Solusi analitik penampang segitiga | Galat relatif sekitar 3e-11 | `tabel_validasi_analitik_segitiga.csv` |
| 5 | Uji bolak balik (pilih y, hitung Q, cari y kembali) | Bisection 3e-9 m, Newton dan secant di bawah 1e-14 m | `tabel_validasi_bolakbalik.csv` |

## 10. DOCUMENTATION

### 10.1 Struktur repository

```
repo/
├── README.md
├── requirements.txt
├── data/
│   ├── parameter.md
│   └── persamaan.md
├── src/
│   ├── model.py
│   ├── bisection.py
│   ├── newton_secant.py
│   ├── interpolasi_regresi.py
│   ├── validasi.py
│   └── main.py
└── hasil/
```

### 10.2 Alur program

```
parameter.md -> model.py -> bisection.py / newton_secant.py -> interpolasi_regresi.py
                                         |                              |
                                         +---------> validasi.py <------+
                                                         |
                                                      main.py -> hasil/
```

`model.py` menyediakan rumus dan parameter, tiga metode akar mencari kedalaman, interpolasi dan regresi membuat
kurva, `validasi.py` membuktikan hasil benar, dan `main.py` menjalankan semuanya.

### 10.3 Berkas keluaran di folder `hasil/`

| Berkas | Isi |
|---|---|
| `tabel_kedalaman.csv` | Kedalaman, iterasi, dan Froude untuk 15 debit |
| `tabel_interpolasi.csv` | Uji interpolasi pada 7 debit uji |
| `rmse_interpolasi.csv` | Galat gabungan tiap metode interpolasi |
| `tabel_validasi_*.csv` | Lima tabel validasi (KP-03, SciPy, Istiarto, segitiga, bolak balik) |
| `konvergensi.png` | Grafik galat tiap iterasi untuk tiga metode akar |
| `kurva_Q_y.png` | Kurva debit dan kedalaman beserta galat tiap metode |
| `log_eksekusi.txt` | Keluaran lengkap program |

### 10.4 Grafik

![Konvergensi](figures/konvergensi.md)

![Kurva debit dan kedalaman](figures/kurva_Qy.md)

### 10.5 Daftar simbol

Daftar simbol lengkap dengan satuannya ada di [`data/parameter.md`](data/parameter.md), bagian 3.

## 11. KNOWN ISSUES

| No | Kendala | Rencana penyelesaian |
|---|---|---|
| 1 | Lebar dasar, talud, dan kemiringan diambil dari baris saluran tanah (k = 35) KP-03, lalu k diganti 70 untuk beton. Prosedur KP-03 subbab 4.3.3 untuk saluran pasangan tidak diterapkan penuh | Dijelaskan sebagai komposisi tim. Jika waktu cukup, hitung ulang dengan prosedur 4.3.3 sebagai pembanding |
| 2 | Talud 1:1 hanya berlaku untuk h di bawah 0,75 m (Tabel 4-3), sedangkan y maksimum 0,731 m, sehingga margin tipis | Tambahkan analisis variasi talud 1,5 pada bagian sensitivitas |
| 3 | Jumlah iterasi Newton dan secant bergantung pada tebakan awal | Uji beberapa tebakan awal dan bandingkan hasilnya |
| 4 | Bisection memakai rentang tetap [1e-6, 10] m, debit yang sangat besar butuh rentang lebih lebar | Perluas rentang atau cari batas atas otomatis |
| 5 | Model hanya aliran seragam dan nilai n dianggap konstan terhadap kedalaman | Dicatat sebagai batasan, di luar cakupan tugas |
| 6 | Nomor tabel dan halaman KP-03 serta Chow dibaca dari salinan PDF, salinan Chow berupa scan beresolusi rendah | Cocokkan dengan dokumen asli sebelum dikumpulkan |

## 12. REFERENSI

1. Direktorat Jenderal Sumber Daya Air (2013). Standar Perencanaan Irigasi, Kriteria Perencanaan Bagian Saluran (KP-03). Jakarta: Kementerian Pekerjaan Umum.
2. Chow, V.T. (1959). Open-Channel Hydraulics. McGraw-Hill. Tabel 5-6.
3. Shirley, E.D. dan Lopes, V.L. (1991). Normal-Depth Calculations in Complex Channel Sections. Journal of Irrigation and Drainage Engineering 117(2), 220 sampai 232.
4. Istiarto (UGM). Akar Persamaan, catatan kuliah Metode Numerik.
5. Chapra, S.C. Applied Numerical Methods with MATLAB for Engineers and Scientists, 4th ed.: bisection (5.4), Newton Raphson (6.2), secant (6.3), Brent (6.4), Lagrange (17.3), osilasi interpolasi (17.5), spline kubik (18.4), linearisasi regresi (14.4).
6. Dokumentasi SciPy.
