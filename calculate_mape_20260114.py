
import pandas as pd
import numpy as np
import yfinance as yf
from datetime import datetime
import warnings
warnings.filterwarnings('ignore')

from sklearn.preprocessing import RobustScaler
from sklearn.metrics import mean_absolute_percentage_error, r2_score, mean_absolute_error, mean_squared_error
from xgboost import XGBRegressor

# Untuk kompatibilitas Windows
import sys
if sys.platform == 'win32':
    import multiprocessing
    multiprocessing.freeze_support()

print("=" * 80)
print("PERHITUNGAN MAPE SAMPAI 2026-01-14")
print("=" * 80)

# ============= LOAD DATA =============
print("\n[1/6] Memuat data RTX dari Yahoo Finance...")
freeze_date = datetime(2026, 1, 14).date()
# Make end_date inclusive for Yahoo download (yfinance `end` is exclusive)
end_date = pd.to_datetime(freeze_date) + pd.Timedelta(days=1)

df = yf.download("RTX", start="1962-01-01", end=end_date, progress=False)
if isinstance(df.columns, pd.MultiIndex):
    df.columns = df.columns.get_level_values(0)
df = df.ffill().bfill()

print(f"   ✓ Data berhasil dimuat: {len(df):,} hari")
print(f"   ✓ Periode: {df.index[0].date()} hingga {df.index[-1].date()}")
print(f"   ✓ Kolom: {list(df.columns)}")

# ============= FEATURE ENGINEERING =============
print("\n[2/6] Feature Engineering (43 indikator teknikal)...")

df_feat = df.copy()

# Critical fix: prevent division by zero
df_feat['Close'] = df_feat['Close'].replace(0, np.nan)
df_feat['Volume'] = df_feat['Volume'].replace(0, 1)

# Moving Averages
for period in [5, 10, 20]:
    df_feat[f'SMA_{period}'] = df_feat['Close'].rolling(period).mean()
    df_feat[f'EMA_{period}'] = df_feat['Close'].ewm(span=period, adjust=False).mean()

df_feat['Price_SMA_5'] = df_feat['Close'] / (df_feat['SMA_5'] + 1e-10)
df_feat['Price_SMA_10'] = df_feat['Close'] / (df_feat['SMA_10'] + 1e-10)
df_feat['Price_SMA_20'] = df_feat['Close'] / (df_feat['SMA_20'] + 1e-10)
df_feat['Price_EMA_20'] = df_feat['Close'] / (df_feat['EMA_20'] + 1e-10)

# MACD
ema12 = df_feat['Close'].ewm(span=12, adjust=False).mean()
ema26 = df_feat['Close'].ewm(span=26, adjust=False).mean()
df_feat['MACD'] = ema12 - ema26
df_feat['MACD_Signal'] = df_feat['MACD'].ewm(span=9, adjust=False).mean()
df_feat['MACD_Histogram'] = df_feat['MACD'] - df_feat['MACD_Signal']
df_feat['MACD_EMA_5'] = df_feat['MACD'].ewm(span=5, adjust=False).mean()

# RSI
delta = df_feat['Close'].diff()
gain = (delta.where(delta > 0, 0)).rolling(14).mean()
loss = (-delta.where(delta < 0, 0)).rolling(14).mean()
rs = gain / (loss + 1e-10)
df_feat['RSI'] = 100 - (100 / (1 + rs))
df_feat['RSI_EMA_14'] = df_feat['RSI'].ewm(span=14, adjust=False).mean()

# Bollinger Bands
sma20 = df_feat['Close'].rolling(20).mean()
std20 = df_feat['Close'].rolling(20).std()
df_feat['BB_Upper_20'] = sma20 + (2 * std20)
df_feat['BB_Lower_20'] = sma20 - (2 * std20)
df_feat['BB_Middle_20'] = sma20
df_feat['BB_Width_20'] = df_feat['BB_Upper_20'] - df_feat['BB_Lower_20']
df_feat['BB_Position_20'] = (df_feat['Close'] - df_feat['BB_Lower_20']) / (df_feat['BB_Width_20'] + 1e-10)
df_feat['BB_Distance_20'] = (df_feat['Close'] - df_feat['BB_Middle_20']) / (sma20 + 1e-10)

# Stochastic Oscillator
low_14 = df_feat['Low'].rolling(14).min()
high_14 = df_feat['High'].rolling(14).max()
df_feat['Stochastic_K'] = 100 * (df_feat['Close'] - low_14) / (high_14 - low_14 + 1e-10)
df_feat['Stochastic_D'] = df_feat['Stochastic_K'].rolling(3).mean()

