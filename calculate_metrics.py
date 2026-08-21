# -*- coding: utf-8 -*-
"""
Script untuk menghitung ulang semua metrik penelitian
"""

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
print("PERHITUNGAN ULANG METRIK PENELITIAN RTX STOCK PREDICTION")
print("="*80)
print()

# ========== 1. DOWNLOAD DATA ==========
print("1. DOWNLOADING DATA FROM YAHOO FINANCE")
print("-" * 80)

ticker = "RTX"
start_date = (datetime.now() - timedelta(days=3*365)).strftime('%Y-%m-%d')
end_date = datetime.now().strftime('%Y-%m-%d')

print(f"Ticker: {ticker}")
print(f"Period: {start_date} to {end_date}")

data = yf.download(ticker, start=start_date, end=end_date, progress=False)
print(f"[OK] Total records downloaded: {len(data)}")
print(f"[OK] Date range: {data.index[0].strftime('%Y-%m-%d')} to {data.index[-1].strftime('%Y-%m-%d')}")
print(f"[OK] Trading days: {len(data)}")
print()

# ========== 2. FEATURE ENGINEERING ==========
print("2. FEATURE ENGINEERING")
print("-" * 80)

def engineer_features(df):
    """Create all 42 technical indicators"""
    df = df.copy()
    
    # Moving Averages (6 features)
    df['SMA_10'] = df['Close'].rolling(window=10, min_periods=1).mean()
    df['SMA_20'] = df['Close'].rolling(window=20, min_periods=1).mean()
    df['SMA_50'] = df['Close'].rolling(window=50, min_periods=1).mean()
    df['SMA_200'] = df['Close'].rolling(window=200, min_periods=1).mean()
    df['EMA_12'] = df['Close'].ewm(span=12, adjust=False).mean()
    df['EMA_26'] = df['Close'].ewm(span=26, adjust=False).mean()
    
    # Momentum Indicators (6 features)
    delta = df['Close'].diff()
    gain = delta.where(delta > 0, 0).rolling(window=14, min_periods=1).mean()
    loss = -delta.where(delta < 0, 0).rolling(window=14, min_periods=1).mean()
    rs = gain / loss.replace(0, 1e-10)
    df['RSI_14'] = 100 - (100 / (1 + rs))
    
    df['MACD'] = df['EMA_12'] - df['EMA_26']
    df['MACD_Signal'] = df['MACD'].ewm(span=9, adjust=False).mean()
    df['MACD_Histogram'] = df['MACD'] - df['MACD_Signal']
    
    low_14 = df['Low'].rolling(window=14, min_periods=1).min()
    high_14 = df['High'].rolling(window=14, min_periods=1).max()
    df['Stochastic_K'] = 100 * ((df['Close'] - low_14) / (high_14 - low_14).replace(0, 1e-10))
    df['Stochastic_D'] = df['Stochastic_K'].rolling(window=3, min_periods=1).mean()
    
    # Volatility Indicators (7 features)
    df['BB_Middle_20'] = df['Close'].rolling(window=20, min_periods=1).mean()
    bb_std = df['Close'].rolling(window=20, min_periods=1).std()
    df['BB_Upper_20'] = df['BB_Middle_20'] + (2 * bb_std)
    df['BB_Lower_20'] = df['BB_Middle_20'] - (2 * bb_std)
    df['BB_Width'] = (df['BB_Upper_20'] - df['BB_Lower_20']) / df['BB_Middle_20'].replace(0, 1e-10)
    df['BB_Position'] = (df['Close'] - df['BB_Lower_20']) / (df['BB_Upper_20'] - df['BB_Lower_20']).replace(0, 1e-10)
    
    high_low = df['High'] - df['Low']
    high_close = abs(df['High'] - df['Close'].shift())
    low_close = abs(df['Low'] - df['Close'].shift())
    tr = pd.concat([high_low, high_close, low_close], axis=1).max(axis=1)
    df['ATR_14'] = tr.rolling(window=14, min_periods=1).mean()
    df['Volatility_30'] = df['Close'].pct_change().rolling(window=30, min_periods=1).std()
    
    # Volume Indicators (5 features)
    df['Volume_SMA_20'] = df['Volume'].rolling(window=20, min_periods=1).mean()
    df['Volume_Ratio'] = df['Volume'] / df['Volume_SMA_20'].replace(0, 1e-10)
    df['OBV'] = (np.sign(df['Close'].diff()) * df['Volume']).fillna(0).cumsum()
    df['Volume_Price_Trend'] = ((df['Close'].diff() / df['Close'].shift().replace(0, 1e-10)) * df['Volume']).fillna(0).cumsum()
    
    typical_price = (df['High'] + df['Low'] + df['Close']) / 3
    money_flow = typical_price * df['Volume']
    positive_flow = money_flow.where(typical_price > typical_price.shift(), 0).rolling(window=14, min_periods=1).sum()
    negative_flow = money_flow.where(typical_price < typical_price.shift(), 0).rolling(window=14, min_periods=1).sum()
    mfi_ratio = positive_flow / negative_flow.replace(0, 1e-10)
    df['MFI_14'] = 100 - (100 / (1 + mfi_ratio))
    
    # Price Dynamics (9 features)
    df['Price_ROC_10'] = ((df['Close'] - df['Close'].shift(10)) / df['Close'].shift(10).replace(0, 1e-10)) * 100
    df['High_Low_Ratio'] = df['High'] / df['Low'].replace(0, 1e-10)
    df['Close_Open_Ratio'] = df['Close'] / df['Open'].replace(0, 1e-10)
    df['Intraday_Range'] = (df['High'] - df['Low']) / df['Close'].replace(0, 1e-10)
    df['Distance_to_SMA50'] = (df['Close'] - df['SMA_50']) / df['SMA_50'].replace(0, 1e-10)
    df['Price_Acceleration'] = df['Close'].diff().diff()
    df['Upper_Shadow'] = df['High'] - df[['Open', 'Close']].max(axis=1)
    df['Lower_Shadow'] = df[['Open', 'Close']].min(axis=1) - df['Low']
    df['Body_Size'] = abs(df['Close'] - df['Open'])
    
    # Lag Features (6 features)
    for lag in [1, 2, 3, 5, 10, 20]:
        df[f'Lag_{lag}'] = df['Close'].shift(lag)
    
    # Temporal Features (3 features)
    df['Day_of_Week'] = df.index.dayofweek
    df['Month'] = df.index.month
    df['Quarter'] = df.index.quarter
    
    return df

