import yfinance as yf
import pandas as pd

# Download data
df = yf.download("RTX", start="1962-04-02", progress=False)

# Flatten multi-index if exists
if isinstance(df.columns, pd.MultiIndex):
    df.columns = df.columns.get_level_values(0)

# Get statistics
print("STATISTIK DESKRIPTIF DATA RTX CORPORATION")
print("=" * 80)
print()
print(df[['Open', 'High', 'Low', 'Close', 'Volume']].describe())
print()
print(f"Total Records: {len(df):,}")
print(f"Periode: {df.index[0].strftime('%Y-%m-%d')} hingga {df.index[-1].strftime('%Y-%m-%d')}")
