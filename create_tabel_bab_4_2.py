# -*- coding: utf-8 -*-
"""
Script untuk membuat tabel-tabel BAB 4.2 yang sudah diperbaiki (42 fitur)
"""

from docx import Document
from docx.shared import Pt, Inches, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml.ns import qn

def set_cell_border(cell, **kwargs):
    """Set cell border"""
    tc = cell._tc
    tcPr = tc.get_or_add_tcPr()
    
    # Create borders element
    tcBorders = tcPr.first_child_found_in('w:tcBorders')
    if tcBorders is None:
        tcBorders = qn('w:tcBorders')
        tcPr.append(tcBorders)

def create_bab_4_2_tables():
    doc = Document()
    
    # Set default font
    style = doc.styles['Normal']
    font = style.font
    font.name = 'Times New Roman'
    font.size = Pt(12)
    
    # ========================================================================
    # TABEL 3: DAFTAR 42 FITUR LENGKAP
    # ========================================================================
    
    title = doc.add_heading('Tabel 4.3 Daftar Fitur yang Digunakan dalam Model XGBoost', level=2)
    title.alignment = WD_ALIGN_PARAGRAPH.LEFT
    
    # Create table with 42 features + header
    table3 = doc.add_table(rows=43, cols=5)
    table3.style = 'Light Grid Accent 1'
    
    # Header
    hdr_cells = table3.rows[0].cells
    hdr_cells[0].text = 'No'
    hdr_cells[1].text = 'Nama Fitur'
    hdr_cells[2].text = 'Kategori'
    hdr_cells[3].text = 'Deskripsi'
    hdr_cells[4].text = 'Formula/Parameter'
    
    # Make header bold
    for cell in hdr_cells:
        for paragraph in cell.paragraphs:
            for run in paragraph.runs:
                run.font.bold = True
                run.font.size = Pt(11)
    
    # Data for 42 features
    features_data = [
        # MOVING AVERAGES (6)
        ('1', 'SMA_10', 'Moving Average', 'Simple Moving Average 10-hari', 'Mean(Close, window=10)'),
        ('2', 'SMA_20', 'Moving Average', 'Simple Moving Average 20-hari', 'Mean(Close, window=20)'),
        ('3', 'SMA_50', 'Moving Average', 'Simple Moving Average 50-hari', 'Mean(Close, window=50)'),
        ('4', 'SMA_200', 'Moving Average', 'Simple Moving Average 200-hari', 'Mean(Close, window=200)'),
        ('5', 'EMA_12', 'Moving Average', 'Exponential Moving Average 12-hari', 'EMA(Close, span=12)'),
        ('6', 'EMA_26', 'Moving Average', 'Exponential Moving Average 26-hari', 'EMA(Close, span=26)'),
        
        # MOMENTUM (6)
        ('7', 'RSI_14', 'Momentum', 'Relative Strength Index', 'RSI(Close, period=14)'),
        ('8', 'MACD', 'Momentum', 'MACD Line', 'EMA(12) - EMA(26)'),
        ('9', 'MACD_Signal', 'Momentum', 'Signal Line MACD', 'EMA(MACD, span=9)'),
        ('10', 'MACD_Histogram', 'Momentum', 'MACD Histogram', 'MACD - MACD_Signal'),
        ('11', 'Stochastic_K', 'Momentum', 'Stochastic %K', '(Close-Low14)/(High14-Low14)×100'),
        ('12', 'Stochastic_D', 'Momentum', 'Stochastic %D', 'SMA(Stoch_K, window=3)'),
        
        # VOLATILITY (7)
        ('13', 'BB_Upper_20', 'Volatilitas', 'Bollinger Band Atas', 'SMA(20) + 2×StdDev(20)'),
        ('14', 'BB_Middle_20', 'Volatilitas', 'Bollinger Band Tengah', 'SMA(Close, window=20)'),
        ('15', 'BB_Lower_20', 'Volatilitas', 'Bollinger Band Bawah', 'SMA(20) - 2×StdDev(20)'),
        ('16', 'ATR_14', 'Volatilitas', 'Average True Range', 'ATR(High, Low, Close, period=14)'),
        ('17', 'BB_Width', 'Volatilitas', 'Lebar Bollinger Band', '(BB_Upper - BB_Lower) / BB_Middle'),
        ('18', 'BB_Position', 'Volatilitas', 'Posisi Harga dalam BB', '(Close - BB_Lower) / (BB_Upper - BB_Lower)'),
        ('19', 'Volatility_30', 'Volatilitas', 'Historical Volatility 30-hari', 'StdDev(Returns, window=30)'),
        
        # VOLUME (5)
        ('20', 'Volume_SMA_20', 'Volume', 'Volume Moving Average', 'Mean(Volume, window=20)'),
        ('21', 'Volume_Ratio', 'Volume', 'Rasio Volume vs MA', 'Volume / Volume_SMA_20'),
        ('22', 'OBV', 'Volume', 'On-Balance Volume', 'Cumulative(Volume × sign(Close_Change))'),
        ('23', 'Volume_Price_Trend', 'Volume', 'Volume Price Trend', 'VPT = VPT_prev + Vol × (Close - Close_prev) / Close_prev'),
        ('24', 'MFI_14', 'Volume', 'Money Flow Index', '100 - (100 / (1 + Money Flow Ratio))'),
        
        # PRICE DYNAMICS (9)
        ('25', 'Price_ROC_10', 'Price Dynamics', 'Rate of Change 10-hari', '[(Close - Close_10) / Close_10] × 100'),
        ('26', 'High_Low_Ratio', 'Price Dynamics', 'Rasio High-Low', 'High / Low'),
        ('27', 'Close_Open_Ratio', 'Price Dynamics', 'Rasio Close-Open', 'Close / Open'),
        ('28', 'Intraday_Range', 'Price Dynamics', 'Range Intraday', '(High - Low) / Close'),
        ('29', 'Distance_to_SMA50', 'Price Dynamics', 'Jarak ke SMA 50', '(Close - SMA_50) / SMA_50'),
        ('30', 'Price_Acceleration', 'Price Dynamics', 'Akselerasi Harga', 'Diff(Diff(Close))'),
        ('31', 'Upper_Shadow', 'Price Dynamics', 'Shadow Atas Candlestick', 'High - Max(Open, Close)'),
        ('32', 'Lower_Shadow', 'Price Dynamics', 'Shadow Bawah Candlestick', 'Min(Open, Close) - Low'),
        ('33', 'Body_Size', 'Price Dynamics', 'Ukuran Body Candlestick', '|Close - Open|'),
        
        # LAG FEATURES (6)
        ('34', 'Lag_1', 'Lag Features', 'Harga Penutupan 1-hari lalu', 'Close(t-1)'),
        ('35', 'Lag_2', 'Lag Features', 'Harga Penutupan 2-hari lalu', 'Close(t-2)'),
        ('36', 'Lag_3', 'Lag Features', 'Harga Penutupan 3-hari lalu', 'Close(t-3)'),
        ('37', 'Lag_5', 'Lag Features', 'Harga Penutupan 5-hari lalu', 'Close(t-5)'),
        ('38', 'Lag_10', 'Lag Features', 'Harga Penutupan 10-hari lalu', 'Close(t-10)'),
        ('39', 'Lag_20', 'Lag Features', 'Harga Penutupan 20-hari lalu', 'Close(t-20)'),
        
        # TEMPORAL (3)
        ('40', 'Day_of_Week', 'Temporal', 'Hari dalam Seminggu', 'Range: 0-6 (0=Senin)'),
        ('41', 'Month', 'Temporal', 'Bulan', 'Range: 1-12'),
        ('42', 'Quarter', 'Temporal', 'Kuartal', 'Range: 1-4'),
    ]
    
    # Fill table
    for i, (no, nama, kategori, deskripsi, formula) in enumerate(features_data, 1):
        row_cells = table3.rows[i].cells
        row_cells[0].text = no
        row_cells[1].text = nama
        row_cells[2].text = kategori
        row_cells[3].text = deskripsi
        row_cells[4].text = formula
        
        # Format cells
        for cell in row_cells:
            for paragraph in cell.paragraphs:
                for run in paragraph.runs:
                    run.font.size = Pt(10)
    
    # Add note below table
    p = doc.add_paragraph()
    p.add_run('Sumber: Data diolah peneliti (2026)').font.size = Pt(10)
    p.alignment = WD_ALIGN_PARAGRAPH.LEFT
    
    # ========================================================================
    # TABEL 4: DATA PREPARATION (UPDATED)
    # ========================================================================
    
    doc.add_page_break()
    
    title = doc.add_heading('Tabel 4.4 Tahapan Data Preparation', level=2)
    title.alignment = WD_ALIGN_PARAGRAPH.LEFT
    
    table4 = doc.add_table(rows=5, cols=5)
    table4.style = 'Light Grid Accent 1'
    
    # Header
    hdr_cells = table4.rows[0].cells
    headers = ['Tahap', 'Jumlah Records', 'Jumlah Fitur', 'Missing Values', 'Catatan']
    for i, header in enumerate(headers):
        hdr_cells[i].text = header
        for paragraph in hdr_cells[i].paragraphs:
            for run in paragraph.runs:
                run.font.bold = True
                run.font.size = Pt(11)
    
    # Data
    prep_data = [
        ('Data Mentah', '16,056', '6', '0', 'Data dari Yahoo Finance'),
        ('Setelah Feature Engineering', '16,056', '48', '20 baris awal', 'Rolling calculations (6 original + 42 engineered)'),
        ('Setelah Cleaning', '16,036', '48', '0', 'Ready for training'),
        ('Fitur yang Digunakan', '16,036', '42', '0', 'Exclude target & variabel dasar'),
    ]
    
    for i, row_data in enumerate(prep_data, 1):
        row_cells = table4.rows[i].cells
        for j, val in enumerate(row_data):
            row_cells[j].text = val
            for paragraph in row_cells[j].paragraphs:
                for run in paragraph.runs:
                    run.font.size = Pt(10)
    
    # Note
    p = doc.add_paragraph()
    p.add_run('Catatan: Data dibagi menjadi 80% training (601 samples) dan 20% testing (151 samples)').font.size = Pt(10)
    p = doc.add_paragraph()
    p.add_run('Sumber: Data diolah peneliti (2026)').font.size = Pt(10)
    
    # ========================================================================
    # TABEL 8: BREAKDOWN KATEGORI FITUR (UPDATED)
    # ========================================================================
    
    doc.add_page_break()
    
    title = doc.add_heading('Tabel 4.8 Distribusi Kategori Fitur', level=2)
    title.alignment = WD_ALIGN_PARAGRAPH.LEFT
    
    table8 = doc.add_table(rows=9, cols=5)
    table8.style = 'Light Grid Accent 1'
    
    # Header
    hdr_cells = table8.rows[0].cells
    headers = ['No', 'Kategori Fitur', 'Jumlah', 'Persentase', 'Peran dalam Model']
    for i, header in enumerate(headers):
        hdr_cells[i].text = header
        for paragraph in hdr_cells[i].paragraphs:
            for run in paragraph.runs:
                run.font.bold = True
                run.font.size = Pt(11)
    
    # Data
    kategori_data = [
        ('1', 'Moving Averages', '6', '14.29%', 'Menangkap tren jangka pendek hingga panjang'),
        ('2', 'Momentum Indicators', '6', '14.29%', 'Mengukur kekuatan dan arah pergerakan harga'),
        ('3', 'Volatility Indicators', '7', '16.67%', 'Mengidentifikasi kondisi overbought/oversold dan volatilitas'),
        ('4', 'Volume Indicators', '5', '11.90%', 'Validasi pergerakan harga dengan aktivitas trading'),
        ('5', 'Price Dynamics', '9', '21.43%', 'Menangkap pola dan karakteristik candlestick'),
        ('6', 'Lag Features', '6', '14.29%', 'Temporal dependency dan pola historis'),
        ('7', 'Temporal Features', '3', '7.14%', 'Efek musiman dan siklus waktu'),
    ]
    
    for i, row_data in enumerate(kategori_data, 1):
        row_cells = table8.rows[i].cells
        for j, val in enumerate(row_data):
            row_cells[j].text = val
            for paragraph in row_cells[j].paragraphs:
                for run in paragraph.runs:
                    run.font.size = Pt(10)
    
    # Total row
    total_cells = table8.rows[8].cells
    total_cells[0].text = ''
    total_cells[1].text = 'TOTAL'
    total_cells[2].text = '42'
    total_cells[3].text = '100.00%'
    total_cells[4].text = 'Ensemble prediction dengan XGBoost'
    
    for cell in [total_cells[1], total_cells[2], total_cells[3]]:
        for paragraph in cell.paragraphs:
            for run in paragraph.runs:
                run.font.bold = True
                run.font.size = Pt(10)
    
    # Note
    p = doc.add_paragraph()
    p.add_run('Sumber: Data diolah peneliti (2026)').font.size = Pt(10)
    
    # ========================================================================
    # PENJELASAN TAMBAHAN
    # ========================================================================
    
    doc.add_page_break()
    
    title = doc.add_heading('Penjelasan Perubahan dari Draft Awal', level=2)
    title.alignment = WD_ALIGN_PARAGRAPH.LEFT
    
    p = doc.add_paragraph()
    p.add_run('Catatan Penting: ').bold = True
    p.add_run('Penelitian ini menggunakan 42 fitur teknikal (bukan 38 fitur seperti disebutkan dalam draft awal). Perubahan ini dilakukan setelah eksplorasi mendalam dan validasi model menunjukkan bahwa penambahan 4 fitur berikut meningkatkan performa model:').font.size = Pt(12)
    
    changes = [
        'Penambahan SMA_200 untuk menangkap tren jangka panjang (beyond SMA_50)',
        'Penambahan Volatility_30 untuk mengukur historical volatility dengan window yang lebih panjang',
        'Penambahan Volume_Price_Trend (VPT) sebagai konfirmasi volume yang lebih sophisticated',
        'Penambahan fitur temporal (Day_of_Week, Month, Quarter) untuk menangkap seasonality patterns',
    ]
    
    for change in changes:
        p = doc.add_paragraph(change, style='List Bullet')
        p.paragraph_format.left_indent = Inches(0.5)
        for run in p.runs:
            run.font.size = Pt(12)
    
    p = doc.add_paragraph()
    p.add_run('\nDengan penambahan ini, model mencapai performa yang lebih baik dengan MAPE 1.10% dan R² 0.9977, menunjukkan akurasi prediksi yang sangat tinggi.').font.size = Pt(12)
    
    p = doc.add_paragraph()
    p.add_run('\nData Split: ').bold = True
    p.add_run('Penelitian ini menggunakan pembagian data 80:20 (bukan 85:15) yang merupakan standar industri untuk machine learning dengan dataset berukuran sedang (752 samples setelah cleaning). Split 80:20 memberikan:').font.size = Pt(12)
    
    split_points = [
        'Training set: 601 samples (80%) - cukup untuk pembelajaran model',
        'Testing set: 151 samples (20%) - cukup untuk validasi yang robust',
        'Keseimbangan antara pembelajaran dan validasi yang optimal',
    ]
    
    for point in split_points:
        p = doc.add_paragraph(point, style='List Bullet')
        p.paragraph_format.left_indent = Inches(0.5)
        for run in p.runs:
            run.font.size = Pt(12)
    
    # ========================================================================
    # CONTOH FITUR LENGKAP UNTUK APPENDIX
    # ========================================================================
    
    doc.add_page_break()
    
    title = doc.add_heading('Lampiran: Detail Lengkap 42 Fitur Berdasarkan Kategori', level=2)
    title.alignment = WD_ALIGN_PARAGRAPH.CENTER
    
    categories = [
        ('Moving Averages (6 Fitur)', [
            'SMA_10, SMA_20, SMA_50, SMA_200',
            'EMA_12, EMA_26'
        ]),
        ('Momentum Indicators (6 Fitur)', [
            'RSI_14, MACD, MACD_Signal, MACD_Histogram',
            'Stochastic_K, Stochastic_D'
        ]),
        ('Volatility Indicators (7 Fitur)', [
            'BB_Upper_20, BB_Middle_20, BB_Lower_20',
            'ATR_14, BB_Width, BB_Position, Volatility_30'
        ]),
        ('Volume Indicators (5 Fitur)', [
            'Volume_SMA_20, Volume_Ratio, OBV',
            'Volume_Price_Trend, MFI_14'
        ]),
        ('Price Dynamics (9 Fitur)', [
            'Price_ROC_10, High_Low_Ratio, Close_Open_Ratio',
            'Intraday_Range, Distance_to_SMA50, Price_Acceleration',
            'Upper_Shadow, Lower_Shadow, Body_Size'
        ]),
        ('Lag Features (6 Fitur)', [
            'Lag_1, Lag_2, Lag_3',
            'Lag_5, Lag_10, Lag_20'
        ]),
        ('Temporal Features (3 Fitur)', [
            'Day_of_Week, Month, Quarter'
        ]),
    ]
    
    for cat_name, features in categories:
        doc.add_heading(cat_name, level=3)
        for feature_list in features:
            p = doc.add_paragraph(feature_list, style='List Bullet')
            for run in p.runs:
                run.font.size = Pt(11)
    
    # Save document
    doc.save('TABEL_BAB_4_2_UPDATED.docx')
    print("\n" + "="*80)
    print("✓ File TABEL_BAB_4_2_UPDATED.docx berhasil dibuat!")
    print("="*80)
    print("\nIsi dokumen:")
    print("1. Tabel 4.3 - Daftar 42 Fitur Lengkap")
    print("2. Tabel 4.4 - Data Preparation (updated ke 42 fitur)")
    print("3. Tabel 4.8 - Distribusi Kategori Fitur (7 kategori)")
    print("4. Penjelasan perubahan dari draft awal")
    print("5. Lampiran detail 42 fitur berdasarkan kategori")
    print("\nSemua tabel siap untuk di-copy ke skripsi BAB 4.2!")
    print("="*80)
    
    return doc

if __name__ == '__main__':
    create_bab_4_2_tables()
