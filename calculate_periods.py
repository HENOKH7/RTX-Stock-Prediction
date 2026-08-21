# -*- coding: utf-8 -*-
"""
Script untuk menghitung periode waktu training dan testing dengan split 80:20
"""

import pandas as pd
from datetime import datetime

def calculate_periods():
    """Calculate exact training and testing periods for 80:20 split"""
    
    try:
        # Load data
        df = pd.read_csv('RTX_HISTORICAL_DATA.csv')
        df['Date'] = pd.to_datetime(df['Date'])
        df = df.sort_values('Date')
        df = df.set_index('Date')
        
        print("="*80)
        print("ANALISIS PERIODE WAKTU TRAINING DAN TESTING (80:20)")
        print("="*80)
        
        print(f"\n📅 DATA MENTAH:")
        print(f"   Total records: {len(df):,}")
        print(f"   Periode: {df.index[0].strftime('%d %B %Y')} s/d {df.index[-1].strftime('%d %B %Y')}")
        print(f"   Rentang waktu: {(df.index[-1] - df.index[0]).days:,} hari")
        
        # Simulate feature engineering (drop first 200 rows for SMA_200)
        df_cleaned = df.iloc[200:].copy()
        
        print(f"\n📅 SETELAH FEATURE ENGINEERING:")
        print(f"   Total valid records: {len(df_cleaned):,}")
        print(f"   Periode: {df_cleaned.index[0].strftime('%d %B %Y')} s/d {df_cleaned.index[-1].strftime('%d %B %Y')}")
        print(f"   Data yang hilang: {200} baris pertama (untuk rolling calculations)")
        
        # Calculate 80:20 split
        split_idx = int(len(df_cleaned) * 0.8)
        split_date = df_cleaned.index[split_idx]
        
        # Training set
        train_start = df_cleaned.index[0]
        train_end = df_cleaned.index[split_idx - 1]
        train_samples = split_idx
        
        # Testing set
        test_start = df_cleaned.index[split_idx]
        test_end = df_cleaned.index[-1]
        test_samples = len(df_cleaned) - split_idx
        
        print(f"\n📊 PEMBAGIAN DATA (80:20):")
        print(f"   Split index: {split_idx:,}")
        print(f"   Split date: {split_date.strftime('%d %B %Y')}")
        
        print(f"\n🔵 TRAINING SET (80%):")
        print(f"   Jumlah: {train_samples:,} samples")
        print(f"   Periode: {train_start.strftime('%d %B %Y')} hingga {train_end.strftime('%d %B %Y')}")
        print(f"   Durasi: {(train_end - train_start).days:,} hari")
        print(f"   Persentase: {(train_samples / len(df_cleaned) * 100):.2f}%")
        
        print(f"\n🔴 TESTING SET (20%):")
        print(f"   Jumlah: {test_samples:,} samples")
        print(f"   Periode: {test_start.strftime('%d %B %Y')} hingga {test_end.strftime('%d %B %Y')}")
        print(f"   Durasi: {(test_end - test_start).days:,} hari")
        print(f"   Persentase: {(test_samples / len(df_cleaned) * 100):.2f}%")
        
        # Comparison with 85:15 split
        print(f"\n" + "="*80)
        print("PERBANDINGAN DENGAN SPLIT 85:15 (SKRIPSI LAMA):")
        print("="*80)
        
        split_85_idx = int(len(df_cleaned) * 0.85)
        split_85_date = df_cleaned.index[split_85_idx]
        
        print(f"\n📌 SPLIT 85:15 (LAMA):")
        print(f"   Training: {split_85_idx:,} samples ({split_85_idx/len(df_cleaned)*100:.2f}%)")
        print(f"   Testing: {len(df_cleaned) - split_85_idx:,} samples ({(len(df_cleaned)-split_85_idx)/len(df_cleaned)*100:.2f}%)")
        print(f"   Split date: {split_85_date.strftime('%d %B %Y')}")
        print(f"   Training period: {train_start.strftime('%d %B %Y')} - {df_cleaned.index[split_85_idx-1].strftime('%d %B %Y')}")
        print(f"   Testing period: {split_85_date.strftime('%d %B %Y')} - {test_end.strftime('%d %B %Y')}")
        
        print(f"\n📌 SPLIT 80:20 (BARU):")
        print(f"   Training: {train_samples:,} samples ({train_samples/len(df_cleaned)*100:.2f}%)")
        print(f"   Testing: {test_samples:,} samples ({test_samples/len(df_cleaned)*100:.2f}%)")
        print(f"   Split date: {split_date.strftime('%d %B %Y')}")
        print(f"   Training period: {train_start.strftime('%d %B %Y')} - {train_end.strftime('%d %B %Y')}")
        print(f"   Testing period: {test_start.strftime('%d %B %Y')} - {test_end.strftime('%d %B %Y')}")
        
        print(f"\n⚠️ PERBEDAAN:")
        print(f"   Training samples: {train_samples - split_85_idx:+,} samples")
        print(f"   Testing samples: {test_samples - (len(df_cleaned) - split_85_idx):+,} samples")
        print(f"   Split date bergeser: {abs((split_date - split_85_date).days)} hari {'mundur' if split_date < split_85_date else 'maju'}")
        
        # Recommendations for thesis
        print(f"\n" + "="*80)
        print("REKOMENDASI UNTUK SKRIPSI (POIN 4.1.2):")
        print("="*80)
        
        print(f"\n✍️ KALIMAT LENGKAP UNTUK SKRIPSI:")
        print(f"\n{'─'*80}")
        
        recommendation = f"""
Dataset dibagi menjadi dua subset menggunakan pendekatan time-series split 
dengan rasio 80:20:

• Training Set: {train_samples:,} records (80%) 
  Periode: {train_start.strftime('%d %B %Y')} hingga {train_end.strftime('%d %B %Y')}
  
• Testing Set: {test_samples:,} records (20%)
  Periode: {test_start.strftime('%d %B %Y')} hingga {test_end.strftime('%d %B %Y')}

Pembagian 80:20 dipilih karena merupakan standar industri untuk machine learning
dengan dataset berukuran sedang. Training set sebanyak {train_samples:,} samples 
memberikan data historis yang cukup untuk model mempelajari pola jangka panjang,
sementara testing set sebanyak {test_samples:,} samples (setara dengan sekitar 
{(test_end - test_start).days / 365:.1f} tahun data trading) cukup substansial 
untuk validasi performa model pada berbagai kondisi pasar.
        """.strip()
        
        print(recommendation)
        print(f"{'─'*80}")
        
        # Save to file
        with open('PERIODE_WAKTU_80_20.txt', 'w', encoding='utf-8') as f:
            f.write("="*80 + "\n")
            f.write("PERIODE WAKTU TRAINING DAN TESTING (80:20)\n")
            f.write("="*80 + "\n\n")
            
            f.write(f"TRAINING SET ({train_samples:,} samples - 80%):\n")
            f.write(f"Periode: {train_start.strftime('%d %B %Y')} hingga {train_end.strftime('%d %B %Y')}\n\n")
            
            f.write(f"TESTING SET ({test_samples:,} samples - 20%):\n")
            f.write(f"Periode: {test_start.strftime('%d %B %Y')} hingga {test_end.strftime('%d %B %Y')}\n\n")
            
            f.write("="*80 + "\n")
            f.write("UNTUK POIN 4.1.2 SKRIPSI:\n")
            f.write("="*80 + "\n\n")
            f.write(recommendation + "\n")
        
        print(f"\n✓ Hasil disimpan ke: PERIODE_WAKTU_80_20.txt")
        
        # Create summary table
        print(f"\n" + "="*80)
        print("TABEL RINGKASAN UNTUK SKRIPSI:")
        print("="*80)
        
        print(f"\n┌{'─'*78}┐")
        print(f"│ {'Dataset':^20} │ {'Jumlah':^15} │ {'Periode Waktu':^38} │")
        print(f"├{'─'*78}┤")
        print(f"│ {'Training Set':20} │ {f'{train_samples:,} (80%)':^15} │ {train_start.strftime('%d %b %Y') + ' - ' + train_end.strftime('%d %b %Y'):^38} │")
        print(f"│ {'Testing Set':20} │ {f'{test_samples:,} (20%)':^15} │ {test_start.strftime('%d %b %Y') + ' - ' + test_end.strftime('%d %b %Y'):^38} │")
        print(f"├{'─'*78}┤")
        print(f"│ {'TOTAL':20} │ {f'{len(df_cleaned):,} (100%)':^15} │ {train_start.strftime('%d %b %Y') + ' - ' + test_end.strftime('%d %b %Y'):^38} │")
        print(f"└{'─'*78}┘")
        
        print("\n" + "="*80)
        
    except Exception as e:
        print(f"Error: {e}")
        import traceback
        traceback.print_exc()

if __name__ == '__main__':
    calculate_periods()