df = engineer_features(data)
df = df.dropna()

feature_columns = [col for col in df.columns if col not in ['Open', 'High', 'Low', 'Close', 'Volume', 'Adj Close']]
total_features = len(feature_columns)

print(f"✓ Total features engineered: {total_features}")
print(f"✓ Feature categories:")
print(f"  - Moving Averages: 6")
print(f"  - Momentum Indicators: 6")
print(f"  - Volatility Indicators: 7")
print(f"  - Volume Indicators: 5")
print(f"  - Price Dynamics: 9")
print(f"  - Lag Features: 6")
print(f"  - Temporal Features: 3")
print()

# ========== 3. PREPARE DATA ==========
print("3. DATA PREPARATION")
print("-" * 80)

df['Target'] = df['Close'].shift(-1)
df = df.dropna()

X = df[feature_columns]
y = df['Target']

split_idx = int(len(X) * 0.8)
X_train, X_test = X.iloc[:split_idx], X.iloc[split_idx:]
y_train, y_test = y.iloc[:split_idx], y.iloc[split_idx:]

print(f"✓ Total samples after cleaning: {len(df)}")
print(f"✓ Train samples: {len(X_train)} ({len(X_train)/len(df)*100:.2f}%)")
print(f"✓ Test samples: {len(X_test)} ({len(X_test)/len(df)*100:.2f}%)")
print()

# ========== 4. SCALING ==========
print("4. FEATURE SCALING")
print("-" * 80)

scaler = RobustScaler()
X_train_scaled = scaler.fit_transform(X_train)
X_test_scaled = scaler.transform(X_test)

print(f"✓ Scaler: RobustScaler (robust to outliers)")
print()

# ========== 5. MODEL TRAINING ==========
print("5. MODEL TRAINING")
print("-" * 80)

model = XGBRegressor(
    n_estimators=500,
    max_depth=7,
    learning_rate=0.08,
    min_child_weight=10,
    subsample=0.8,
    colsample_bytree=0.8,
    reg_lambda=1.0,
    random_state=42,
    n_jobs=-1
)

print("Hyperparameters:")
print(f"  - n_estimators: 500")
print(f"  - max_depth: 7")
print(f"  - learning_rate: 0.08")
print(f"  - min_child_weight: 10")
print(f"  - subsample: 0.8")
print(f"  - colsample_bytree: 0.8")
print(f"  - reg_lambda: 1.0")
print()

model.fit(X_train_scaled, y_train)
print(f"✓ Model trained successfully")
print()

# ========== 6. PREDICTION & EVALUATION ==========
print("6. MODEL EVALUATION")
print("-" * 80)

y_pred = model.predict(X_test_scaled)

