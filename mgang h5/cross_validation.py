import pandas as pd
from sklearn.linear_model import LinearRegression
from sklearn.tree import DecisionTreeRegressor
from sklearn.metrics import mean_absolute_error, mean_squared_error, r2_score
from sklearn.model_selection import train_test_split

# 1. Membaca data
df = pd.read_csv('data_penjualan_swalayan.csv')

# 2. Fitur dan target
X = df[['jumlah', 'harga_satuan']]
y = df['total_harga']

# 3. Split data (80% train, 20% test)
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

# =====================================================
# LINEAR REGRESSION
# =====================================================
lr_model = LinearRegression()
lr_model.fit(X_train, y_train)
lr_pred = lr_model.predict(X_test)

# Evaluasi Linear Regression
lr_mae = mean_absolute_error(y_test, lr_pred)
lr_mse = mean_squared_error(y_test, lr_pred)
lr_r2  = r2_score(y_test, lr_pred)

print("\n===== LINEAR REGRESSION =====")
print("MAE :", lr_mae)
print("MSE :", lr_mse)
print("R2  :", lr_r2)

# =====================================================
# DECISION TREE REGRESSION
# =====================================================
dt_model = DecisionTreeRegressor(random_state=42)
dt_model.fit(X_train, y_train)
dt_pred = dt_model.predict(X_test)

# Evaluasi Decision Tree
dt_mae = mean_absolute_error(y_test, dt_pred)
dt_mse = mean_squared_error(y_test, dt_pred)
dt_r2  = r2_score(y_test, dt_pred)

print("\n===== DECISION TREE REGRESSION =====")
print("MAE :", dt_mae)
print("MSE :", dt_mse)
print("R2  :", dt_r2)

# =====================================================
# SIMPAN HASIL PREDIKSI KE CSV
# =====================================================
hasil_df = X_test.copy()
hasil_df["total_aktual"] = y_test.values
hasil_df["prediksi_linear_regression"] = lr_pred
hasil_df["prediksi_decision_tree"] = dt_pred

# bulatkan angka
hasil_df["prediksi_linear_regression"] = hasil_df["prediksi_linear_regression"].round(2)
hasil_df["prediksi_decision_tree"] = hasil_df["prediksi_decision_tree"].round(2)

hasil_df.to_csv("hasil_prediksi_penjualan_regression.csv", index=False)
print('\nFile "hasil_prediksi_penjualan_regression.csv" berhasil dibuat')
