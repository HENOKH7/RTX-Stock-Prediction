import pandas as pd
import numpy as np
from datetime import datetime
import sys
if sys.platform == 'win32':
    import multiprocessing
    multiprocessing.freeze_support()

# Import pipeline dari dashboard
from dashboard_app_advanced import load_data, train_model

print("Simulating dashboard freeze behavior for 2026-01-14...")

freeze_date = datetime(2026, 1, 14).date()
freeze_str = freeze_date.strftime('%Y-%m-%d')

# Load exactly as dashboard does with freeze
df = load_data(start_date='1962-01-01', source='Yahoo Finance', csv_file=None, end_date=freeze_str)

print(f"Raw data length: {len(df)}")
print(f"Date range: {df.index[0].date()} to {df.index[-1].date()}")

# Train exactly as dashboard does
results = train_model(df)

if results:
    metrics = results['metrics']
    print("\n=== DASHBOARD-STYLE METRICS ===")
    print(f"MAPE: {metrics['MAPE']:.4f}%")
    print(f"MAPE (formatted .2f): {metrics['MAPE']:.2f}%")
    print(f"R²: {metrics['R2']:.6f}")
    print(f"Directional Acc: {metrics['Directional_Acc']:.2f}%")
else:
    print("Training failed")
