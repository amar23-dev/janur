import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# 1. Memuat data penjualan
df = pd.read_csv('data_penjualan_swalayan.csv')

# 2. Menampilkan ringkasan statistik data
print("Info Data:")
print(df.info())
print("\nRingkasan Statistik:")
print(df.describe())

# Setup figure for visualizations
plt.figure(figsize=(15, 10))

# 3 & Visualisasi 1: Histogram jumlah
plt.subplot(2, 2, 1)
sns.histplot(df['jumlah'], bins=20, kde=True, color='skyblue')
plt.title('Distribusi Jumlah Penjualan')
plt.xlabel('Jumlah')
plt.ylabel('Frekuensi')

# 4 & Visualisasi 2: Histogram harga satuan
plt.subplot(2, 2, 2)
sns.histplot(df['harga_satuan'], bins=20, kde=True, color='salmon')
plt.title('Distribusi Harga Satuan')
plt.xlabel('Harga Satuan')
plt.ylabel('Frekuensi')

# Visualisasi 3: Scatter plot jumlah vs total penjualan
plt.subplot(2, 2, 3)
sns.scatterplot(x='jumlah', y='total_harga', data=df, color='green')
plt.title('Hubungan Jumlah vs Total Penjualan')
plt.xlabel('Jumlah')
plt.ylabel('Total Harga')

# Visualisasi 4: Bar chart produk terlaris
plt.subplot(2, 2, 4)
produk_terlaris = df.groupby('nama_produk')['jumlah'].sum().sort_values(ascending=False)
sns.barplot(x=produk_terlaris.values, y=produk_terlaris.index, palette='viridis')
plt.title('Produk Terlaris berdasarkan Jumlah Terjual')
plt.xlabel('Total Jumlah Terjual')
plt.ylabel('Nama Produk')

plt.tight_layout()
plt.savefig('visualisasi_penjualan.png')
plt.close()

# Identifikasi produk terlaris
print("\nProduk Terlaris:")
print(produk_terlaris.head())

import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# 1. Memuat data penjualan
df = pd.read_csv('data_penjualan_swalayan.csv')

# 2. Menampilkan ringkasan statistik data
print("Info Data:")
print(df.info())
print("\nRingkasan Statistik:")
print(df.describe())

# Mengatur ukuran kanvas untuk visualisasi
plt.figure(figsize=(15, 10))

# 3 & Visualisasi 1: Histogram jumlah
plt.subplot(2, 2, 1)
sns.histplot(df['jumlah'], bins=20, kde=True, color='skyblue')
plt.title('Distribusi Jumlah Penjualan')
plt.xlabel('Jumlah')
plt.ylabel('Frekuensi')

# 4 & Visualisasi 2: Histogram harga satuan
plt.subplot(2, 2, 2)
sns.histplot(df['harga_satuan'], bins=20, kde=True, color='salmon')
plt.title('Distribusi Harga Satuan')
plt.xlabel('Harga Satuan')
plt.ylabel('Frekuensi')

# Visualisasi 3: Scatter plot jumlah vs total penjualan
plt.subplot(2, 2, 3)
sns.scatterplot(x='jumlah', y='total_harga', data=df, color='green')
plt.title('Hubungan Jumlah vs Total Penjualan')
plt.xlabel('Jumlah')
plt.ylabel('Total Harga')

# Visualisasi 4: Bar chart produk terlaris
plt.subplot(2, 2, 4)
produk_terlaris = df.groupby('nama_produk')['jumlah'].sum().sort_values(ascending=False)
sns.barplot(x=produk_terlaris.values, y=produk_terlaris.index, palette='viridis')
plt.title('Produk Terlaris berdasarkan Jumlah Terjual')
plt.xlabel('Total Jumlah Terjual')
plt.ylabel('Nama Produk')

# Menyesuaikan tata letak agar rapi dan menyimpan gambar
plt.tight_layout()
plt.savefig('visualisasi_penjualan.png')
plt.show()

# Identifikasi produk terlaris
print("\nProduk Terlaris:")
print(produk_terlaris.head())