# ATR
high_low = df_feat['High'] - df_feat['Low']
high_close = np.abs(df_feat['High'] - df_feat['Close'].shift())
low_close = np.abs(df_feat['Low'] - df_feat['Close'].shift())
tr = pd.concat([high_low, high_close, low_close], axis=1).max(axis=1)
df_feat['ATR'] = tr.rolling(14).mean()
df_feat['ATR_Percent'] = df_feat['ATR'] / (df_feat['Close'] + 1e-10)

# Volume
df_feat['Volume_SMA_20'] = df_feat['Volume'].rolling(20).mean()
df_feat['Volume_Ratio'] = df_feat['Volume'] / (df_feat['Volume_SMA_20'] + 1e-10)
df_feat['Volume_Change'] = df_feat['Volume'].pct_change()
df_feat['Price_Volume'] = df_feat['Close'] * df_feat['Volume']

# Price Dynamics
df_feat['Price_Change'] = df_feat['Close'].pct_change()
df_feat['Price_Change_5'] = df_feat['Close'].pct_change(5)
df_feat['High_Low_Pct'] = (df_feat['High'] - df_feat['Low']) / (df_feat['Close'] + 1e-10)

# Lag Features
df_feat['Close_Lag_1'] = df_feat['Close'].shift(1)
df_feat['Volume_Lag_1'] = df_feat['Volume'].shift(1)
df_feat['Price_Change_Lag_1'] = df_feat['Price_Change'].shift(1)

# Clean infinity
df_feat = df_feat.replace([np.inf, -np.inf], np.nan)
df_feat = df_feat.ffill().bfill()

# Time Features
df_feat['Day_of_Week'] = df_feat.index.dayofweek
df_feat['Month'] = df_feat.index.month
df_feat['Is_Month_End'] = (df_feat.index.day >= 25).astype(int)
df_feat['Is_Month_Start'] = (df_feat.index.day <= 5).astype(int)

# Additional Features
df_feat['Return_1d'] = df_feat['Close'].pct_change()
df_feat['Volatility_5d'] = df_feat['Return_1d'].rolling(5).std()
df_feat['Volatility_20d'] = df_feat['Return_1d'].rolling(20).std()
df_feat['Volume_Change'] = df_feat['Volume'].pct_change()

df_feat = df_feat.replace([np.inf, -np.inf], np.nan)
df_feat = df_feat.ffill().bfill()

print(f"   ✓ Fitur berhasil dihitung: {df_feat.shape[1]} kolom")

# ============= PREPARE TARGET =============
print("\n[3/6] Persiapan target variable...")

df_feat['Target_PctChange'] = df_feat['Close'].pct_change(1).shift(-1)
df_feat['Target_Harga'] = df_feat['Close'].shift(-1)
df_feat['Current_Harga'] = df_feat['Close']

df_feat = df_feat.dropna()

print(f"   ✓ Data setelah dropna: {len(df_feat):,} baris")

# Validasi
if len(df_feat) < 30:
    print(f"   ✗ ERROR: Data terlalu sedikit ({len(df_feat)} baris)")
    sys.exit(1)

# ============= PREPARE FEATURES =============
print("\n[4/6] Persiapan fitur untuk model...")

exclude_cols = ['Open', 'High', 'Low', 'Close', 'Volume', 'Adj Close',
                'Target_PctChange', 'Target_Harga', 'Current_Harga']
feature_cols = [col for col in df_feat.columns if col not in exclude_cols]

X = df_feat[feature_cols]
y_pct = df_feat['Target_PctChange'].values
y_price = df_feat['Target_Harga'].values
current_prices = df_feat['Current_Harga'].values

# Split data
split_idx = int(len(X) * 0.85)
X_train, X_test = X.iloc[:split_idx].copy(), X.iloc[split_idx:].copy()
y_train_pct, y_test_pct = y_pct[:split_idx], y_pct[split_idx:]
y_train_price, y_test_price = y_price[:split_idx], y_price[split_idx:]
test_current_prices = current_prices[split_idx:split_idx+len(X_test)]
test_actual_prices = y_price[split_idx:split_idx+len(X_test)]

print(f"   ✓ Train size: {len(X_train):,} ({split_idx:,} baris)")
print(f"   ✓ Test size: {len(X_test):,} ({len(X_test):,} baris)")
print(f"   ✓ Jumlah fitur: {len(feature_cols)}")

# Data validation
X_train = X_train.replace([np.inf, -np.inf], np.nan)
X_test = X_test.replace([np.inf, -np.inf], np.nan)

X_train = X_train.fillna(X_train.median())
X_test = X_test.fillna(X_train.median())

# Clip extreme values
for col in X_train.columns:
    mean_val = X_train[col].mean()
    std_val = X_train[col].std()
    if std_val > 0:
        X_train[col] = X_train[col].clip(mean_val - 10*std_val, mean_val + 10*std_val)
        X_test[col] = X_test[col].clip(mean_val - 10*std_val, mean_val + 10*std_val)

