"""
Extract Experiment Results from Dashboard Logic
Menggunakan EXACT approach yang sama dengan dashboard_app_advanced.py
"""

import yfinance as yf
import pandas as pd
import numpy as np
from datetime import datetime
from sklearn.preprocessing import RobustScaler
from sklearn.metrics import mean_absolute_percentage_error, r2_score, mean_absolute_error, mean_squared_error
from xgboost import XGBRegressor
import warnings
warnings.filterwarnings('ignore')

print("=" * 80)
print("HASIL EKSPERIMEN RTX STOCK PREDICTION")
print("Dashboard Approach (Percentage Change)")
print("=" * 80)
print()

experiment_date = datetime.now()
print(f"📅 Tanggal Eksperimen: {experiment_date.strftime('%d %B %Y, %H:%M:%S')}")
print()

# ============================================================================
# LOAD DATA (EXACT sama dengan dashboard)
# ============================================================================
print("📊 MENGUNDUH DATA...")
print("-" * 80)

ticker = "RTX"
start_date = "1962-04-02"
df = yf.download(ticker, start=start_date, progress=False)

# Flatten multi-index columns if exists
if isinstance(df.columns, pd.MultiIndex):
    df.columns = df.columns.get_level_values(0)

print(f"✓ Data berhasil diunduh")
print(f"  - Ticker: {ticker}")
print(f"  - Tanggal mulai: {df.index[0].strftime('%d %B %Y')}")
print(f"  - Tanggal akhir: {df.index[-1].strftime('%d %B %Y')}")
print(f"  - Total record awal: {len(df):,} baris")
print()

# ============================================================================
# FEATURE ENGINEERING (EXACT sama dengan dashboard)
# ============================================================================
print("🔧 REKAYASA FITUR...")
print("-" * 80)

# Technical Indicators
df['SMA_5'] = df['Close'].rolling(window=5).mean()
df['SMA_10'] = df['Close'].rolling(window=10).mean()
df['SMA_20'] = df['Close'].rolling(window=20).mean()
df['EMA_5'] = df['Close'].ewm(span=5, adjust=False).mean()
df['EMA_10'] = df['Close'].ewm(span=10, adjust=False).mean()
df['EMA_20'] = df['Close'].ewm(span=20, adjust=False).mean()

# MACD
ema12 = df['Close'].ewm(span=12, adjust=False).mean()
ema26 = df['Close'].ewm(span=26, adjust=False).mean()
df['MACD'] = ema12 - ema26
df['MACD_Signal'] = df['MACD'].ewm(span=9, adjust=False).mean()
df['MACD_Hist'] = df['MACD'] - df['MACD_Signal']

# RSI
delta = df['Close'].diff()
gain = (delta.where(delta > 0, 0)).rolling(window=14).mean()
loss = (-delta.where(delta < 0, 0)).rolling(window=14).mean()
rs = gain / loss
df['RSI'] = 100 - (100 / (1 + rs))

# Bollinger Bands
sma20 = df['Close'].rolling(20).mean()
std20 = df['Close'].rolling(20).std()
df['BB_Upper'] = sma20 + (2 * std20)
df['BB_Lower'] = sma20 - (2 * std20)
df['BB_Width'] = (df['BB_Upper'] - df['BB_Lower']) / sma20
df['BB_Position'] = (df['Close'] - df['BB_Lower']) / (df['BB_Upper'] - df['BB_Lower'] + 1e-10)

# Stochastic Oscillator
low_14 = df['Low'].rolling(window=14).min()
high_14 = df['High'].rolling(window=14).max()
df['Stoch_K'] = 100 * ((df['Close'] - low_14) / (high_14 - low_14))
df['Stoch_D'] = df['Stoch_K'].rolling(window=3).mean()

# ATR
high_low = df['High'] - df['Low']
high_close = np.abs(df['High'] - df['Close'].shift())
low_close = np.abs(df['Low'] - df['Close'].shift())
ranges = pd.concat([high_low, high_close, low_close], axis=1)
true_range = np.max(ranges, axis=1)
df['ATR'] = true_range.rolling(14).mean()

# Volume indicators
df['Volume_MA_10'] = df['Volume'].rolling(window=10).mean()
df['Volume_Ratio'] = df['Volume'] / df['Volume_MA_10']

