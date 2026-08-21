"""
Diagnose MAPE 1.25% discrepancy in dashboard
Test with exact same code as dashboard
"""

import pandas as pd
import numpy as np
import yfinance as yf
from datetime import datetime
from sklearn.preprocessing import RobustScaler
from sklearn.metrics import mean_absolute_percentage_error, r2_score, mean_absolute_error, mean_squared_error
from xgboost import XGBRegressor
import warnings
warnings.filterwarnings('ignore')

def load_data(start_date=None, source="Yahoo Finance", csv_file=None, end_date=None):
    """EXACT function from dashboard"""
    start_date_str = str(start_date) if start_date else "1962-01-01"
    
    if source == "Local CSV" and csv_file:
        try:
            df = pd.read_csv(csv_file, index_col=0, parse_dates=True)
            if 'Date' in df.columns:
                df = pd.read_csv(csv_file, parse_dates=['Date'])
                df.set_index('Date', inplace=True)
            
            required_cols = ['Open', 'High', 'Low', 'Close', 'Volume']
            if start_date:
                df = df[df.index >= start_date]
            if end_date:
                df = df[df.index <= pd.to_datetime(end_date)]
            
            df = df[required_cols]
            df = df.ffill().bfill()
            return df
        except Exception as e:
            print(f"[X] Error loading CSV: {e}")
            return None
    else:
        # Yahoo Finance
        start_date_str = start_date if start_date else "1962-01-01"
        end_dt = pd.to_datetime(end_date) if end_date else datetime.now()
        end_label = str(end_date) if end_date else "now (real-time)"
        
        df = yf.download("RTX", start=start_date_str, end=end_dt, progress=False)
        if isinstance(df.columns, pd.MultiIndex):
            df.columns = df.columns.get_level_values(0)
        df = df.ffill().bfill()
        
        print(f"[LOAD] YF: {start_date_str} to {end_label} → {df.index[0].date()} to {df.index[-1].date()}, {len(df)} rows")
        return df


