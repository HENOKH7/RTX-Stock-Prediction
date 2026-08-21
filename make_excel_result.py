import pandas as pd
from pathlib import Path

csv_path = Path('MAPE_HASIL_20260114.csv')
xlsx_path = Path('MAPE_HASIL_20260114.xlsx')

df = pd.read_csv(csv_path)
df.to_excel(xlsx_path, index=False)
print(f'Wrote {xlsx_path}')
