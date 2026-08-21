import yfinance as yf
import pandas as pd
from dashboard_app_advanced import engineer_features

start='2025-12-20'
end='2026-01-15'  # exclusive -> includes up to 2026-01-14

df = yf.download('RTX', start=start, end=end, progress=False)
if isinstance(df.columns, pd.MultiIndex):
    df.columns = df.columns.get_level_values(0)

print('Raw len:', len(df))
print('Dates:', df.index[0].date(), 'to', df.index[-1].date())
print(df.tail(5)[['Close']])

eng = engineer_features(df.copy())
eng['Target_PctChange'] = eng['Close'].pct_change(1).shift(-1)
eng['Target_Harga'] = eng['Close'].shift(-1)
print('After engineer len:', len(eng))
print('After target creation len before dropna:', len(eng))
eng2 = eng.dropna()
print('After dropna len:', len(eng2))
print('Last idx raw:', df.index[-1].date())
print('Last idx clean:', eng2.index[-1].date())
print('Last 3 raw dates:')
print(df.index[-5:])
print('Last 3 clean dates:')
print(eng2.index[-5:])