# Price changes
df['Price_Change'] = df['Close'].pct_change()
df['Price_Change_5'] = df['Close'].pct_change(periods=5)
df['High_Low_Pct'] = (df['High'] - df['Low']) / df['Close']

# Lag features
for i in [1, 2, 3, 5]:
    df[f'Close_Lag_{i}'] = df['Close'].shift(i)
    df[f'Volume_Lag_{i}'] = df['Volume'].shift(i)

# TARGET: Percentage Change (KUNCI PERBEDAAN!)
df['Target_PctChange'] = df['Close'].pct_change().shift(-1)
df['Target_Harga'] = df['Close'].shift(-1)
df['Current_Harga'] = df['Close']

# Remove NaN
df = df.dropna()

print(f"✓ Fitur berhasil dibuat")
print(f"  - Total fitur: {len(df.columns)} kolom")
print(f"  - Data setelah cleaning: {len(df):,} baris")
print()

# ============================================================================
# PREPARE FEATURES & TARGET (EXACT sama dengan dashboard)
# ============================================================================
print("✂️  PEMBAGIAN DATA...")
print("-" * 80)

# Exclude columns (sama dengan dashboard)
exclude_cols = ['Open', 'High', 'Low', 'Close', 'Volume', 'Adj Close',
                'Target_PctChange', 'Target_Harga', 'Current_Harga',
                'SMA_5', 'SMA_10', 'SMA_20', 'EMA_5', 'EMA_10', 'EMA_20',
                'BB_Upper', 'BB_Lower', 'Volume_MA_10']

feature_cols = [col for col in df.columns if col not in exclude_cols]

X = df[feature_cols].values
y_pct = df['Target_PctChange'].values
y_price = df['Target_Harga'].values
current_prices = df['Current_Harga'].values

# Split 85:15
split_idx = int(len(X) * 0.85)
X_train, X_test = X[:split_idx], X[split_idx:]
y_train_pct, y_test_pct = y_pct[:split_idx], y_pct[split_idx:]
y_train_price, y_test_price = y_price[:split_idx], y_price[split_idx:]
test_current_prices = current_prices[split_idx:split_idx+len(X_test)]
test_actual_prices = y_price[split_idx:split_idx+len(X_test)]

split_date = df.index[split_idx]

print(f"✓ Dataset dibagi dengan rasio 85:15")
print(f"  - Training Set: {len(X_train):,} baris (85%)")
print(f"  - Testing Set: {len(X_test):,} baris (15%)")
print(f"  - Tanggal split: {split_date.strftime('%d %B %Y')}")
print(f"  - Training period: {df.index[0].strftime('%Y-%m-%d')} to {df.index[split_idx-1].strftime('%Y-%m-%d')}")
print(f"  - Testing period: {split_date.strftime('%Y-%m-%d')} to {df.index[-1].strftime('%Y-%m-%d')}")
print()

# ============================================================================
# SCALING (KUNCI: Dashboard pakai RobustScaler!)
# ============================================================================
print("⚖️  SCALING FEATURES...")
print("-" * 80)

scaler = RobustScaler()
X_train_scaled = scaler.fit_transform(X_train)
X_test_scaled = scaler.transform(X_test)

print("✓ Features di-scale menggunakan RobustScaler")
print()

# ============================================================================
# TRAINING (EXACT hyperparameters dari dashboard)
# ============================================================================
print("🤖 TRAINING MODEL XGBOOST...")
print("-" * 80)

hyperparams = {
    'n_estimators': 300,
    'max_depth': 4,
    'learning_rate': 0.05,
    'min_child_weight': 15,  # Dashboard: 15 (bukan 10)
    'gamma': 0.3,            # Dashboard: 0.3 (bukan 0.1)
    'subsample': 0.8,
    'colsample_bytree': 0.8,
    'reg_alpha': 0.5,
    'reg_lambda': 1.0,
    'random_state': 42,
    'verbosity': 0
}

print("Hyperparameters:")
for key, value in hyperparams.items():
    print(f"  - {key}: {value}")
print()

model = XGBRegressor(**hyperparams)
model.fit(X_train_scaled, y_train_pct)

print("✓ Model berhasil dilatih")
print()