def engineer_features(df, sma_periods=[5, 10, 20]):
    """EXACT function from dashboard - 43 fitur"""
    df = df.copy()
    
    # Prevent division by zero
    df['Close'] = df['Close'].replace(0, np.nan)
    df['Volume'] = df['Volume'].replace(0, 1)
    
    # SMA & EMA
    for period in [5, 10, 20]:
        df[f'SMA_{period}'] = df['Close'].rolling(period).mean()
    for period in [5, 10, 20]:
        df[f'EMA_{period}'] = df['Close'].ewm(span=period, adjust=False).mean()
    
    # Price position
    df['Price_SMA_5'] = df['Close'] / (df['SMA_5'] + 1e-10)
    df['Price_SMA_10'] = df['Close'] / (df['SMA_10'] + 1e-10)
    df['Price_SMA_20'] = df['Close'] / (df['SMA_20'] + 1e-10)
    df['Price_EMA_20'] = df['Close'] / (df['EMA_20'] + 1e-10)
    
    # MACD
    ema12 = df['Close'].ewm(span=12, adjust=False).mean()
    ema26 = df['Close'].ewm(span=26, adjust=False).mean()
    df['MACD'] = ema12 - ema26
    df['MACD_Signal'] = df['MACD'].ewm(span=9, adjust=False).mean()
    df['MACD_Histogram'] = df['MACD'] - df['MACD_Signal']
    df['MACD_EMA_5'] = df['MACD'].ewm(span=5, adjust=False).mean()
    
    # RSI
    delta = df['Close'].diff()
    gain = (delta.where(delta > 0, 0)).rolling(14).mean()
    loss = (-delta.where(delta < 0, 0)).rolling(14).mean()
    rs = gain / (loss + 1e-10)
    df['RSI'] = 100 - (100 / (1 + rs))
    df['RSI_EMA_14'] = df['RSI'].ewm(span=14, adjust=False).mean()
    
    # Bollinger Bands
    sma20 = df['Close'].rolling(20).mean()
    std20 = df['Close'].rolling(20).std()
    df['BB_Upper_20'] = sma20 + (2 * std20)
    df['BB_Lower_20'] = sma20 - (2 * std20)
    df['BB_Middle_20'] = sma20
    df['BB_Width_20'] = df['BB_Upper_20'] - df['BB_Lower_20']
    df['BB_Position_20'] = (df['Close'] - df['BB_Lower_20']) / (df['BB_Width_20'] + 1e-10)
    df['BB_Distance_20'] = (df['Close'] - df['BB_Middle_20']) / (sma20 + 1e-10)
    
    # Stochastic Oscillator
    low_14 = df['Low'].rolling(14).min()
    high_14 = df['High'].rolling(14).max()
    df['Stochastic_K'] = 100 * (df['Close'] - low_14) / (high_14 - low_14 + 1e-10)
    df['Stochastic_D'] = df['Stochastic_K'].rolling(3).mean()
    
    # ATR
    high_low = df['High'] - df['Low']
    high_close = np.abs(df['High'] - df['Close'].shift())
    low_close = np.abs(df['Low'] - df['Close'].shift())
    tr = pd.concat([high_low, high_close, low_close], axis=1).max(axis=1)
    df['ATR'] = tr.rolling(14).mean()
    df['ATR_Percent'] = df['ATR'] / (df['Close'] + 1e-10)
    
    # Volume
    df['Volume_SMA_20'] = df['Volume'].rolling(20).mean()
    df['Volume_Ratio'] = df['Volume'] / (df['Volume_SMA_20'] + 1e-10)
    df['Volume_Change'] = df['Volume'].pct_change()
    df['Price_Volume'] = df['Close'] * df['Volume']
    
    # Price Dynamics
    df['Price_Change'] = df['Close'].pct_change()
    df['Price_Change_5'] = df['Close'].pct_change(5)
    df['High_Low_Pct'] = (df['High'] - df['Low']) / (df['Close'] + 1e-10)
    
    # Lag Features
    df['Close_Lag_1'] = df['Close'].shift(1)
    df['Volume_Lag_1'] = df['Volume'].shift(1)
    df['Price_Change_Lag_1'] = df['Price_Change'].shift(1)
    
    # Clean infinity
    df = df.replace([np.inf, -np.inf], np.nan)
    df = df.ffill().bfill()
    
    # Time Features
    df['Day_of_Week'] = df.index.dayofweek
    df['Month'] = df.index.month
    df['Is_Month_End'] = (df.index.day >= 25).astype(int)
    df['Is_Month_Start'] = (df.index.day <= 5).astype(int)
    
    # Additional features
    df['Return_1d'] = df['Close'].pct_change()
    df['Volatility_5d'] = df['Return_1d'].rolling(5).std()
    df['Volatility_20d'] = df['Return_1d'].rolling(20).std()
    
    df = df.replace([np.inf, -np.inf], np.nan)
    df = df.ffill().bfill()
    
    return df


