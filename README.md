# Praktikum K-Means Clustering (Iris Dataset)

## Deskripsi

Project ini merupakan implementasi algoritma **K-Means Clustering** menggunakan Python dengan memanfaatkan **Iris Dataset** sebagai data alternatif pada praktikum pembelajaran mesin.

Tujuan dari project ini adalah memahami proses pengelompokan data (*clustering*) berdasarkan kemiripan karakteristik menggunakan algoritma **K-Means**, mulai dari preprocessing data, normalisasi, hingga visualisasi hasil clustering.

Dataset Iris digunakan untuk mengelompokkan data berdasarkan karakteristik bunga iris, khususnya ukuran kelopak bunga (*petal*).

---

## Tujuan Praktikum

- Memahami konsep K-Means Clustering
- Mengimplementasikan algoritma K-Means menggunakan Python
- Melakukan preprocessing data
- Melakukan normalisasi data
- Memvisualisasikan hasil clustering
- Menganalisis hasil pengelompokan data

---

## Library yang Digunakan

Project ini menggunakan beberapa library Python berikut:

```bash
pandas
numpy
matplotlib
scikit-learn
```

Install dependency:

```bash
pip install pandas numpy matplotlib scikit-learn
```

---

## Dataset

Dataset yang digunakan adalah:

**Iris Dataset**

Dataset ini berisi data karakteristik bunga iris, seperti:

- Sepal Length
- Sepal Width
- Petal Length
- Petal Width

Pada praktikum ini digunakan fitur:

```txt
PetalLengthCm
PetalWidthCm
```

Sumber dataset:

https://huggingface.co/datasets/scikit-learn/iris

File dataset:

```txt
Iris.csv
```

---

## Tahapan Pengerjaan

### 1. Import Library

Mengimpor library yang dibutuhkan untuk pengolahan data, visualisasi, dan machine learning.

```python
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
from sklearn.cluster import KMeans
from sklearn.preprocessing import MinMaxScaler
```

---

### 2. Membaca Dataset

Dataset dibaca menggunakan:

```python
pd.read_csv("Iris.csv")
```

Kemudian dilakukan pengecekan data menggunakan:

```python
head()
info()
```

---

### 3. Preprocessing Data

Pada tahap preprocessing dilakukan:

- Menghapus kolom yang tidak digunakan (`Id`, `Species`)
- Memilih fitur `PetalLengthCm` dan `PetalWidthCm`
- Melakukan normalisasi menggunakan `MinMaxScaler`

Tujuannya agar proses clustering menjadi lebih optimal.

---

### 4. Implementasi K-Means

Model dibuat menggunakan:

```python
KMeans(n_clusters=3)
```

Data kemudian dikelompokkan ke dalam **3 cluster** berdasarkan tingkat kemiripan karakteristik.

---

### 5. Visualisasi Hasil

Hasil clustering divisualisasikan menggunakan scatter plot.

Keterangan visualisasi:

- Warna berbeda → cluster berbeda
- Tanda **X merah** → centroid (pusat cluster)

---

## Hasil Praktikum

Berdasarkan hasil clustering, data berhasil dikelompokkan menjadi **3 cluster** dengan pola yang cukup jelas berdasarkan karakteristik ukuran kelopak bunga (*petal*).

Hasil visualisasi menunjukkan bahwa:

- Cluster pertama berisi data dengan ukuran petal kecil
- Cluster kedua berisi data dengan ukuran petal sedang
- Cluster ketiga berisi data dengan ukuran petal besar

Centroid digunakan sebagai pusat dari masing-masing cluster untuk menentukan kedekatan data.

---

## Struktur Project

```txt
praktikum-kmeans-iris
│── Iris.csv
│── hasil_kmeans_iris.csv
│── iris_kmeans.py
│── README.md
```

---

## Cara Menjalankan Project

### 1. Clone repository

```bash
git clone URL_REPOSITORY
```

### 2. Masuk ke folder project

```bash
cd praktikum-kmeans-iris
```

### 3. Install dependency

```bash
pip install pandas numpy matplotlib scikit-learn
```

### 4. Jalankan program

```bash
python iris_kmeans.py
```

---

## Kesimpulan

Pada praktikum ini algoritma **K-Means Clustering** berhasil diterapkan pada **Iris Dataset** untuk mengelompokkan data berdasarkan kemiripan karakteristik pada fitur `PetalLengthCm` dan `PetalWidthCm`.

Hasil clustering menunjukkan bahwa data dapat dipisahkan menjadi beberapa kelompok yang berbeda, sehingga mempermudah proses analisis pola data berdasarkan ukuran kelopak bunga iris.

---

## Author

**Rifqi Ilhami Fauzi**