# Scale
scaler = RobustScaler()
X_train_scaled = scaler.fit_transform(X_train)
X_test_scaled = scaler.transform(X_test)

print(f"   ✓ Scaling selesai (RobustScaler)")

# ============= TRAIN MODEL =============
print("\n[5/6] Melatih model XGBoost...")

model = XGBRegressor(
    objective='reg:squarederror',
    n_estimators=500,
    max_depth=7,
    learning_rate=0.08,
    min_child_weight=10,
    gamma=0.0,
    subsample=0.8,
    colsample_bytree=0.8,
    reg_alpha=0.0,
    reg_lambda=1.0,
    tree_method='hist',
    n_jobs=1,
    importance_type='gain',
    random_state=42,
    verbosity=0
)

model.fit(X_train_scaled, y_train_pct)
print("   ✓ Model berhasil dilatih")

# ============= EVALUATE MODEL =============
print("\n[6/6] Evaluasi model...")

y_pred_pct = model.predict(X_test_scaled)
y_pred_price = test_current_prices * (1 + y_pred_pct)

mape_price = mean_absolute_percentage_error(test_actual_prices, y_pred_price) * 100
r2_price = r2_score(test_actual_prices, y_pred_price)
mae_price = mean_absolute_error(test_actual_prices, y_pred_price)
rmse_price = np.sqrt(mean_squared_error(test_actual_prices, y_pred_price))
directional_acc = np.mean(np.sign(y_test_pct) == np.sign(y_pred_pct)) * 100

print("   ✓ Model dievaluasi")

# ============= DISPLAY RESULTS =============
print("\n" + "=" * 80)
print("HASIL EVALUASI MODEL")
print("=" * 80)

print(f"\n📊 METRIK PERFORMA:")
print(f"   MAPE (Mean Absolute Percentage Error): {mape_price:8.4f}%")
print(f"   R² Score                             : {r2_price:8.6f}")
print(f"   MAE (Mean Absolute Error)            : ${mae_price:8.2f}")
print(f"   RMSE (Root Mean Squared Error)       : ${rmse_price:8.2f}")
print(f"   Directional Accuracy                 : {directional_acc:8.2f}%")

print(f"\n📈 DATA INFORMATION:")
print(f"   Freeze Date                          : {freeze_date}")
print(f"   Total Data Used                      : {len(df_feat):,} hari")
print(f"   Training Data                        : {len(X_train):,} hari ({split_idx:,} baris)")
print(f"   Testing Data                         : {len(X_test):,} hari")
print(f"   Date Range                           : {df.index[0].date()} to {df.index[-1].date()}")

print(f"\n🔧 MODEL CONFIGURATION:")
print(f"   Algorithm                            : XGBoost Regressor")
print(f"   Number of Features                   : {len(feature_cols)}")
print(f"   n_estimators                         : 500")
print(f"   max_depth                            : 7")
print(f"   learning_rate                        : 0.08")
print(f"   subsample                            : 0.8")
print(f"   colsample_bytree                     : 0.8")

print(f"\n📋 TOP 10 MOST IMPORTANT FEATURES:")
importance_dict = dict(zip(feature_cols, model.feature_importances_))
sorted_importance = sorted(importance_dict.items(), key=lambda x: x[1], reverse=True)

for i, (feat, score) in enumerate(sorted_importance[:10], 1):
    print(f"   {i:2d}. {feat:30s}: {score:8.6f}")

print("\n" + "=" * 80)

# ============= SAVE RESULTS =============
print("\n💾 Menyimpan hasil ke file...")

results = {
    'freeze_date': str(freeze_date),
    'mape': mape_price,
    'r2': r2_price,
    'mae': mae_price,
    'rmse': rmse_price,
    'directional_acc': directional_acc,
    'total_data': len(df_feat),
    'train_size': len(X_train),
    'test_size': len(X_test),
    'num_features': len(feature_cols),
    'top_10_features': sorted_importance[:10]
}

results_df = pd.DataFrame({
    'Metric': ['MAPE (%)', 'R² Score', 'MAE ($)', 'RMSE ($)', 'Directional Accuracy (%)', 
               'Total Data', 'Train Size', 'Test Size', 'Number of Features'],
    'Value': [
        f"{mape_price:.4f}",
        f"{r2_price:.6f}",
        f"{mae_price:.2f}",
        f"{rmse_price:.2f}",
        f"{directional_acc:.2f}",
        f"{len(df_feat):,}",
        f"{len(X_train):,}",
        f"{len(X_test):,}",
        f"{len(feature_cols)}"
    ]
})

output_file = f"MAPE_HASIL_20260114.csv"
results_df.to_csv(output_file, index=False)
print(f"   ✓ Hasil tersimpan di: {output_file}")

print("\n✅ SELESAI\n")