def train_model_exact(df):
    """EXACT train function from dashboard"""
    if len(df) < 50:
        print(f"[ERROR] Insufficient data: {len(df)} records")
        return None
    
    df = engineer_features(df)
    
    # Create target
    df['Target_PctChange'] = df['Close'].pct_change(1).shift(-1)
    df['Target_Harga'] = df['Close'].shift(-1)
    df['Current_Harga'] = df['Close']
    
    df = df.dropna()
    
    if len(df) < 30:
        print(f"[ERROR] Data insufficient after processing: {len(df)} records")
        return None
    
    # Features
    exclude_cols = ['Open', 'High', 'Low', 'Close', 'Volume', 'Adj Close',
                    'Target_PctChange', 'Target_Harga', 'Current_Harga']
    feature_cols = [col for col in df.columns if col not in exclude_cols]
    
    X = df[feature_cols]
    y_pct = df['Target_PctChange'].values
    y_price = df['Target_Harga'].values
    current_prices = df['Current_Harga'].values
    
    # Split 85:15
    split_idx = int(len(X) * 0.85)
    X_train, X_test = X.iloc[:split_idx].copy(), X.iloc[split_idx:].copy()
    y_train_pct, y_test_pct = y_pct[:split_idx], y_pct[split_idx:]
    y_train_price, y_test_price = y_price[:split_idx], y_price[split_idx:]
    test_current_prices = current_prices[split_idx:split_idx+len(X_test)]
    test_actual_prices = y_price[split_idx:split_idx+len(X_test)]
    
    if len(X_train) == 0 or len(X_test) == 0:
        print(f"[ERROR] Split failed: Train={len(X_train)}, Test={len(X_test)}")
        return None
    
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
    
    # Train XGBoost
    model = XGBRegressor(
        n_estimators=500,
        max_depth=7,
        learning_rate=0.08,
        min_child_weight=10,
        gamma=0.0,
        subsample=0.8,
        colsample_bytree=0.8,
        reg_alpha=0.0,
        reg_lambda=1.0,
        importance_type='gain',
        random_state=42,
        verbosity=0
    )
    
    model.fit(X_train_scaled, y_train_pct)
    
    # Evaluate
    y_pred_pct = model.predict(X_test_scaled)
    y_pred_price = test_current_prices * (1 + y_pred_pct)
    
    mape_price = mean_absolute_percentage_error(test_actual_prices, y_pred_price) * 100
    
    return {
        'mape': mape_price,
        'n_train': len(X_train),
        'n_test': len(X_test),
        'n_total': len(df),
        'data_end': df.index[-1].date(),
        'data_start': df.index[0].date()
    }


# === TEST ===
print("=" * 80)
print("TESTING WITH FULL 43 FEATURES (EXACT DASHBOARD CODE)")
print("=" * 80)

# Test 1: Yahoo Finance with end='2026-01-15' (exclusive, data until 2026-01-14)
print("\n[TEST 1] Yahoo Finance (end='2026-01-15' exclusive)")
df1 = load_data(start_date="1962-01-01", source="Yahoo Finance", csv_file=None, end_date="2026-01-15")
if df1 is not None:
    result1 = train_model_exact(df1)
    if result1:
        print(f"  Data: {result1['data_start']} to {result1['data_end']}, {result1['n_total']} total")
        print(f"  Split: Train {result1['n_train']}, Test {result1['n_test']}")
        print(f"  MAPE: {result1['mape']:.6f}% (display: {result1['mape']:.2f}%)")

# Test 2: CSV Lokal
print("\n[TEST 2] CSV Lokal")
df2 = load_data(start_date="1962-01-01", source="Local CSV", csv_file="RTX_HISTORICAL_DATA.csv", end_date=None)
if df2 is not None:
    result2 = train_model_exact(df2)
    if result2:
        print(f"  Data: {result2['data_start']} to {result2['data_end']}, {result2['n_total']} total")
        print(f"  Split: Train {result2['n_train']}, Test {result2['n_test']}")
        print(f"  MAPE: {result2['mape']:.6f}% (display: {result2['mape']:.2f}%)")

# Test 3: CSV Lokal dengan end_date filter
print("\n[TEST 3] CSV Lokal with end_date='2026-01-15'")
df3 = load_data(start_date="1962-01-01", source="Local CSV", csv_file="RTX_HISTORICAL_DATA.csv", end_date="2026-01-15")
if df3 is not None:
    result3 = train_model_exact(df3)
    if result3:
        print(f"  Data: {result3['data_start']} to {result3['data_end']}, {result3['n_total']} total")
        print(f"  Split: Train {result3['n_train']}, Test {result3['n_test']}")
        print(f"  MAPE: {result3['mape']:.6f}% (display: {result3['mape']:.2f}%)")

print("\n" + "=" * 80)
print("DIAGNOSIS COMPLETE")
print("=" * 80)
print("\nIf dashboard shows 1.25%, one of the above tests should match it.")
print("This will identify which data source and configuration the dashboard is using.")
