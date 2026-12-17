
import streamlit as st
import pandas as pd
import numpy as np

# ==========================================
# KONFIGURASI HALAMAN
# ==========================================
st.set_page_config(
    page_title="Rekomendasi Skincare",
    page_icon="🧴",
    layout="wide"
)

# ==========================================
# JUDUL APLIKASI
# ==========================================
st.title("🧴 Sistem Rekomendasi Skincare")
st.subheader("Rekomendasi Produk Skincare untuk Kulit Kering")
st.write(
    "Pilih preferensi produk skincare untuk mendapatkan "
    "rekomendasi berdasarkan metode Content-Based Filtering."
)

st.divider()

# ==========================================
# MEMBACA DATASET
# ==========================================
@st.cache_data
def load_data():
    return pd.read_csv("dataset_skic.csv")

try:
    df = load_data()

    # Memfilter produk untuk kulit kering
    data_kering = df[
        df["Untuk Kulit"].astype(str).str.strip() == "Kering"
    ].copy()

    st.success(f"Dataset berhasil dimuat: {len(data_kering)} produk kulit kering.")

except Exception as e:
    st.error(f"Dataset gagal dibaca: {e}")
    st.stop()

# ==========================================
# INPUT PREFERENSI PENGGUNA
# ==========================================
st.header("Preferensi Pengguna")

kolom1, kolom2 = st.columns(2)

with kolom1:
    jenis_produk = st.selectbox(
        "Jenis Produk",
        sorted(data_kering["Jenis Produk"].dropna().unique()),
        index=None,
        placeholder="Pilih jenis produk"
    )

    masalah_kulit = st.selectbox(
        "Masalah Kulit",
        sorted(data_kering["Masalah Kulit"].dropna().unique()),
        index=None,
        placeholder="Pilih masalah kulit"
    )

    bahan_aktif = st.selectbox(
        "Tipe Bahan Aktif",
        sorted(data_kering["Tipe Bahan Aktif"].dropna().unique()),
        index=None,
        placeholder="Pilih bahan aktif"
    )

with kolom2:
    ukuran = st.selectbox(
        "Ukuran Produk",
        sorted(data_kering["Ukuran"].dropna().unique()),
        index=None,
        placeholder="Pilih ukuran"
    )

    tahun = st.selectbox(
        "Tahun Rilis",
        sorted(data_kering["Tahun Rilis"].dropna().unique()),
        index=None,
        placeholder="Pilih tahun"
    )

# ==========================================
# PROSES CONTENT-BASED FILTERING
# ==========================================
if st.button("Cari Rekomendasi", type="primary"):

    if None in [
        jenis_produk,
        masalah_kulit,
        bahan_aktif,
        ukuran,
        tahun
    ]:
        st.warning("Silakan lengkapi semua preferensi terlebih dahulu.")

    else:
        # Membersihkan data kategori
        data_proses = data_kering.copy()

        fitur_kategori = [
            "Jenis Produk",
            "Masalah Kulit",
            "Tipe Bahan Aktif"
        ]

        for kolom in fitur_kategori:
            data_proses[kolom] = (
                data_proses[kolom]
                .astype(str)
                .str.strip()
                .str.replace("\u00a0", " ", regex=False)
            )

        # One-Hot Encoding
        data_ohe = pd.get_dummies(
            data_proses,
            columns=fitur_kategori,
            dtype=int
        )

        # Normalisasi ukuran
        ukuran_angka = pd.to_numeric(
            data_proses["Ukuran"].astype(str).str.extract(r"(\d+)")[0]
        )

        data_ohe["Ukuran_Normalisasi"] = (
            (ukuran_angka - 20) / (100 - 20)
        )

        # Normalisasi tahun rilis
        data_ohe["Tahun_Normalisasi"] = (
            (data_proses["Tahun Rilis"] - 2018) / (2023 - 2018)
        )

        # Menentukan kolom fitur
        kolom_ohe = [
            kolom for kolom in data_ohe.columns
            if kolom.startswith((
                "Jenis Produk_",
                "Masalah Kulit_",
                "Tipe Bahan Aktif_"
            ))
        ]

        kolom_fitur = kolom_ohe + [
            "Ukuran_Normalisasi",
            "Tahun_Normalisasi"
        ]

        # Membentuk matriks produk
        matriks_produk = data_ohe[
            kolom_fitur
        ].to_numpy(dtype=float)

        # Membentuk vektor preferensi pengguna
        vektor_preferensi = []

        for kolom in kolom_fitur:
            if kolom.startswith("Jenis Produk_"):
                kategori = kolom.replace("Jenis Produk_", "")
                nilai = int(kategori == jenis_produk)

            elif kolom.startswith("Masalah Kulit_"):
                kategori = kolom.replace("Masalah Kulit_", "")
                nilai = int(kategori == masalah_kulit)

            elif kolom.startswith("Tipe Bahan Aktif_"):
                kategori = kolom.replace("Tipe Bahan Aktif_", "")
                nilai = int(kategori == bahan_aktif)

            elif kolom == "Ukuran_Normalisasi":
                ukuran_pilihan = float(
                    pd.Series([ukuran]).str.extract(r"(\d+)")[0].iloc[0]
                )
                nilai = (ukuran_pilihan - 20) / (100 - 20)

            else:
                nilai = (float(tahun) - 2018) / (2023 - 2018)

            vektor_preferensi.append(nilai)

        vektor_preferensi = np.array(
            vektor_preferensi,
            dtype=float
        )

        # Menghitung Dot Product
        dot_product = matriks_produk @ vektor_preferensi

        # Menghitung Norm Item dan Norm Preferensi
        norm_item = np.linalg.norm(matriks_produk, axis=1)
        norm_preferensi = np.linalg.norm(vektor_preferensi)

        # Menghitung Cosine Similarity
        cosine_similarity = np.divide(
            dot_product,
            norm_item * norm_preferensi,
            out=np.zeros_like(dot_product),
            where=(norm_item * norm_preferensi) != 0
        )

        # Menyusun hasil rekomendasi
        hasil = pd.DataFrame({
            "ID": data_kering["ID"].values,
            "Brand": data_kering["Brand"].values,
            "Produk": data_kering["Produk"].values,
            "Jenis Produk": data_kering["Jenis Produk"].values,
            "Ukuran": data_kering["Ukuran"].values,
            "Cosine Similarity": cosine_similarity
        })

        # Mengurutkan hasil berdasarkan kemiripan tertinggi
        hasil = hasil.sort_values(
            by=["Cosine Similarity", "ID"],
            ascending=[False, True]
        ).reset_index(drop=True)

        hasil.insert(0, "Ranking", range(1, len(hasil) + 1))

        # ==========================================
        # MENAMPILKAN HASIL REKOMENDASI
        # ==========================================
        st.divider()
        st.header("Hasil Rekomendasi Produk")

        st.write("Berikut 10 produk dengan nilai kemiripan tertinggi.")

        hasil_top10 = hasil.head(10).copy()

        hasil_top10["Cosine Similarity"] = (
            hasil_top10["Cosine Similarity"].round(4)
        )

        st.dataframe(
            hasil_top10,
            use_container_width=True,
            hide_index=True
        )

        # Mengunduh hasil rekomendasi
        csv = hasil_top10.to_csv(index=False).encode("utf-8")

        st.download_button(
            label="Unduh Hasil Rekomendasi",
            data=csv,
            file_name="hasil_rekomendasi_skincare.csv",
            mime="text/csv"
        )
