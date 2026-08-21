import yfinance as yf
import pandas as pd

start='1962-01-01'
# include 2026-01-14 by making end exclusive 2026-01-15
end='2026-01-15'

df = yf.download('RTX', start=start, end=end, progress=False)
if isinstance(df.columns, pd.MultiIndex):
    df.columns = df.columns.get_level_values(0)

# Fill like engineer_features
df = df.ffill().bfill()
raw_len = len(df)
# create target as in pipeline
df['Target_PctChange'] = df['Close'].pct_change(1).shift(-1)
# dropna
clean_len = len(df.dropna())
print(raw_len)
print(clean_len)
print(df.index[0].date(), df.index[-1].date())
print('Last raw date:', df.index[-1].date())
print('Last clean date:', df.dropna().index[-1].date())