mape = mean_absolute_percentage_error(y_test, y_pred) * 100
r2 = r2_score(y_test, y_pred)
mae = mean_absolute_error(y_test, y_pred)
rmse = np.sqrt(mean_squared_error(y_test, y_pred))

# Directional accuracy
actual_direction = np.sign(y_test.values[1:] - y_test.values[:-1])
pred_direction = np.sign(y_pred[1:] - y_pred[:-1])
directional_accuracy = (actual_direction == pred_direction).mean() * 100

print(f"✓ MAPE (Mean Absolute Percentage Error): {mape:.2f}%")
print(f"✓ R² Score (Coefficient of Determination): {r2:.4f} ({r2*100:.2f}%)")
print(f"✓ MAE (Mean Absolute Error): ${mae:.2f}")
print(f"✓ RMSE (Root Mean Squared Error): ${rmse:.2f}")
print(f"✓ Directional Accuracy: {directional_accuracy:.2f}%")
print()

# ========== 7. FEATURE IMPORTANCE ==========
print("7. TOP 10 FEATURE IMPORTANCE")
print("-" * 80)

feature_importance = pd.DataFrame({
    'Feature': feature_columns,
    'Importance': model.feature_importances_
}).sort_values('Importance', ascending=False)

print(feature_importance.head(10).to_string(index=False))
print()

# ========== 8. SUMMARY FOR THESIS ==========
print("="*80)
print("RINGKASAN UNTUK SKRIPSI")
print("="*80)
print()

print("A. DATA OVERVIEW")
print(f"   - Ticker Symbol: RTX (RTX Corporation)")
print(f"   - Data Source: Yahoo Finance API")
print(f"   - Total Records: {len(data)} trading days")
print(f"   - Period: {data.index[0].strftime('%d %B %Y')} - {data.index[-1].strftime('%d %B %Y')}")
print(f"   - Duration: ~3 years")
print()

print("B. FEATURE ENGINEERING")
print(f"   - Total Features: {total_features} technical indicators")
print(f"   - Feature Composition:")
print(f"     * Moving Averages: 6 features (14.29%)")
print(f"     * Momentum Indicators: 6 features (14.29%)")
print(f"     * Volatility Indicators: 7 features (16.67%)")
print(f"     * Volume Indicators: 5 features (11.90%)")
print(f"     * Price Dynamics: 9 features (21.43%)")
print(f"     * Lag Features: 6 features (14.29%)")
print(f"     * Temporal Features: 3 features (7.14%)")
print()

print("C. DATA SPLIT")
print(f"   - Training Set: {len(X_train)} samples (80.00%)")
print(f"   - Testing Set: {len(X_test)} samples (20.00%)")
print(f"   - Scaling Method: RobustScaler")
print()

print("D. MODEL CONFIGURATION")
print(f"   - Algorithm: XGBoost Regressor")
print(f"   - Total Parameters: 7 hyperparameters")
print(f"   - Training Strategy: Supervised Learning")
print()

print("E. PERFORMANCE METRICS")
print(f"   - MAPE: {mape:.2f}%")
print(f"   - R² Score: {r2:.4f} (Variance explained: {r2*100:.2f}%)")
print(f"   - MAE: ${mae:.2f}")
print(f"   - RMSE: ${rmse:.2f}")
print(f"   - Directional Accuracy: {directional_accuracy:.2f}%")
print()

print("F. INTERPRETASI")
if mape < 5:
    print(f"   ✓ MAPE {mape:.2f}% menunjukkan akurasi SANGAT BAIK (error < 5%)")
else:
    print(f"   ⚠ MAPE {mape:.2f}% menunjukkan akurasi BAIK (error 5-10%)")

if r2 > 0.95:
    print(f"   ✓ R² {r2:.4f} menunjukkan model menjelaskan {r2*100:.2f}% variasi data (EXCELLENT)")
elif r2 > 0.90:
    print(f"   ✓ R² {r2:.4f} menunjukkan model menjelaskan {r2*100:.2f}% variasi data (VERY GOOD)")
else:
    print(f"   ⚠ R² {r2:.4f} menunjukkan model menjelaskan {r2*100:.2f}% variasi data (GOOD)")

if directional_accuracy > 55:
    print(f"   ✓ Directional Accuracy {directional_accuracy:.2f}% (BAIK - better than random)")
elif directional_accuracy > 50:
    print(f"   ~ Directional Accuracy {directional_accuracy:.2f}% (MODERAT - slightly better than random)")
else:
    print(f"   ⚠ Directional Accuracy {directional_accuracy:.2f}% (PERLU IMPROVEMENT)")

print()
print("="*80)
print("PERHITUNGAN SELESAI")
print("="*80)
