import pandas as pd
import numpy as np
import yfinance as yf
from sklearn.preprocessing import RobustScaler
from xgboost import XGBRegressor
import sys
import warnings
warnings.filterwarnings('ignore')

sys.path.insert(0, '.')
from dashboard_app_advanced import engineer_features

# Download data
end_date = pd.to_datetime('2026-01-14') + pd.Timedelta(days=1)
df = yf.download("RTX", start="1962-01-01", end=end_date, progress=False)

if isinstance(df.columns, pd.MultiIndex):
    df.columns = df.columns.get_level_values(0)
df = df.ffill().bfill()

# Feature engineering
df_eng = engineer_features(df.copy())
df_eng['Target_PctChange'] = df_eng['Close'].pct_change(1).shift(-1)
df_eng['Target_Harga'] = df_eng['Close'].shift(-1)
df_eng['Current_Harga'] = df_eng['Close']

df_clean = df_eng.dropna()

# Prepare features
exclude_cols = ['Open', 'High', 'Low', 'Close', 'Volume', 'Adj Close',
                'Target_PctChange', 'Target_Harga', 'Current_Harga']
feature_cols = [col for col in df_clean.columns if col not in exclude_cols]

X = df_clean[feature_cols].values
y_pct = df_clean['Target_PctChange'].values
current_prices = df_clean['Current_Harga'].values

# Split
split_idx = int(len(X) * 0.85)
X_train = X[:split_idx]
X_test = X[split_idx:]
y_test = y_pct[split_idx:]
test_current = current_prices[split_idx:]
test_dates = df_clean.index[split_idx:]

# Scale & Train
scaler = RobustScaler()
X_train_scaled = scaler.fit_transform(X_train)
X_test_scaled = scaler.transform(X_test)

model = XGBRegressor(
    objective='reg:squarederror',
    n_estimators=500,
    max_depth=7,
    learning_rate=0.08,
    min_child_weight=10,
    subsample=0.8,
    colsample_bytree=0.8,
    tree_method='hist',
    n_jobs=1,
    random_state=42,
    verbosity=0
)
model.fit(X_train_scaled, y_pct[:split_idx])

# Predict
y_pred = model.predict(X_test_scaled)
y_pred_price = test_current * (1 + y_pred)

# Get table results
table_dates = ['2026-01-06', '2026-01-07', '2026-01-08', '2026-01-09', '2026-01-12', '2026-01-13']
table_actual = [189.77, 185.12, 186.55, 187.88, 193.21, 193.44]

results = []
for i, date_str in enumerate(table_dates):
    date = pd.to_datetime(date_str)
    try:
        idx = list(test_dates).index(date)
        actual = table_actual[i]
        predicted = y_pred_price[idx]
        error = predicted - actual
        pct_error = (error / actual) * 100
        
        results.append({
            'Tanggal': date_str,
            'Actual Price': f"{actual:.2f}",
            'Predicted Price': f"{predicted:.2f}",
            'Error': f"{error:.2f}",
            '% Error': f"{pct_error:.2f}%"
        })
    except:
        pass

# Save to CSV
df_results = pd.DataFrame(results)
df_results.to_csv('table_4_6_results.csv', index=False)

# Print
print("=== TABLE 4.6 RESULTS ===")
print(df_results.to_string(index=False))

# Calculate average
if results:
    prices_actual = [float(r['Actual Price']) for r in results]
    prices_pred = [float(r['Predicted Price']) for r in results]
    avg_actual = np.mean(prices_actual)
    avg_pred = np.mean(prices_pred)
    avg_error = avg_pred - avg_actual
    avg_pct = (avg_error / avg_actual) * 100
    
    print(f"\nAverage\t\t{avg_actual:.2f}\t\t{avg_pred:.2f}\t\t{avg_error:.2f}\t\t{avg_pct:.2f}%")
    print(f"\nData for 13 Jan 2026:")
    print(f"Actual: $193.44")
    print(f"Predicted: ${float(results[-1]['Predicted Price']):.2f}")
    print(f"Error: ${float(results[-1]['Error']):.2f}")
    print(f"% Error: {results[-1]['% Error']}")
