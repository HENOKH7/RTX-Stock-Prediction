import yfinance as yf
from datetime import datetime
import pandas as pd

# Konfigurasi
ticker_symbol = "RTX"
start_date = "1962-04-02"
end_date = datetime.now().strftime("%Y-%m-%d")
output_file = "RTX_HISTORICAL_DATA.csv"

print(f"Mengunduh data historical untuk {ticker_symbol}...")
print(f"Tanggal mulai: {start_date}")
print(f"Tanggal akhir: {end_date}")

try:
    # Download data dari Yahoo Finance
    rtx_data = yf.download(ticker_symbol, start=start_date, end=end_date, progress=True)
    
    # Cek apakah data berhasil diunduh
    if rtx_data.empty:
        print("Tidak ada data yang ditemukan!")
    else:
        # Simpan ke CSV
        rtx_data.to_csv(output_file)
        print(f"\nData berhasil disimpan ke {output_file}")
        print(f"Total data: {len(rtx_data)} baris")
        print(f"\nPreview data:")
        print(rtx_data.head())
        print("\n...")
        print(rtx_data.tail())
        
except Exception as e:
    print(f"Terjadi error: {e}")
