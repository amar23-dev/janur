import pandas as pd
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_absolute_error, mean_squared_error, r2_score
from sklearn.model_selection import train_test_split

# 1. Membaca data
df = pd.read_csv('data_penjualan_swalayan.csv')

X = df[['jumlah', 'harga_satuan']]
y = df['total_harga']

# 3. Membagi Data Menjadi Data Latih dan Data Uji (80% Train, 20% Test)
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

# 4. Melatih Model Machine Learning Regression
model = LinearRegression()
model.fit(X_train, y_train)

# 5. Melakukan Prediksi Total Penjualan
y_pred = model.predict(X_test)

# 6. Evaluasi Performa Model
mae = mean_absolute_error(y_test, y_pred)
mse = mean_squared_error(y_test, y_pred)
r2 = r2_score(y_test, y_pred)

# 7. Menampilkan Hasil di Terminal Sesuai Format
print("EVALUASI MODEL MACHINE LEARNING REGRESSION")
print("MAE :",mae)
print("MSE :",mse)
print("R2:",r2)

# 8. Menyimpan Hasil Prediksi
hasil_df = X_test.copy()
hasil_df["actual"]= y_test.values
hasil_df["predict"]= y_pred


hasil_df.to_csv("hasil_prediksi_penjualan_regression.csv", index=False)
print('File"hasil_prediksi_penjualan_regression.csv" berhasil dibuat')