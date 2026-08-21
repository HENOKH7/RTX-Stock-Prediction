import yfinance as yf
import pandas as pd
import numpy as np
from datetime import datetime, timedelta

# import engineer_features from dashboard_app_advanced
from dashboard_app_advanced import engineer_features

# Download inclusive up to 2026-01-14 -> yfinance end is exclusive so add one day
end_date = '2026-01-14'
end_dt = pd.to_datetime(end_date) + pd.Timedelta(days=1)
start_date = '1962-01-01'

print(f"Downloading RTX from {start_date} to {end_date} (inclusive)")
df = yf.download('RTX', start=start_date, end=end_dt, progress=False)
if isinstance(df.columns, pd.MultiIndex):
    df.columns = df.columns.get_level_values(0)

print('Raw records:', len(df))
print('Date range:', df.index[0].date(), 'to', df.index[-1].date())

# Apply feature engineering
eng = engineer_features(df.copy())
print('After engineer_features:', len(eng))

# Create target as in train_model
eng['Target_PctChange'] = eng['Close'].pct_change(1).shift(-1)
eng['Target_Harga'] = eng['Close'].shift(-1)
eng['Current_Harga'] = eng['Close']

before_drop = len(eng)
eng_dropped = eng.dropna()
after_drop = len(eng_dropped)

print('After target+dropna:', after_drop)
print('Dropped rows count:', before_drop - after_drop)

# Identify which indices were dropped
raw_idx = set(df.index)
eng_idx = set(eng.index)
eng_dropped_idx = set(eng_dropped.index)

# Rows present in eng but missing after dropna
dropped_indices = sorted(list(eng_idx - eng_dropped_idx))
print('Sample dropped indices (last 10):', dropped_indices[-10:])

# For each dropped index, show which columns are NaN
if dropped_indices:
    reasons = {}
    for ix in dropped_indices[-10:]:
        row = eng.loc[ix]
        na_cols = list(row[row.isna()].index)
        reasons[str(ix.date())] = na_cols
    print('Reasons for last dropped indices:')
    for k, v in reasons.items():
        print(k, v)

# Save dropped indices to csv
pd.Series([str(i.date()) for i in dropped_indices]).to_csv('dropped_indices.csv', index=False)
print('Saved dropped indices to dropped_indices.csv')
