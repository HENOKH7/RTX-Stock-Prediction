"""
Generate prediction for 13 Jan 2026 (one day before freeze date 2026-01-14)
to add to Table 4.6 (Tabel 4.6 Sample Prediksi)
"""
import pandas as pd
import numpy as np
import yfinance as yf
from datetime import datetime
from sklearn.preprocessing import RobustScaler
from xgboost import XGBRegressor
from sklearn.metrics import mean_absolute_percentage_error, r2_score

# Import from dashboard
import sys
sys.path.insert(0, '.')
from dashboard_app_advanced import engineer_features, load_data

# Download data up to 2026-01-14 (inclusive)
end_date = pd.to_datetime('2026-01-14') + pd.Timedelta(days=1)
df = yf.download("RTX", start="1962-01-01", end=end_date, progress=False)

if isinstance(df.columns, pd.MultiIndex):
    df.columns = df.columns.get_level_values(0)
df = df.ffill().bfill()

print(f"Raw data: {len(df)} records, period {df.index[0].date()} to {df.index[-1].date()}")

# Apply feature engineering
df_eng = engineer_features(df.copy())

# Create targets
df_eng['Target_PctChange'] = df_eng['Close'].pct_change(1).shift(-1)
df_eng['Target_Harga'] = df_eng['Close'].shift(-1)
df_eng['Current_Harga'] = df_eng['Close']

df_clean = df_eng.dropna()
print(f"After feature eng & dropna: {len(df_clean)} records")

# Prepare features & targets
exclude_cols = ['Open', 'High', 'Low', 'Close', 'Volume', 'Adj Close',
                'Target_PctChange', 'Target_Harga', 'Current_Harga']
feature_cols = [col for col in df_clean.columns if col not in exclude_cols]

X = df_clean[feature_cols]
y_pct = df_clean['Target_PctChange'].values
y_price = df_clean['Target_Harga'].values
current_prices = df_clean['Current_Harga'].values

# Split 85:15
split_idx = int(len(X) * 0.85)
X_train = X.iloc[:split_idx].copy()
X_test = X.iloc[split_idx:].copy()
y_test_price = y_price[split_idx:]
test_current_prices = current_prices[split_idx:]

print(f"Train: {len(X_train)}, Test: {len(X_test)}")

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

# Train model with exact parameters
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

model.fit(X_train_scaled, df_clean.iloc[split_idx:len(X_train_scaled)+split_idx]['Target_PctChange'].values)

# Get predictions for test set
y_pred_pct = model.predict(X_test_scaled)
y_pred_price = test_current_prices * (1 + y_pred_pct)

# Get test dates
test_dates = df_clean.index[split_idx:]

# Find predictions for the dates in the sample table
target_dates = ['2026-01-06', '2026-01-07', '2026-01-08', '2026-01-09', '2026-01-12', '2026-01-13']

print("\n=== SAMPLE PREDICTIONS TABLE ===\n")
print("Tanggal\t\tActual Price\tPredicted Price\tError\t\t% Error")
print("-" * 80)

results = []
for target_date_str in target_dates:
    target_date = pd.to_datetime(target_date_str)
    
    # Find index in test set
    try:
        idx = list(test_dates).index(target_date)
        actual = y_test_price[idx]
        predicted = y_pred_price[idx]
        error = predicted - actual
        pct_error = (error / actual) * 100
        
        results.append({
            'Tanggal': target_date_str,
            'Actual Price': f"${actual:.2f}",
            'Predicted Price': f"${predicted:.2f}",
            'Error': f"${error:.2f}",
            '% Error': f"{pct_error:.2f}%"
        })
        
        print(f"{target_date_str}\t${actual:.2f}\t\t${predicted:.2f}\t\t${error:.2f}\t\t{pct_error:.2f}%")
    except ValueError:
        print(f"{target_date_str}\t--- NOT FOUND IN TEST SET ---")

# Calculate average
if results:
    avg_actual = np.mean([float(r['Actual Price'].replace('$', '')) for r in results])
    avg_predicted = np.mean([float(r['Predicted Price'].replace('$', '')) for r in results])
    avg_error = avg_predicted - avg_actual
    avg_pct_error = (avg_error / avg_actual) * 100
    
    print("-" * 80)
    print(f"Average\t\t${avg_actual:.2f}\t\t${avg_predicted:.2f}\t\t${avg_error:.2f}\t\t{avg_pct_error:.2f}%")

print("\n=== COPY-PASTE FORMAT FOR YOUR TABLE ===\n")
for r in results:
    print(f"{r['Tanggal']} | {r['Actual Price']} | {r['Predicted Price']} | {r['Error']} | {r['% Error']}")
