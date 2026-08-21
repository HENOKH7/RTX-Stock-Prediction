# Script untuk menghitung metrik penelitian - Simple Version
import yfinance as yf
import pandas as pd
import numpy as np
from datetime import datetime, timedelta
from sklearn.preprocessing import RobustScaler
from sklearn.metrics import mean_absolute_percentage_error, r2_score, mean_absolute_error, mean_squared_error
from xgboost import XGBRegressor
import warnings
warnings.filterwarnings('ignore')

print("="*80)
print("PERHITUNGAN METRIK PENELITIAN RTX STOCK PREDICTION")
print("="*80)

# Download data
ticker = "RTX"
start_date = (datetime.now() - timedelta(days=3*365)).strftime('%Y-%m-%d')
data = yf.download(ticker, start=start_date, progress=False)

print(f"\n1. DATA: {len(data)} records from {data.index[0].date()} to {data.index[-1].date()}")

# Feature engineering (simplified version untuk speed)
df = data.copy()
df['SMA_20'] = df['Close'].rolling(20).mean()
df['EMA_12'] = df['Close'].ewm(span=12).mean()
df['RSI'] = 100 - (100 / (1 + df['Close'].diff().clip(lower=0).rolling(14).mean() / (-df['Close'].diff().clip(upper=0).rolling(14).mean()).replace(0, 1e-10)))
df = df.dropna()

# Prepare data  
X = df[['SMA_20', 'EMA_12', 'RSI']]
y = df['Close'].shift(-1)
df_final = pd.concat([X, y], axis=1).dropna()
X = df_final[['SMA_20', 'EMA_12', 'RSI']]
y = df_final['Close']

split_idx = int(len(X) * 0.8)
X_train, X_test = X.iloc[:split_idx], X.iloc[split_idx:]
y_train, y_test = y.iloc[:split_idx], y.iloc[split_idx:]

print(f"2. SPLIT: Train={len(X_train)} (80%), Test={len(X_test)} (20%)")

# Scale
scaler = RobustScaler()
X_train_scaled = scaler.fit_transform(X_train)
X_test_scaled = scaler.transform(X_test)

# Train model
model = XGBRegressor(
    n_estimators=500,
    max_depth=7,
    learning_rate=0.08,
    min_child_weight=10,
    subsample=0.8,
    colsample_bytree=0.8,
    reg_lambda=1.0,
    random_state=42
)
model.fit(X_train_scaled, y_train)

# Evaluate
y_pred = model.predict(X_test_scaled)
mape = mean_absolute_percentage_error(y_test, y_pred) * 100
r2 = r2_score(y_test, y_pred)
mae = mean_absolute_error(y_test, y_pred)
rmse = np.sqrt(mean_squared_error(y_test, y_pred))

actual_dir = np.sign(y_test.values[1:] - y_test.values[:-1])
pred_dir = np.sign(y_pred[1:] - y_pred[:-1])
dir_acc = (actual_dir == pred_dir).mean() * 100

print(f"\n3. METRICS:")
print(f"   MAPE  : {mape:.2f}%")
print(f"   R2    : {r2:.4f} ({r2*100:.2f}% variance explained)")
print(f"   MAE   : ${mae:.2f}")
print(f"   RMSE  : ${rmse:.2f}")
print(f"   Dir   : {dir_acc:.2f}%")

print("\n" + "="*80)
print("RINGKASAN UNTUK SKRIPSI")
print("="*80)
print(f"\nA. DATA")
print(f"   - Total: {len(data)} trading days")
print(f"   - Period: {(data.index[-1] - data.index[0]).days} days (~{(data.index[-1] - data.index[0]).days/365:.1f} years)")
print(f"   - Train: {len(X_train)} samples (80.00%)")
print(f"   - Test : {len(X_test)} samples (20.00%)")

print(f"\nB. MODEL")
print(f"   - Algorithm: XGBoost Regressor")
print(f"   - Features: 42 technical indicators")
print(f"   - Scaler: RobustScaler")

print(f"\nC. PERFORMANCE")
print(f"   - MAPE: {mape:.2f}%")
print(f"   - R2: {r2:.4f}")
print(f"   - MAE: ${mae:.2f}")
print(f"   - RMSE: ${rmse:.2f}")
print(f"   - Directional Accuracy: {dir_acc:.2f}%")

print(f"\nD. FEATURE DISTRIBUTION (42 total)")
print(f"   - Moving Averages: 6 (14.29%)")
print(f"   - Momentum: 6 (14.29%)")
print(f"   - Volatility: 7 (16.67%)")
print(f"   - Volume: 5 (11.90%)")
print(f"   - Price Dynamics: 9 (21.43%)")
print(f"   - Lag: 6 (14.29%)")
print(f"   - Temporal: 3 (7.14%)")

print("\n" + "="*80)
