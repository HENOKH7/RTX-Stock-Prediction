# -*- coding: utf-8 -*-
"""
Script untuk membuat dokumentasi 42 fitur dalam format DOCX
"""

from docx import Document
from docx.shared import Pt, Inches, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml.ns import qn
from docx.oxml import OxmlElement

def add_heading_numbered(doc, text, level):
    """Add heading with proper formatting"""
    heading = doc.add_heading(text, level=level)
    heading.alignment = WD_ALIGN_PARAGRAPH.LEFT
    return heading

def create_42_features_doc():
    doc = Document()
    
    # Set default font
    style = doc.styles['Normal']
    font = style.font
    font.name = 'Times New Roman'
    font.size = Pt(12)
    
    # Title
    title = doc.add_heading('REKAYASA FITUR (FEATURE ENGINEERING)', level=1)
    title.alignment = WD_ALIGN_PARAGRAPH.CENTER
    
    # Introduction
    p = doc.add_paragraph()
    p.add_run('Rekayasa fitur adalah proses mengubah data mentah menjadi fitur yang lebih informatif untuk meningkatkan kinerja model. Dalam penelitian ini, dilakukan ekstraksi 42 indikator teknikal yang dikelompokkan menjadi 7 kategori utama untuk menangkap berbagai aspek pergerakan harga saham RTX Corporation.').font.size = Pt(12)
    
    # ===== KATEGORI 1: MOVING AVERAGES =====
    doc.add_heading('Moving Averages (6 Fitur - 14.29%)', level=2)
    
    p = doc.add_paragraph()
    p.add_run('Moving averages digunakan untuk mengidentifikasi tren dan menghaluskan fluktuasi harga jangka pendek. Penelitian ini menggunakan kombinasi Simple Moving Average (SMA) dan Exponential Moving Average (EMA) dengan periode berbeda untuk menangkap tren jangka pendek hingga jangka panjang.').font.size = Pt(12)
    
    features_ma = [
        ('SMA_10', 'Simple Moving Average periode 10 hari', 'Rata-rata harga penutupan 10 hari terakhir', 'Mendeteksi tren jangka sangat pendek'),
        ('SMA_20', 'Simple Moving Average periode 20 hari', 'Rata-rata harga penutupan 20 hari terakhir', 'Mendeteksi tren jangka pendek'),
        ('SMA_50', 'Simple Moving Average periode 50 hari', 'Rata-rata harga penutupan 50 hari terakhir', 'Mendeteksi tren jangka menengah'),
        ('SMA_200', 'Simple Moving Average periode 200 hari', 'Rata-rata harga penutupan 200 hari terakhir', 'Mendeteksi tren jangka panjang'),
        ('EMA_12', 'Exponential Moving Average periode 12 hari', 'Memberikan bobot lebih besar pada harga terbaru', 'Lebih responsif terhadap perubahan harga dibanding SMA'),
        ('EMA_26', 'Exponential Moving Average periode 26 hari', 'Memberikan bobot lebih besar pada harga terbaru', 'Komponen utama perhitungan MACD'),
    ]
    
    for idx, (name, desc, formula, func) in enumerate(features_ma, 1):
        p = doc.add_paragraph(style='List Number')
        run = p.add_run(f'{name}: ')
        run.bold = True
        run.font.size = Pt(12)
        p.add_run(f'{desc}\n').font.size = Pt(12)
        p.add_run(f'   Formula: {formula}\n').font.size = Pt(11)
        p.add_run(f'   Fungsi: {func}').font.size = Pt(11)
    
    # ===== KATEGORI 2: MOMENTUM =====
    doc.add_heading('Momentum Indicators (6 Fitur - 14.29%)', level=2)
    
    p = doc.add_paragraph()
    p.add_run('Indikator momentum mengukur kecepatan dan kekuatan pergerakan harga untuk mengidentifikasi kondisi overbought/oversold dan momentum pergerakan harga.').font.size = Pt(12)
    
    features_momentum = [
        ('RSI_14', 'Relative Strength Index periode 14 hari', 'RSI = 100 - (100 / (1 + RS)), dimana RS = Rata-rata Gain / Rata-rata Loss', 'Mengidentifikasi kondisi jenuh beli (>70) atau jenuh jual (<30)'),
        ('MACD', 'Moving Average Convergence Divergence', 'MACD = EMA_12 - EMA_26', 'Mendeteksi perubahan momentum dan arah tren'),
        ('MACD_Signal', 'MACD Signal Line', 'EMA 9 hari dari nilai MACD', 'Menghasilkan sinyal beli/jual ketika bersilangan dengan MACD'),
        ('MACD_Histogram', 'MACD Histogram', 'MACD - MACD_Signal', 'Visualisasi perbedaan antara MACD dan signal line'),
        ('Stochastic_K', 'Stochastic Oscillator %K', '%K = 100 × [(C - L14) / (H14 - L14)]', 'Mengukur posisi harga penutupan relatif terhadap range harga'),
        ('Stochastic_D', 'Stochastic Oscillator %D', 'SMA 3 hari dari %K', 'Signal line untuk Stochastic %K'),
    ]
    
    for idx, (name, desc, formula, func) in enumerate(features_momentum, 1):
        p = doc.add_paragraph(style='List Number')
        run = p.add_run(f'{name}: ')
        run.bold = True
        run.font.size = Pt(12)
        p.add_run(f'{desc}\n').font.size = Pt(12)
        p.add_run(f'   Formula: {formula}\n').font.size = Pt(11)
        p.add_run(f'   Fungsi: {func}').font.size = Pt(11)
    
    # ===== KATEGORI 3: VOLATILITY =====
    doc.add_heading('Volatility Indicators (7 Fitur - 16.67%)', level=2)
    
    p = doc.add_paragraph()
    p.add_run('Indikator volatilitas mengukur variabilitas harga untuk mengidentifikasi periode dengan risiko tinggi atau rendah.').font.size = Pt(12)
    
    features_volatility = [
        ('BB_Upper_20', 'Bollinger Band Upper periode 20 hari', 'SMA_20 + (2 × Standard Deviation)', 'Batas atas range harga normal'),
        ('BB_Middle_20', 'Bollinger Band Middle periode 20 hari', 'SMA_20', 'Garis tengah Bollinger Bands'),
        ('BB_Lower_20', 'Bollinger Band Lower periode 20 hari', 'SMA_20 - (2 × Standard Deviation)', 'Batas bawah range harga normal'),
        ('ATR_14', 'Average True Range periode 14 hari', 'Rata-rata True Range selama 14 hari', 'Mengukur volatilitas pasar'),
        ('BB_Width', 'Bollinger Bands Width', '(BB_Upper - BB_Lower) / BB_Middle', 'Mengukur lebar Bollinger Bands (volatilitas)'),
        ('BB_Position', 'Bollinger Bands Position', '(Close - BB_Lower) / (BB_Upper - BB_Lower)', 'Posisi harga relatif dalam Bollinger Bands'),
        ('Volatility_30', 'Historical Volatility periode 30 hari', 'Standard Deviation dari return harian selama 30 hari', 'Mengukur volatilitas historis'),
    ]
    
    for idx, (name, desc, formula, func) in enumerate(features_volatility, 1):
        p = doc.add_paragraph(style='List Number')
        run = p.add_run(f'{name}: ')
        run.bold = True
        run.font.size = Pt(12)
        p.add_run(f'{desc}\n').font.size = Pt(12)
        p.add_run(f'   Formula: {formula}\n').font.size = Pt(11)
        p.add_run(f'   Fungsi: {func}').font.size = Pt(11)
    
    # ===== KATEGORI 4: VOLUME =====
    doc.add_heading('Volume Indicators (5 Fitur - 11.90%)', level=2)
    
    p = doc.add_paragraph()
    p.add_run('Indikator volume menganalisis aktivitas perdagangan untuk mengonfirmasi tren dan mengidentifikasi tekanan beli/jual.').font.size = Pt(12)
    
    features_volume = [
        ('Volume_SMA_20', 'Volume Simple Moving Average periode 20 hari', 'Rata-rata volume perdagangan 20 hari', 'Volume rata-rata sebagai baseline'),
        ('Volume_Ratio', 'Volume Ratio', 'Volume / Volume_SMA_20', 'Membandingkan volume saat ini dengan rata-rata'),
        ('OBV', 'On-Balance Volume', 'OBV = OBV_prev + (Volume × sign(Close - Close_prev))', 'Volume kumulatif yang berkorelasi dengan harga'),
        ('Volume_Price_Trend', 'Volume Price Trend', 'VPT = VPT_prev + [Volume × (Close - Close_prev) / Close_prev]', 'Mengukur tren volume terhadap perubahan harga'),
        ('MFI_14', 'Money Flow Index periode 14 hari', '100 - (100 / (1 + Money Flow Ratio))', 'RSI yang mempertimbangkan volume'),
    ]
    
    for idx, (name, desc, formula, func) in enumerate(features_volume, 1):
        p = doc.add_paragraph(style='List Number')
        run = p.add_run(f'{name}: ')
        run.bold = True
        run.font.size = Pt(12)
        p.add_run(f'{desc}\n').font.size = Pt(12)
        p.add_run(f'   Formula: {formula}\n').font.size = Pt(11)
        p.add_run(f'   Fungsi: {func}').font.size = Pt(11)
    
    # ===== KATEGORI 5: PRICE DYNAMICS =====
    doc.add_heading('Price Dynamics (9 Fitur - 21.43%)', level=2)
    
    p = doc.add_paragraph()
    p.add_run('Fitur dinamika harga menangkap karakteristik pergerakan dan pola harga candlestick.').font.size = Pt(12)
    
    features_price = [
        ('Price_ROC_10', 'Price Rate of Change periode 10 hari', '[(Close - Close_10_hari_lalu) / Close_10_hari_lalu] × 100', 'Persentase perubahan harga dalam 10 hari'),
        ('High_Low_Ratio', 'High to Low Ratio', 'High / Low', 'Mengukur range harga intraday'),
        ('Close_Open_Ratio', 'Close to Open Ratio', 'Close / Open', 'Mendeteksi kekuatan bullish (>1) atau bearish (<1)'),
        ('Intraday_Range', 'Intraday Range', '(High - Low) / Close', 'Volatilitas intraday dinormalisasi'),
        ('Distance_to_SMA50', 'Distance to SMA 50', '(Close - SMA_50) / SMA_50', 'Deviasi harga dari tren jangka menengah'),
        ('Price_Acceleration', 'Price Acceleration', 'Diff(Diff(Close))', 'Laju perubahan momentum harga (turunan kedua)'),
        ('Upper_Shadow', 'Upper Shadow', 'High - Max(Open, Close)', 'Panjang shadow atas candlestick (tekanan jual)'),
        ('Lower_Shadow', 'Lower Shadow', 'Min(Open, Close) - Low', 'Panjang shadow bawah candlestick (tekanan beli)'),
        ('Body_Size', 'Candlestick Body Size', '|Close - Open|', 'Ukuran body candlestick (kekuatan pergerakan)'),
    ]
    
    for idx, (name, desc, formula, func) in enumerate(features_price, 1):
        p = doc.add_paragraph(style='List Number')
        run = p.add_run(f'{name}: ')
        run.bold = True
        run.font.size = Pt(12)
        p.add_run(f'{desc}\n').font.size = Pt(12)
        p.add_run(f'   Formula: {formula}\n').font.size = Pt(11)
        p.add_run(f'   Fungsi: {func}').font.size = Pt(11)
    
    # ===== KATEGORI 6: LAG FEATURES =====
    doc.add_heading('Lag Features (6 Fitur - 14.29%)', level=2)
    
    p = doc.add_paragraph()
    p.add_run('Lag features menyediakan informasi historis harga penutupan untuk menangkap temporal patterns dan dependencies.').font.size = Pt(12)
    
    features_lag = [
        ('Lag_1', 'Harga penutupan 1 hari sebelumnya', 'Close(t-1)', 'Harga hari sebelumnya'),
        ('Lag_2', 'Harga penutupan 2 hari sebelumnya', 'Close(t-2)', 'Menangkap pola 2 hari'),
        ('Lag_3', 'Harga penutupan 3 hari sebelumnya', 'Close(t-3)', 'Menangkap pola 3 hari'),
        ('Lag_5', 'Harga penutupan 5 hari sebelumnya', 'Close(t-5)', 'Menangkap pola mingguan'),
        ('Lag_10', 'Harga penutupan 10 hari sebelumnya', 'Close(t-10)', 'Menangkap pola 2 minggu'),
        ('Lag_20', 'Harga penutupan 20 hari sebelumnya', 'Close(t-20)', 'Menangkap pola bulanan'),
    ]
    
    for idx, (name, desc, formula, func) in enumerate(features_lag, 1):
        p = doc.add_paragraph(style='List Number')
        run = p.add_run(f'{name}: ')
        run.bold = True
        run.font.size = Pt(12)
        p.add_run(f'{desc}\n').font.size = Pt(12)
        p.add_run(f'   Formula: {formula}\n').font.size = Pt(11)
        p.add_run(f'   Fungsi: {func}').font.size = Pt(11)
    
    # ===== KATEGORI 7: TEMPORAL =====
    doc.add_heading('Temporal Features (3 Fitur - 7.14%)', level=2)
    
    p = doc.add_paragraph()
    p.add_run('Fitur temporal menangkap pola musiman dan siklus waktu dalam perdagangan saham.').font.size = Pt(12)
    
    features_temporal = [
        ('Day_of_Week', 'Hari dalam Seminggu', 'Range: 0-6 (0=Senin, 6=Minggu)', 'Menangkap efek hari perdagangan'),
        ('Month', 'Bulan', 'Range: 1-12', 'Menangkap seasonality bulanan'),
        ('Quarter', 'Kuartal', 'Range: 1-4', 'Menangkap pola kuartalan'),
    ]
    
    for idx, (name, desc, formula, func) in enumerate(features_temporal, 1):
        p = doc.add_paragraph(style='List Number')
        run = p.add_run(f'{name}: ')
        run.bold = True
        run.font.size = Pt(12)
        p.add_run(f'{desc}\n').font.size = Pt(12)
        p.add_run(f'   Formula: {formula}\n').font.size = Pt(11)
        p.add_run(f'   Fungsi: {func}').font.size = Pt(11)
    
    # ===== TABEL RINGKASAN =====
    doc.add_page_break()
    doc.add_heading('Tabel Ringkasan Fitur', level=2)
    
    table = doc.add_table(rows=9, cols=4)
    table.style = 'Light Grid Accent 1'
    
    # Header
    hdr_cells = table.rows[0].cells
    hdr_cells[0].text = 'No'
    hdr_cells[1].text = 'Kategori Fitur'
    hdr_cells[2].text = 'Jumlah'
    hdr_cells[3].text = 'Persentase'
    
    # Data
    data = [
        ('1', 'Moving Averages', '6', '14.29%'),
        ('2', 'Momentum Indicators', '6', '14.29%'),
        ('3', 'Volatility Indicators', '7', '16.67%'),
        ('4', 'Volume Indicators', '5', '11.90%'),
        ('5', 'Price Dynamics', '9', '21.43%'),
        ('6', 'Lag Features', '6', '14.29%'),
        ('7', 'Temporal Features', '3', '7.14%'),
    ]
    
    for i, (no, cat, jml, pct) in enumerate(data, 1):
        row_cells = table.rows[i].cells
        row_cells[0].text = no
        row_cells[1].text = cat
        row_cells[2].text = jml
        row_cells[3].text = pct
    
    # Total row
    total_cells = table.rows[8].cells
    total_cells[0].text = ''
    run = total_cells[1].paragraphs[0].add_run('TOTAL')
    run.bold = True
    run = total_cells[2].paragraphs[0].add_run('42')
    run.bold = True
    run = total_cells[3].paragraphs[0].add_run('100.00%')
    run.bold = True
    
    # ===== JUSTIFIKASI =====
    doc.add_heading('Justifikasi Pemilihan 42 Fitur', level=2)
    
    p = doc.add_paragraph()
    p.add_run('Pemilihan 42 fitur teknikal dalam penelitian ini didasarkan pada beberapa pertimbangan:').font.size = Pt(12)
    
    justifications = [
        ('Komprehensif', 'Mencakup semua aspek analisis teknikal (tren, momentum, volatilitas, volume, dan pola harga)'),
        ('Multi-Timeframe', 'Menggunakan berbagai periode waktu (10, 14, 20, 50, 200 hari) untuk menangkap pola jangka pendek hingga jangka panjang'),
        ('Komplementer', 'Setiap kategori fitur memberikan informasi yang berbeda dan saling melengkapi'),
        ('Validated', 'Indikator yang dipilih adalah indikator standar industri yang telah terbukti efektif dalam penelitian-penelitian sebelumnya'),
        ('Dimensionality', 'Jumlah 42 fitur optimal untuk dataset dengan 752 sampel (rasio sampel:fitur ≈ 18:1), menghindari curse of dimensionality'),
    ]
    
    for title, desc in justifications:
        p = doc.add_paragraph(style='List Number')
        run = p.add_run(f'{title}: ')
        run.bold = True
        run.font.size = Pt(12)
        p.add_run(desc).font.size = Pt(12)
    
    # Save document
    doc.save('DOKUMENTASI_42_FITUR_SKRIPSI.docx')
    print("✓ File DOKUMENTASI_42_FITUR_SKRIPSI.docx berhasil dibuat!")
    return doc

if __name__ == '__main__':
    create_42_features_doc()
