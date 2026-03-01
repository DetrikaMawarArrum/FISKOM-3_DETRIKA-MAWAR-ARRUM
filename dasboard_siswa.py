%%writefile app.py
import streamlit as st
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

# ==========================
# SIMULASI DATA
# ==========================
np.random.seed(42)

jumlah_siswa = 50
jumlah_soal = 20

# Data jawaban (0 = salah, 1 = benar)
data = np.random.randint(0, 2, size=(jumlah_siswa, jumlah_soal))

# Buat DataFrame
columns = [f"Soal_{i+1}" for i in range(jumlah_soal)]
df = pd.DataFrame(data, columns=columns)

# Tambahkan nama siswa
df.insert(0, "Nama", [f"Siswa_{i+1}" for i in range(jumlah_siswa)])

# Hitung skor total
df["Total_Benar"] = df.iloc[:, 1:jumlah_soal+1].sum(axis=1)
df["Nilai"] = df["Total_Benar"] * 5  # karena 20 soal × 5 = 100

# ==========================
# DASHBOARD STREAMLIT
# ==========================
st.title("📊 Dashboard Hasil Ujian 50 Siswa (20 Soal)")

st.subheader("📋 Data Responden")
st.dataframe(df)

# ==========================
# STATISTIK UMUM
# ==========================
st.subheader("📈 Statistik Nilai")

rata_rata = df["Nilai"].mean()
nilai_tertinggi = df["Nilai"].max()
nilai_terendah = df["Nilai"].min()

col1, col2, col3 = st.columns(3)
col1.metric("Rata-rata", round(rata_rata, 2))
col2.metric("Nilai Tertinggi", nilai_tertinggi)
col3.metric("Nilai Terendah", nilai_terendah)

# ==========================
# DISTRIBUSI NILAI
# ==========================
st.subheader("📊 Distribusi Nilai")

fig1, ax1 = plt.subplots()
ax1.hist(df["Nilai"], bins=10)
ax1.set_xlabel("Nilai")
ax1.set_ylabel("Jumlah Siswa")
st.pyplot(fig1)

# ==========================
# ANALISIS PER SOAL
# ==========================
st.subheader("📚 Analisis Per Soal")

persentase_benar = df.iloc[:, 1:jumlah_soal+1].mean() * 100

fig2, ax2 = plt.subplots(figsize=(10,5))
ax2.bar(columns, persentase_benar)
ax2.set_xticklabels(columns, rotation=45)
ax2.set_ylabel("Persentase Benar (%)")
st.pyplot(fig2)

st.write("### 📌 Persentase Jawaban Benar per Soal")
st.dataframe(persentase_benar)