# ============================================================================
# EVALUATION (Percentage approach lalu convert ke price)
# ============================================================================
print("📈 EVALUASI MODEL...")
print("-" * 80)

# Predict percentage change
y_pred_pct = model.predict(X_test_scaled)

# Convert to price predictions
y_pred_price = test_current_prices * (1 + y_pred_pct)

# Calculate metrics
mape_price = mean_absolute_percentage_error(test_actual_prices, y_pred_price) * 100
r2_price = r2_score(test_actual_prices, y_pred_price)
mae_price = mean_absolute_error(test_actual_prices, y_pred_price)
rmse_price = np.sqrt(mean_squared_error(test_actual_prices, y_pred_price))
directional_acc = np.mean(np.sign(y_test_pct) == np.sign(y_pred_pct)) * 100

print("HASIL EVALUASI (Testing Set):")
print()
print(f"  - MAPE (Price):            {mape_price:.4f}%")
print(f"  - RMSE:                    ${rmse_price:.4f}")
print(f"  - MAE:                     ${mae_price:.4f}")
print(f"  - R² Score:                {r2_price:.6f}")
print(f"  - Directional Accuracy:    {directional_acc:.2f}%")
print()

# Calculate percentage metrics
mape_pct = mean_absolute_percentage_error(y_test_pct, y_pred_pct) * 100
r2_pct = r2_score(y_test_pct, y_pred_pct)

print("METRIK PERCENTAGE CHANGE:")
print()
print(f"  - MAPE (Pct Change):       {mape_pct:.4f}%")
print(f"  - R² (Pct Change):         {r2_pct:.6f}")
print()

# ============================================================================
# FEATURE IMPORTANCE
# ============================================================================
print("🔍 FEATURE IMPORTANCE ANALYSIS...")
print("-" * 80)

feature_importance = pd.DataFrame({
    'Feature': feature_cols,
    'Importance': model.feature_importances_
}).sort_values('Importance', ascending=False)

print("Top 20 Fitur Paling Berpengaruh:")
print()
for rank, (idx, row) in enumerate(feature_importance.head(20).iterrows(), 1):
    print(f"  {rank:2d}. {row['Feature']:30s} : {row['Importance']:.6f}")
print()

# ============================================================================
# SAMPLE PREDICTIONS
# ============================================================================
print("🎯 SAMPLE PREDIKSI (5 Data Terakhir)...")
print("-" * 80)
print()
print(f"{'Tanggal':<12} {'Actual Price':>12} {'Predicted':>12} {'Error':>10} {'% Error':>10}")
print("-" * 60)

for i in range(max(0, len(y_pred_price)-5), len(y_pred_price)):
    date = df.index[split_idx + i].strftime('%Y-%m-%d')
    actual = test_actual_prices[i]
    predicted = y_pred_price[i]
    error = predicted - actual
    pct_error = (error / actual) * 100
    print(f"{date:<12} ${actual:>11.2f} ${predicted:>11.2f} ${error:>9.2f} {pct_error:>9.2f}%")

print()

# ============================================================================
# SUMMARY FOR BAB IV
# ============================================================================
print("=" * 80)
print("📊 RINGKASAN UNTUK BAB IV")
print("=" * 80)
print()
print(f"Tanggal Eksperimen: {experiment_date.strftime('%d %B %Y, %H:%M:%S')}")
print(f"Dataset: RTX Corporation ({df.index[0].strftime('%Y-%m-%d')} - {df.index[-1].strftime('%Y-%m-%d')})")
print(f"Total Data: {len(df):,} records")
print(f"Split Ratio: 85:15 (Training:Testing)")
print(f"Training Size: {len(X_train):,} | Testing Size: {len(X_test):,}")
print()
print("PERFORMA MODEL:")
print(f"  ✓ MAPE: {mape_price:.2f}%")
print(f"  ✓ R² Score: {r2_price:.4f}")
print(f"  ✓ Directional Accuracy: {directional_acc:.2f}%")
print()
print("TOP 5 FEATURES:")
for rank, (idx, row) in enumerate(feature_importance.head(5).iterrows(), 1):
    print(f"  {rank}. {row['Feature']} ({row['Importance']*100:.2f}%)")
print()
print("=" * 80)
print("✅ EKSPERIMEN SELESAI")
print("=" * 80)
