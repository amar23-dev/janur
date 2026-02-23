import pandas as pd
from sklearn.cluster import KMeans
from sklearn.preprocessing import StandardScaler

df = pd.read_csv("data_penjualan_swalayan.csv")

# Mengelompokkan data berdasarkan nama produk dan menghitung total jumlah serta total penjualan
produk_summary = (
    df.groupby("nama_produk")
    .agg(
        total_jumlah=("jumlah", "sum"),
        total_penjualan=("total_harga", "sum")
    )
    .reset_index()
)

X = produk_summary[["total_jumlah", "total_penjualan"]]

scaler = StandardScaler()
X_scaled = scaler.fit_transform(X)

# Melakukan clustering dengan KMeans
kmeans = KMeans(n_clusters=3, random_state=42)
kmeans.fit(X_scaled)


produk_summary["cluster_awal"] = kmeans.labels_

# Menghitung rata-rata total_penjualan untuk setiap cluster
rata_cluster = (
    produk_summary.groupby("cluster_awal")["total_penjualan"]
    .mean()
    .reset_index()
    .sort_values("total_penjualan", ascending=False)
    .reset_index(drop=True)
)
# Pemetaan ulang label cluster berdasarkan rata-rata total_penjualan
mapping_cluster = {
    rata_cluster.loc[0, "cluster_awal"]: 0,
    rata_cluster.loc[1, "cluster_awal"]: 1,
    rata_cluster.loc[2, "cluster_awal"]: 2,
}
produk_summary["cluster"] = produk_summary["cluster_awal"].map(mapping_cluster)
# Hapus kolom cluster_awal setelah pemetaan ulang
produk_summary = produk_summary.drop(columns=["cluster_awal"])
produk_summary = produk_summary.sort_values("cluster").reset_index(drop=True)

print(produk_summary)
#simpan hasil clustering ke file CSV
produk_summary.to_csv("hasil_clustering_produk_kmeans.csv", index=False)
