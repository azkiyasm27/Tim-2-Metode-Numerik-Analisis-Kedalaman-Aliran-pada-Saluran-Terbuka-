# Pembentukan Persamaan Hubungan Debit dan Kedalaman Aliran serta Penyelesaian Numerik

## 1. Pembentukan Persamaan Debit dan Kedalaman Aliran

Hubungan antara debit aliran (Q) dan kedalaman aliran (y) pada saluran irigasi trapesium ditentukan menggunakan
persamaan Manning. Persamaan ini digunakan karena aliran diasumsikan seragam permanen dengan nilai kekasaran
saluran yang konstan.

Persamaan Manning:

```
Q = (1/n) * A * R^(2/3) * S^(1/2)
```

Parameter desain (sumber lengkap ada di `data/parameter.md`):

- Lebar dasar saluran (b) = 0,88 m, dari KP-03 Tabel A.2.2 Garis A baris Q = 0,50
- Kemiringan talud (m) = 1,0, dari baris yang sama dan sesuai Tabel 4-3
- Kemiringan dasar (S) = 0,0005, dari baris yang sama (kolom I bernilai 0,50 x 10^-3)
- Koefisien Strickler (k) = 70 m^(1/3)/s, dari KP-03 subbab 4.3.2 untuk pasangan beton
- Tinggi saluran (H) = 1,0 m, yaitu y maksimum 0,731 m ditambah jagaan 0,20 m, dibulatkan

Koefisien Manning:

```
n = 1/k = 1/70 = 0,014286
```

Luas penampang basah:

```
A = (b + m*y)*y
A = (0,88 + y)*y
A = 0,88*y + y^2
```

Keliling basah:

```
P = b + 2*y*sqrt(1 + m^2)
P = 0,88 + 2*sqrt(2)*y
P = 0,88 + 2,8284271*y
```

Jari-jari hidraulis:

```
R = A/P
R = (0,88*y + y^2)/(0,88 + 2,8284271*y)
```

Dengan substitusi seluruh parameter ke persamaan Manning diperoleh:

```
Q = (1/0,014286)*(0,88*y + y^2)*
    ((0,88*y + y^2)/(0,88 + 2,8284271*y))^(2/3)*
    sqrt(0,0005)
```

Setelah penyederhanaan, konstanta 70 * sqrt(0,0005) = 1,5652476, sehingga:

```
Q(y) = 1,5652476*(0,88*y + y^2)*
       ((0,88*y + y^2)/(0,88 + 2,8284271*y))^(2/3)
```

Persamaan tersebut merupakan persamaan nonlinear yang menghubungkan debit dengan kedalaman aliran.

## 2. Penyelesaian Persamaan Secara Numerik

Untuk memperoleh kedalaman aliran berdasarkan debit yang diketahui, persamaan disusun menjadi:

```
f(y) = Q(y) - Q_target = 0
```

Penyelesaian dilakukan menggunakan metode Bisection atau metode bagi dua. Metode Newton Raphson dan secant
dipakai sebagai pembanding.

Tahapan penyelesaian:

1. Menentukan interval awal kedalaman [1e-6, 10] m, yaitu selang yang memuat akar.
2. Menghitung nilai tengah interval.
3. Memasukkan nilai tengah ke persamaan debit Manning.
4. Menghitung residual antara debit hasil perhitungan dan debit target.
5. Memperbarui interval berdasarkan tanda residual.
6. Mengulangi proses sampai galat relatif perkiraan kurang dari toleransi 10^-8.

## 3. Hasil Penyelesaian Numerik

### 3.1 Hasil Kelompok Kalibrasi

| Debit Q (m3/s) | Kedalaman y (m) |
|---:|---:|
| 0,150 | 0,260193 |
| 0,200 | 0,306552 |
| 0,300 | 0,384726 |
| 0,400 | 0,450586 |
| 0,500 | 0,508353 |
| 0,600 | 0,560275 |
| 0,800 | 0,651596 |
| 1,000 | 0,731034 |

Kelompok kalibrasi digunakan untuk membangun hubungan antara debit dan kedalaman aliran.

### 3.2 Hasil Kelompok Pengujian

| Debit Q (m3/s) | Kedalaman y (m) |
|---:|---:|
| 0,175 | 0,284164 |
| 0,250 | 0,347583 |
| 0,350 | 0,418863 |
| 0,450 | 0,480313 |
| 0,550 | 0,534945 |
| 0,700 | 0,607719 |
| 0,900 | 0,692544 |

Kelompok pengujian tidak digunakan dalam pembentukan kurva kalibrasi. Data ini digunakan sebagai pembanding
untuk mengevaluasi ketelitian model interpolasi.

## 4. Evaluasi Parameter Hidraulika

Kecepatan aliran:

```
V = Q/A
```

Bilangan Froude:

```
Fr = V/sqrt(g*A/T),   T = b + 2*m*y
```

Hasil perhitungan menunjukkan:

- Kecepatan aliran: 0,506 sampai 0,849 m/s.
- Bilangan Froude: 0,351 sampai 0,382.
- Kedalaman maksimum: 0,731034 m pada Q = 1,0 m3/s.
- Kapasitas saluran pada y = H: sekitar 1,87 m3/s.

Tinggi jagaan pada debit maksimum:

```
F = H - y
F = 1,00 - 0,731034
F = 0,268966 m
```

Hasil tersebut memenuhi kriteria KP-03:

- Kecepatan maksimum pasangan beton 3 m/s (subbab 4.3.1).
- Bilangan Froude kurang dari 0,55.
- Tinggi jagaan pasangan minimum 0,20 m (Tabel 4-4).

Talud 1:1 sesuai Tabel 4-3 untuk h di bawah 0,75 m, dan kedalaman maksimum 0,731 m masih di bawah batas itu
dengan margin tipis.

## 5. Kesimpulan

Berdasarkan pembentukan persamaan Manning dan penyelesaian secara numerik menggunakan metode Bisection,
diperoleh persamaan nonlinear yang menghubungkan debit dan kedalaman aliran pada saluran irigasi trapesium
pasangan beton.

Kedalaman normal meningkat dari 0,260193 m pada debit 0,15 m3/s menjadi 0,731034 m pada debit 1,00 m3/s.

Seluruh hasil perhitungan memenuhi kriteria kecepatan maksimum, bilangan Froude, dan tinggi jagaan berdasarkan
parameter perencanaan KP-03.

Data kalibrasi selanjutnya digunakan untuk membangun model interpolasi, sedangkan data pengujian digunakan untuk
mengevaluasi tingkat ketelitian model tersebut.
