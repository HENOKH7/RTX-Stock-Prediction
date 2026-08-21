"""
Generate prediction for 13 Jan 2026
"""
import pandas as pd
import numpy as np
import yfinance as yf
from sklearn.preprocessing import RobustScaler
from xgboost import XGBRegressor
import sys
import traceback

try:
    sys.path.insert(0, 'c:\\Users\\MSI_PKY\\OneDrive\\Documents\\skripsi\\Program_Test8')
    from dashboard_app_advanced import engineer_features
    
    print("Downloading data...")
    end_date = pd.to_datetime('2026-01-14') + pd.Timedelta(days=1)
    df = yf.download("RTX", start="2026-01-01", end=end_date, progress=False)
    
    if isinstance(df.columns, pd.MultiIndex):
        df.columns = df.columns.get_level_values(0)
    df = df.ffill().bfill()
    
    print(f"Raw data: {len(df)} records")
    
    # Get data for the dates we need
    test_dates = ['2026-01-06', '2026-01-07', '2026-01-08', '2026-01-09', '2026-01-12', '2026-01-13']
    
    print("\n=== ACTUAL PRICES FROM DATA ===\n")
    for date_str in test_dates:
        try:
            date = pd.to_datetime(date_str)
            if date in df.index:
                price = df.loc[date, 'Close']
                print(f"{date_str}: ${price:.2f}")
            else:
                print(f"{date_str}: NOT IN DATA")
        except Exception as e:
            print(f"{date_str}: ERROR - {e}")

except Exception as e:
    print(f"ERROR: {e}")
    traceback.print_exc()

print("\nDone!")
