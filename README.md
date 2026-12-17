# Sistem Rekomendasi Produk Skincare untuk Kulit Kering

Aplikasi berbasis **Streamlit** untuk merekomendasikan produk skincare yang ditujukan khusus untuk kulit kering. Sistem menggunakan **Content-Based Filtering** dengan **Cosine Similarity** berdasarkan preferensi jenis produk, masalah kulit, bahan aktif, ukuran produk, dan tahun rilis.

Repository ini juga memuat notebook Google Colaboratory yang mendokumentasikan proses analisis dan implementasi metode rekomendasi secara bertahap.

## Fitur Utama

- Pemilihan preferensi jenis produk, masalah kulit, bahan aktif, ukuran, dan tahun rilis.
- Penyaringan otomatis produk dengan kategori kulit **Kering**.
- Konversi fitur kategori menggunakan **One-Hot Encoding**.
- Normalisasi ukuran dan tahun rilis.
- Perhitungan kemiripan menggunakan **Cosine Similarity**.
- Menampilkan 10 produk paling relevan beserta nilai kemiripannya.
- Mengunduh hasil rekomendasi dalam format CSV.

## Dataset

Dataset yang digunakan adalah `dataset_skic.csv`.

| Informasi | Detail |
|---|---|
| Jumlah data | 185 produk |
| Jumlah kolom | 9 kolom |
| Produk kulit kering | 38 produk |
| Rentang tahun rilis | 2018-2023 |
| Ukuran produk | 20 ml, 30 ml, 50 ml, dan 100 ml |

Kolom dataset:

- `ID`
- `Brand`
- `Produk`
- `Jenis Produk`
- `Untuk Kulit`
- `Masalah Kulit`
- `Ukuran`
- `Tipe Bahan Aktif`
- `Tahun Rilis`

Fitur yang digunakan dalam proses rekomendasi adalah `Jenis Produk`, `Masalah Kulit`, `Tipe Bahan Aktif`, `Ukuran`, dan `Tahun Rilis`.

## Metode Content-Based Filtering

Content-Based Filtering mencari produk yang memiliki karakteristik paling mirip dengan preferensi pengguna. Alur pemrosesannya adalah:

1. Memfilter dataset hingga hanya tersisa produk untuk kulit kering.
2. Mengubah fitur kategori menjadi representasi numerik dengan One-Hot Encoding.
3. Menormalisasi ukuran ke rentang `(20-100)`.
4. Menormalisasi tahun rilis ke rentang `(2018-2023)`.
5. Membentuk matriks fitur produk dan vektor preferensi pengguna.
6. Menghitung kemiripan antara preferensi dan setiap produk menggunakan Cosine Similarity.
7. Mengurutkan produk berdasarkan nilai kemiripan tertinggi.

Cosine Similarity dihitung dengan rumus:

\[
\text{Cosine Similarity}(A,B)=
\frac{A \cdot B}{\lVert A \rVert \lVert B \rVert}
\]

Nilai mendekati `1` menunjukkan bahwa produk memiliki karakteristik yang semakin mirip dengan preferensi pengguna.

## Teknologi

- Python
- Streamlit
- Pandas
- NumPy

## Struktur Project

```text
rekomendasi_skincare/
├── app.py
├── dataset_skic.csv
├── Penerapan_Metode_Content_Based_Filtering_pada_Sistem_Rekomendasi_Produk_Skincare_untuk_Kulit_Kering_.ipynb
└── README.md
```

## Cara Menjalankan Aplikasi

### 1. Clone repository

```bash
git clone <URL_REPOSITORY>
cd rekomendasi_skincare
```

### 2. Buat dan aktifkan virtual environment

Windows:

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
```

### 3. Instalasi dependency

```bash
pip install streamlit pandas numpy
```

### 4. Jalankan aplikasi

Pastikan terminal berada pada folder project, kemudian jalankan:

```bash
streamlit run app.py
```

Buka alamat lokal yang ditampilkan oleh Streamlit, biasanya:

```text
http://localhost:8501
```

## Cara Menggunakan

1. Pilih **Jenis Produk**.
2. Pilih **Masalah Kulit** yang ingin ditangani.
3. Pilih **Tipe Bahan Aktif**.
4. Pilih **Ukuran Produk**.
5. Pilih **Tahun Rilis**.
6. Tekan tombol **Cari Rekomendasi**.
7. Lihat 10 produk teratas pada tabel hasil.
8. Gunakan tombol **Unduh Hasil Rekomendasi** untuk menyimpan hasil sebagai CSV.

## Notebook

File `Penerapan_Metode_Content_Based_Filtering_pada_Sistem_Rekomendasi_Produk_Skincare_untuk_Kulit_Kering_.ipynb` berisi dokumentasi eksperimen metode, mulai dari:

- Import dan pembacaan dataset
- Pemeriksaan ukuran dataset
- Penyaringan produk untuk kulit kering
- One-Hot Encoding
- Normalisasi fitur numerik
- Pembentukan vektor preferensi
- Perhitungan dot product dan Cosine Similarity
- Pengurutan dan pengambilan 10 rekomendasi teratas

Notebook dapat dijalankan melalui Google Colab atau Jupyter Notebook.