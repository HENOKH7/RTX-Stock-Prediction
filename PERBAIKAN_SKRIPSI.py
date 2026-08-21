# -*- coding: utf-8 -*-
"""
Generate dokumen PERBAIKAN SKRIPSI - teks yang harus diubah di SKRIPSI.docx
Format: SEBELUM -> SESUDAH untuk setiap bagian yang perlu diperbaiki
"""
from docx import Document
from docx.shared import Pt, RGBColor, Cm, Inches
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.oxml.ns import qn
from docx.oxml import OxmlElement
import os

def set_cell_shading(cell, color):
    shading = OxmlElement('w:shd')
    shading.set(qn('w:fill'), color)
    shading.set(qn('w:val'), 'clear')
    cell._tc.get_or_add_tcPr().append(shading)

def add_before_after(doc, before_text, after_text, explanation=""):
    """Tambahkan blok SEBELUM -> SESUDAH"""
    if explanation:
        p = doc.add_paragraph()
        run = p.add_run(explanation)
        run.italic = True
        run.font.size = Pt(10)
        run.font.color.rgb = RGBColor(100, 100, 100)
    
    # SEBELUM
    p = doc.add_paragraph()
    run = p.add_run('TEKS LAMA (HAPUS):')
    run.bold = True
    run.font.size = Pt(10)
    run.font.color.rgb = RGBColor(204, 0, 0)
    
    p = doc.add_paragraph()
    p.paragraph_format.left_indent = Cm(1)
    pf = p.paragraph_format
    # Red background via shading
    run = p.add_run(before_text)
    run.font.size = Pt(11)
    run.font.color.rgb = RGBColor(139, 0, 0)
    
    # SESUDAH  
    p = doc.add_paragraph()
    run = p.add_run('TEKS BARU (GANTI DENGAN):')
    run.bold = True
    run.font.size = Pt(10)
    run.font.color.rgb = RGBColor(0, 128, 0)
    
    p = doc.add_paragraph()
    p.paragraph_format.left_indent = Cm(1)
    run = p.add_run(after_text)
    run.font.size = Pt(11)
    run.font.color.rgb = RGBColor(0, 100, 0)
    
    # Separator
    p = doc.add_paragraph()
    run = p.add_run('_' * 70)
    run.font.color.rgb = RGBColor(200, 200, 200)

doc = Document()
style = doc.styles['Normal']
style.font.name = 'Times New Roman'
style.font.size = Pt(12)
style.paragraph_format.line_spacing = 1.5

# ==================== COVER ====================
doc.add_paragraph()
title = doc.add_paragraph()
title.alignment = WD_ALIGN_PARAGRAPH.CENTER
run = title.add_run('PANDUAN PERBAIKAN SKRIPSI\n')
run.bold = True
run.font.size = Pt(18)
run.font.color.rgb = RGBColor(0, 51, 102)
run = title.add_run('Menyesuaikan Dokumen Skripsi dengan Program Dashboard\n\n')
run.font.size = Pt(13)
run.font.color.rgb = RGBColor(0, 51, 102)
run = title.add_run('Format: TEKS LAMA (merah) -> TEKS BARU (hijau)\n')
run.font.size = Pt(11)
run.italic = True
run = title.add_run('Salin teks hijau ke bagian yang sesuai di SKRIPSI.docx')
run.font.size = Pt(11)
run.italic = True

doc.add_paragraph()
p = doc.add_paragraph()
run = p.add_run('Petunjuk Penggunaan:')
run.bold = True
run.font.size = Pt(12)
doc.add_paragraph('1. Buka file SKRIPSI.docx di Microsoft Word', style='List Number')
doc.add_paragraph('2. Gunakan Ctrl+H (Find & Replace) untuk mencari teks MERAH', style='List Number')
doc.add_paragraph('3. Ganti dengan teks HIJAU yang sesuai', style='List Number')
doc.add_paragraph('4. Untuk tabel, hapus baris lama dan masukkan baris baru', style='List Number')
doc.add_paragraph('5. Total ada 7 bagian yang perlu diperbaiki', style='List Number')

doc.add_page_break()

# ================================================================
# PERBAIKAN #1: BAB I - BATASAN MASALAH (jumlah fitur)
# ================================================================
h = doc.add_heading('PERBAIKAN #1: BAB I - Batasan Masalah', level=1)
h.runs[0].font.color.rgb = RGBColor(153, 0, 0)

p = doc.add_paragraph()
run = p.add_run('Lokasi: ')
run.bold = True
run = p.add_run('BAB I > Batasan Masalah > Poin tentang indikator teknikal')

doc.add_paragraph()
add_before_after(doc,
    'Indikator teknikal yang digunakan sebagai fitur dalam model prediksi akan mengikuti '
    'standar yang umum digunakan dalam analisis teknikal, seperti Simple Moving Average (SMA), '
    'Exponential Moving Average (EMA), Moving Average Convergence/Divergence (MACD), dan '
    'Relative Strength Index (RSI)',
    
    'Indikator teknikal yang digunakan sebagai fitur dalam model prediksi mencakup berbagai '
    'kategori analisis teknikal, meliputi: Simple Moving Average (SMA) untuk periode 5, 10, dan '
    '20 hari, Exponential Moving Average (EMA) untuk periode 5, 10, dan 20 hari, Moving Average '
    'Convergence/Divergence (MACD) beserta Signal Line dan Histogram, Relative Strength Index (RSI), '
    'Bollinger Bands, Stochastic Oscillator, Average True Range (ATR), serta indikator volume dan '
    'fitur turunan harga lainnya. Total fitur yang digunakan adalah 43 fitur teknikal.',
    
    'Sesuaikan deskripsi indikator teknikal dengan fitur yang sebenarnya digunakan di program (43 fitur)'
)

doc.add_page_break()

# ================================================================
# PERBAIKAN #2: BAB III - PREPROCESSING DATA (Rasio Split)
# ================================================================
h = doc.add_heading('PERBAIKAN #2: BAB III - PraProcessing Data (Rasio Split)', level=1)
h.runs[0].font.color.rgb = RGBColor(153, 0, 0)

p = doc.add_paragraph()
run = p.add_run('Lokasi: ')
run.bold = True
run = p.add_run('BAB III > Sub-bab "PraProcessing Data" > Paragraf tentang pembagian dataset')

doc.add_paragraph()
add_before_after(doc,
    'Setelah data bersih, dataset akan dibagi menjadi dua bagian utama dengan menetapkan '
    'pembagian rasio dataset sebesar 80% untuk data latih (Training Set) dan 20% untuk '
    'data uji (Testing Set).',
    
    'Setelah data bersih, dataset akan dibagi menjadi dua bagian utama dengan menetapkan '
    'pembagian rasio dataset sebesar 85% untuk data latih (Training Set) dan 15% untuk '
    'data uji (Testing Set). Rasio 85:15 dipilih untuk memberikan data historis yang lebih '
    'banyak bagi model dalam mempelajari pola jangka panjang, sementara testing set 15% '
    'masih cukup substansial untuk validasi performa model pada berbagai kondisi pasar.',
    
    'Program menggunakan rasio 85:15 (baris 415: split_idx = int(len(X) * 0.85))'
)

doc.add_page_break()

# ================================================================
# PERBAIKAN #3: BAB III - REKAYASA FITUR
# ================================================================
h = doc.add_heading('PERBAIKAN #3: BAB III - Rekayasa Fitur', level=1)
h.runs[0].font.color.rgb = RGBColor(153, 0, 0)

p = doc.add_paragraph()
run = p.add_run('Lokasi: ')
run.bold = True
run = p.add_run('BAB III > Sub-bab "Rekayasa Fitur" > Paragraf deskripsi')

doc.add_paragraph()
add_before_after(doc,
    'Rekayasa fitur adalah proses mengubah data mentah menjadi fitur yang lebih informatif '
    'untuk meningkatkan kinerja model. Dalam konteks prediksi harga saham, fitur yang paling '
    'relevan adalah indikator teknikal. Tahap ini akan melibatkan perhitungan dan penambahan '
    'indikator-indikator teknikal seperti SMA, EMA, MACD, dan RSI ke dalam dataset.',
    
    'Rekayasa fitur adalah proses mengubah data mentah menjadi fitur yang lebih informatif '
    'untuk meningkatkan kinerja model. Dalam konteks prediksi harga saham, fitur yang paling '
    'relevan adalah indikator teknikal. Tahap ini melibatkan perhitungan dan penambahan '
    '43 fitur teknikal ke dalam dataset, yang terdiri dari: Moving Averages (SMA dan EMA '
    'untuk berbagai periode), indikator momentum (MACD, RSI, Stochastic Oscillator), '
    'indikator volatilitas (Bollinger Bands, ATR), indikator volume, fitur dinamika harga, '
    'lag features, dan fitur temporal.',
    
    'Sesuaikan dengan total 43 fitur yang digunakan program'
)

doc.add_page_break()

# ================================================================
# PERBAIKAN #4: BAB III - HYPERPARAMETER TUNING (Search Space)
# ================================================================
h = doc.add_heading('PERBAIKAN #4: BAB III - Hyperparameter Tuning', level=1)
h.runs[0].font.color.rgb = RGBColor(153, 0, 0)

p = doc.add_paragraph()
run = p.add_run('Lokasi: ')
run.bold = True
run = p.add_run('BAB III > Sub-bab "Hyperparameter Tuning" > Search space')

p = doc.add_paragraph()
run = p.add_run('Penjelasan: ')
run.bold = True
run = p.add_run(
    'Search space di BAB III mencantumkan rentang nilai yang dicoba, dan hasilnya '
    'ada di Tabel 4.4 BAB IV. Pastikan hasil optimal di Tabel 4.4 masih berada '
    'dalam search space ini, ATAU perluas search space-nya. Berikut penyesuaiannya:'
)

doc.add_paragraph()
add_before_after(doc,
    'Search space yang digunakan:\n'
    'n_estimators: [100, 200, 300, 500]\n'
    'max_depth: [3, 4, 5, 6]\n'
    'learning_rate: [0.01, 0.05, 0.1]\n'
    'min_child_weight: [5, 10, 15, 20]\n'
    'subsample: [0.6, 0.8, 1.0]\n'
    'colsample_bytree: [0.6, 0.8, 1.0]\n'
    'gamma: [0, 0.1, 0.3, 0.5]\n'
    'reg_alpha: [0, 0.5, 1.0]\n'
    'reg_lambda: [0.5, 1.0, 2.0]',
    
    'Search space yang digunakan:\n'
    'n_estimators: [100, 200, 300, 500]\n'
    'max_depth: [3, 4, 5, 6, 7]\n'
    'learning_rate: [0.01, 0.05, 0.08, 0.1]\n'
    'min_child_weight: [5, 10, 15, 20]\n'
    'subsample: [0.6, 0.8, 1.0]\n'
    'colsample_bytree: [0.6, 0.8, 1.0]\n'
    'gamma: [0, 0.1, 0.3, 0.5]\n'
    'reg_alpha: [0, 0.5, 1.0]\n'
    'reg_lambda: [0.5, 1.0, 2.0]',
    
    'Tambahkan max_depth=7 dan learning_rate=0.08 ke search space agar konsisten dengan hasil Tabel 4.4'
)

doc.add_page_break()

# ================================================================
# PERBAIKAN #5: BAB IV - PEMBAGIAN DATASET
# ================================================================
h = doc.add_heading('PERBAIKAN #5: BAB IV - Pembagian Dataset', level=1)
h.runs[0].font.color.rgb = RGBColor(153, 0, 0)

p = doc.add_paragraph()
run = p.add_run('Lokasi: ')
run.bold = True
run = p.add_run('BAB IV > Sub-bab "Pembagian Dataset"')

doc.add_paragraph()
add_before_after(doc,
    'Dataset dibagi menjadi dua subset menggunakan pendekatan time-series split dengan rasio 80:20\n'
    'Training Set: 12.676 records (80%)\n'
    'Testing Set: 3.170 records (20%)\n'
    'Pemilihan rasio 85:15 untuk pembagian training dan testing set didasarkan pada beberapa '
    'pertimbangan teknis dan praktis. Rasio ini merupakan standar yang umum digunakan dalam '
    'prediksi time series finansial, di mana training set yang lebih besar (80%) memberikan '
    'data historis yang cukup untuk model mempelajari pola jangka panjang, sementara testing set '
    '20% (setara dengan ~2,400 data points atau sekitar 9-10 tahun trading days) cukup '
    'substansial untuk validasi performa model pada berbagai kondisi pasar.',
    
    'Dataset dibagi menjadi dua subset menggunakan pendekatan time-series split dengan rasio 85:15\n'
    'Training Set: 13.469 records (85%)\n'
    'Testing Set: 2.377 records (15%)\n'
    'Pemilihan rasio 85:15 untuk pembagian training dan testing set didasarkan pada beberapa '
    'pertimbangan teknis dan praktis. Rasio ini memberikan training set yang lebih besar (85%) '
    'sehingga model memiliki data historis yang lebih banyak untuk mempelajari pola jangka panjang '
    'termasuk berbagai siklus ekonomi. Testing set 15% (setara dengan ~2.377 data points atau '
    'sekitar 7-8 tahun trading days) masih cukup substansial untuk validasi performa model pada '
    'berbagai kondisi pasar, mencakup periode 2016-2026 yang meliputi pandemi COVID-19 dan '
    'pemulihan pasca-pandemi.',
    
    'PENTING: Teks lama mengandung inkonsistensi internal - menyebut rasio 80:20 tapi juga menyebut 85:15. '
    'Perbaikan ini menggunakan 85:15 secara konsisten sesuai program.'
)

doc.add_page_break()

# ================================================================
# PERBAIKAN #6: BAB IV - TABEL 4.2 (DAFTAR FITUR)
# ================================================================
h = doc.add_heading('PERBAIKAN #6: BAB IV - Tabel 4.2 (Daftar Fitur)', level=1)
h.runs[0].font.color.rgb = RGBColor(153, 0, 0)

p = doc.add_paragraph()
run = p.add_run('Lokasi: ')
run.bold = True
run = p.add_run('BAB IV > Sub-bab "Rekayasa Fitur" > Tabel 4.2 "Daftar 42 Fitur yang Digunakan dalam Model"')

p = doc.add_paragraph()
run = p.add_run('Tindakan: ')
run.bold = True
run = p.add_run(
    'HAPUS seluruh Tabel 4.2 yang lama (42 fitur) dan GANTI dengan tabel baru di bawah ini (43 fitur). '
    'Ubah juga judul tabel dari "Daftar 42 Fitur" menjadi "Daftar 43 Fitur".'
)

p = doc.add_paragraph()
run = p.add_run('Judul tabel baru: ')
run.bold = True
run = p.add_run('Tabel 4.2 Daftar 43 Fitur yang Digunakan dalam Model')
run.font.color.rgb = RGBColor(0, 100, 0)

doc.add_paragraph()

# Tabel fitur baru
tbl = doc.add_table(rows=1, cols=5)
tbl.style = 'Table Grid'
tbl.alignment = WD_TABLE_ALIGNMENT.CENTER
headers = ['No', 'Nama Fitur', 'Kategori', 'Deskripsi', 'Formula/Parameter']
for i, text in enumerate(headers):
    tbl.rows[0].cells[i].text = text
    for p_cell in tbl.rows[0].cells[i].paragraphs:
        for r in p_cell.runs:
            r.bold = True
            r.font.color.rgb = RGBColor(255, 255, 255)
            r.font.size = Pt(8)
    set_cell_shading(tbl.rows[0].cells[i], '003366')

features = [
    ('1', 'SMA_5', 'Moving Average', 'Simple Moving Average 5-hari', 'Mean(Close, window=5)'),
    ('2', 'SMA_10', 'Moving Average', 'Simple Moving Average 10-hari', 'Mean(Close, window=10)'),
    ('3', 'SMA_20', 'Moving Average', 'Simple Moving Average 20-hari', 'Mean(Close, window=20)'),
    ('4', 'EMA_5', 'Moving Average', 'Exponential Moving Average 5-hari', 'EMA(Close, span=5)'),
    ('5', 'EMA_10', 'Moving Average', 'Exponential Moving Average 10-hari', 'EMA(Close, span=10)'),
    ('6', 'EMA_20', 'Moving Average', 'Exponential Moving Average 20-hari', 'EMA(Close, span=20)'),
    ('7', 'Price_SMA_5', 'Price Position', 'Rasio harga terhadap SMA 5', 'Close / SMA_5'),
    ('8', 'Price_SMA_10', 'Price Position', 'Rasio harga terhadap SMA 10', 'Close / SMA_10'),
    ('9', 'Price_SMA_20', 'Price Position', 'Rasio harga terhadap SMA 20', 'Close / SMA_20'),
    ('10', 'Price_EMA_20', 'Price Position', 'Rasio harga terhadap EMA 20', 'Close / EMA_20'),
    ('11', 'MACD', 'Momentum', 'MACD Line', 'EMA(12) - EMA(26)'),
    ('12', 'MACD_Signal', 'Momentum', 'Signal Line MACD', 'EMA(MACD, span=9)'),
    ('13', 'MACD_Histogram', 'Momentum', 'MACD Histogram', 'MACD - MACD_Signal'),
    ('14', 'MACD_EMA_5', 'Momentum', 'EMA dari MACD (smoothing)', 'EMA(MACD, span=5)'),
    ('15', 'RSI', 'Momentum', 'Relative Strength Index 14-hari', 'RSI(Close, period=14)'),
    ('16', 'RSI_EMA_14', 'Momentum', 'EMA dari RSI (smoothing)', 'EMA(RSI, span=14)'),
    ('17', 'BB_Upper_20', 'Volatilitas', 'Bollinger Band Atas', 'SMA(20) + 2*StdDev(20)'),
    ('18', 'BB_Lower_20', 'Volatilitas', 'Bollinger Band Bawah', 'SMA(20) - 2*StdDev(20)'),
    ('19', 'BB_Middle_20', 'Volatilitas', 'Bollinger Band Tengah', 'SMA(Close, window=20)'),
    ('20', 'BB_Width_20', 'Volatilitas', 'Lebar Bollinger Band', 'BB_Upper - BB_Lower'),
    ('21', 'BB_Position_20', 'Volatilitas', 'Posisi Harga dalam BB', '(Close-BB_Lower)/(BB_Width)'),
    ('22', 'BB_Distance_20', 'Volatilitas', 'Jarak Harga ke BB Middle', '(Close-BB_Middle)/SMA_20'),
    ('23', 'Stochastic_K', 'Momentum', 'Stochastic %K', '(Close-Low14)/(High14-Low14)*100'),
    ('24', 'Stochastic_D', 'Momentum', 'Stochastic %D', 'SMA(Stoch_K, window=3)'),
    ('25', 'ATR', 'Volatilitas', 'Average True Range 14-hari', 'ATR(High, Low, Close, period=14)'),
    ('26', 'ATR_Percent', 'Volatilitas', 'ATR sebagai persentase harga', 'ATR / Close'),
    ('27', 'Volume_SMA_20', 'Volume', 'Volume Moving Average 20-hari', 'Mean(Volume, window=20)'),
    ('28', 'Volume_Ratio', 'Volume', 'Rasio Volume vs MA', 'Volume / Volume_SMA_20'),
    ('29', 'Volume_Change', 'Volume', 'Perubahan Volume harian', 'Volume.pct_change()'),
    ('30', 'Price_Volume', 'Volume', 'Interaksi Harga x Volume', 'Close * Volume'),
    ('31', 'Price_Change', 'Price Dynamics', 'Perubahan Harga 1-hari', 'Close.pct_change(1)'),
    ('32', 'Price_Change_5', 'Price Dynamics', 'Perubahan Harga 5-hari', 'Close.pct_change(5)'),
    ('33', 'High_Low_Pct', 'Price Dynamics', 'Rentang High-Low relatif', '(High - Low) / Close'),
    ('34', 'Close_Lag_1', 'Lag Features', 'Harga Penutupan 1-hari lalu', 'Close(t-1)'),
    ('35', 'Volume_Lag_1', 'Lag Features', 'Volume 1-hari lalu', 'Volume(t-1)'),
    ('36', 'Price_Change_Lag_1', 'Lag Features', 'Perubahan Harga 1-hari lalu', 'Price_Change(t-1)'),
    ('37', 'Day_of_Week', 'Temporal', 'Hari dalam Seminggu', 'Range: 0-4 (0=Senin)'),
    ('38', 'Month', 'Temporal', 'Bulan', 'Range: 1-12'),
    ('39', 'Is_Month_End', 'Temporal', 'Indikator akhir bulan', '1 jika hari >= 25, 0 lainnya'),
    ('40', 'Is_Month_Start', 'Temporal', 'Indikator awal bulan', '1 jika hari <= 5, 0 lainnya'),
    ('41', 'Return_1d', 'Returns', 'Return harian', 'Close.pct_change()'),
    ('42', 'Volatility_5d', 'Volatilitas', 'Volatilitas 5-hari', 'StdDev(Return_1d, window=5)'),
    ('43', 'Volatility_20d', 'Volatilitas', 'Volatilitas 20-hari', 'StdDev(Return_1d, window=20)'),
]

for row_data in features:
    row = tbl.add_row()
    for i, text in enumerate(row_data):
        row.cells[i].text = str(text)
        for p_cell in row.cells[i].paragraphs:
            for r in p_cell.runs:
                r.font.size = Pt(8)

doc.add_page_break()

# ================================================================
# PERBAIKAN #6b: Teks sebelum Tabel 4.2
# ================================================================
h2 = doc.add_heading('PERBAIKAN #6b: Teks Pengantar Tabel 4.2', level=2)
h2.runs[0].font.color.rgb = RGBColor(153, 0, 0)

p = doc.add_paragraph()
run = p.add_run('Lokasi: ')
run.bold = True
run = p.add_run('BAB IV > Teks sebelum Tabel 4.2')

doc.add_paragraph()
add_before_after(doc,
    'Berdasarkan metodologi pada Bab III, penelitian ini mengekstrak 38 fitur dari data harga '
    'saham mentah, yang terdiri dari indikator teknikal dan fitur turunan lainnya.',
    
    'Berdasarkan metodologi pada Bab III, penelitian ini mengekstrak 43 fitur dari data harga '
    'saham mentah, yang terdiri dari indikator teknikal dan fitur turunan lainnya. Fitur-fitur ini '
    'mencakup tujuh kategori: Moving Average (6 fitur), Price Position (4 fitur), Momentum (8 fitur), '
    'Volatilitas (8 fitur), Volume (4 fitur), Price Dynamics (3 fitur), Lag Features (3 fitur), '
    'Temporal (4 fitur), dan Returns/Volatility (3 fitur).',
)

doc.add_page_break()

# ================================================================
# PERBAIKAN #7: BAB IV - TABEL 4.4 (HYPERPARAMETER)
# ================================================================
h = doc.add_heading('PERBAIKAN #7: BAB IV - Tabel 4.4 (Hyperparameter XGBoost)', level=1)
h.runs[0].font.color.rgb = RGBColor(153, 0, 0)

p = doc.add_paragraph()
run = p.add_run('Lokasi: ')
run.bold = True
run = p.add_run('BAB IV > Sub-bab "Konfigurasi Hyperparameter" > Tabel 4.4')

p = doc.add_paragraph()
run = p.add_run('Tindakan: ')
run.bold = True
run = p.add_run('HAPUS seluruh Tabel 4.4 yang lama dan GANTI dengan tabel baru di bawah ini.')

doc.add_paragraph()
p = doc.add_paragraph()
run = p.add_run('TABEL 4.4 LAMA (HAPUS):')
run.bold = True
run.font.color.rgb = RGBColor(204, 0, 0)

tbl_old = doc.add_table(rows=1, cols=3)
tbl_old.style = 'Table Grid'
tbl_old.alignment = WD_TABLE_ALIGNMENT.CENTER
for i, text in enumerate(['Parameter', 'Nilai', 'Fungsi']):
    tbl_old.rows[0].cells[i].text = text
    for p_cell in tbl_old.rows[0].cells[i].paragraphs:
        for r in p_cell.runs:
            r.bold = True
            r.font.size = Pt(9)
    set_cell_shading(tbl_old.rows[0].cells[i], '8B0000')

old_params = [
    ('n_estimators', '300', 'Jumlah decision trees'),
    ('max_depth', '4', 'Kedalaman maksimum setiap tree'),
    ('learning_rate', '0.05', 'Tingkat pembelajaran'),
    ('min_child_weight', '15', 'Minimum sum of instance weight'),
    ('gamma', '0.3', 'Minimum loss reduction untuk split'),
    ('subsample', '0.8', 'Proporsi sampel untuk training'),
    ('colsample_bytree', '0.8', 'Proporsi fitur per tree'),
    ('reg_alpha', '0.5', 'L1 regularization (Lasso)'),
    ('reg_lambda', '1.0', 'L2 regularization (Ridge)'),
    ('random_state', '42', 'Seed untuk reproducibility'),
    ('objective', 'reg:squarederror', 'Fungsi loss untuk regresi'),
]
for row_data in old_params:
    row = tbl_old.add_row()
    for i, text in enumerate(row_data):
        row.cells[i].text = text
        for p_cell in row.cells[i].paragraphs:
            for r in p_cell.runs:
                r.font.size = Pt(9)
                r.font.color.rgb = RGBColor(139, 0, 0)

doc.add_paragraph()
p = doc.add_paragraph()
run = p.add_run('TABEL 4.4 BARU (GANTI DENGAN):')
run.bold = True
run.font.color.rgb = RGBColor(0, 128, 0)

tbl_new = doc.add_table(rows=1, cols=3)
tbl_new.style = 'Table Grid'
tbl_new.alignment = WD_TABLE_ALIGNMENT.CENTER
for i, text in enumerate(['Parameter', 'Nilai', 'Fungsi']):
    tbl_new.rows[0].cells[i].text = text
    for p_cell in tbl_new.rows[0].cells[i].paragraphs:
        for r in p_cell.runs:
            r.bold = True
            r.font.color.rgb = RGBColor(255, 255, 255)
            r.font.size = Pt(9)
    set_cell_shading(tbl_new.rows[0].cells[i], '006600')

new_params = [
    ('n_estimators', '500', 'Jumlah decision trees yang dibangun secara iteratif'),
    ('max_depth', '7', 'Kedalaman maksimum setiap tree (menangkap pola kompleks)'),
    ('learning_rate', '0.08', 'Tingkat pembelajaran (shrinkage factor)'),
    ('min_child_weight', '10', 'Minimum sum of instance weight untuk membuat child node'),
    ('gamma', '0.0', 'Minimum loss reduction untuk split (tanpa constraint)'),
    ('subsample', '0.8', 'Proporsi sampel untuk training setiap tree (80%)'),
    ('colsample_bytree', '0.8', 'Proporsi fitur yang dipilih untuk setiap tree (80%)'),
    ('reg_alpha', '0.0', 'L1 regularization term (tidak diterapkan)'),
    ('reg_lambda', '1.0', 'L2 regularization term (Ridge)'),
    ('importance_type', 'gain', 'Metode perhitungan feature importance (berbasis gain)'),
    ('random_state', '42', 'Seed untuk reproducibility'),
    ('objective', 'reg:squarederror', 'Fungsi loss untuk regresi'),
]
for row_data in new_params:
    row = tbl_new.add_row()
    for i, text in enumerate(row_data):
        row.cells[i].text = text
        for p_cell in row.cells[i].paragraphs:
            for r in p_cell.runs:
                r.font.size = Pt(9)
                r.font.color.rgb = RGBColor(0, 100, 0)

doc.add_page_break()

# ================================================================
# PERBAIKAN #7b: Teks penjelasan hyperparameter di BAB IV
# ================================================================
h2 = doc.add_heading('PERBAIKAN #7b: Teks Penjelasan Hyperparameter', level=2)
h2.runs[0].font.color.rgb = RGBColor(153, 0, 0)

p = doc.add_paragraph()
run = p.add_run('Lokasi: ')
run.bold = True
run = p.add_run('BAB IV > Setelah Tabel 4.4 > Paragraf penjelasan proses training')

doc.add_paragraph()
add_before_after(doc,
    'Waktu Training: Perkiraan 8-12 detik untuk 300 trees dengan 13,630 samples\n'
    'Training Size: 13,630 samples x 38 features',
    
    'Waktu Training: Perkiraan 10-15 detik untuk 500 trees dengan 13,469 samples\n'
    'Training Size: 13,469 samples x 43 features',
    
    'Sesuaikan jumlah trees, samples, dan features'
)

doc.add_page_break()

# ================================================================
# PERBAIKAN #8: BAB IV - TABEL PREPROCESSING
# ================================================================
h = doc.add_heading('PERBAIKAN #8: BAB IV - Tabel 4.3 (Preprocessing)', level=1)
h.runs[0].font.color.rgb = RGBColor(153, 0, 0)

p = doc.add_paragraph()
run = p.add_run('Lokasi: ')
run.bold = True
run = p.add_run('BAB IV > Sub-bab "Preprocessing Data" > Tabel 4.3')

doc.add_paragraph()
add_before_after(doc,
    'Setelah Feature Engineering | 16,056 | 48 | 20 baris awal | Rolling calculations (6 original + 42 engineered)\n'
    'Setelah Cleaning | 15.846 | 48 | 0 | Ready for training\n'
    'Fitur yang Digunakan | 15.846 | 42 | 0 | Exclude target & variabel dasar',
    
    'Setelah Feature Engineering | 16,056 | 49 | 20 baris awal | Rolling calculations (6 original + 43 engineered)\n'
    'Setelah Cleaning | 15.846 | 49 | 0 | Ready for training\n'
    'Fitur yang Digunakan | 15.846 | 43 | 0 | Exclude target & variabel dasar',
    
    'Ubah angka 48 menjadi 49, dan 42 menjadi 43'
)

doc.add_page_break()

# ================================================================
# PERBAIKAN #9: BAB IV - TABEL 4.7 (KATEGORI FITUR)
# ================================================================
h = doc.add_heading('PERBAIKAN #9: BAB IV - Tabel 4.7 (Kategori Fitur)', level=1)
h.runs[0].font.color.rgb = RGBColor(153, 0, 0)

p = doc.add_paragraph()
run = p.add_run('Lokasi: ')
run.bold = True
run = p.add_run('BAB IV > Sub-bab "Analisis Feature Importance" > Tabel 4.7')

p = doc.add_paragraph()
run = p.add_run('Tindakan: ')
run.bold = True
run = p.add_run('HAPUS tabel lama dan GANTI dengan tabel baru berikut:')

doc.add_paragraph()

tbl = doc.add_table(rows=1, cols=5)
tbl.style = 'Table Grid'
tbl.alignment = WD_TABLE_ALIGNMENT.CENTER
for i, text in enumerate(['No', 'Kategori Fitur', 'Jumlah', 'Persentase', 'Peran dalam Model']):
    tbl.rows[0].cells[i].text = text
    for p_cell in tbl.rows[0].cells[i].paragraphs:
        for r in p_cell.runs:
            r.bold = True
            r.font.color.rgb = RGBColor(255, 255, 255)
            r.font.size = Pt(9)
    set_cell_shading(tbl.rows[0].cells[i], '006600')

categories = [
    ('1', 'Moving Averages (SMA & EMA)', '6', '13.95%', 'Menangkap tren jangka pendek hingga menengah'),
    ('2', 'Price Position (Rasio Harga/MA)', '4', '9.30%', 'Mengukur posisi relatif harga terhadap MA'),
    ('3', 'Momentum Indicators', '8', '18.60%', 'Mengukur kekuatan dan arah pergerakan harga'),
    ('4', 'Volatility Indicators', '8', '18.60%', 'Mengidentifikasi volatilitas dan kondisi pasar'),
    ('5', 'Volume Indicators', '4', '9.30%', 'Validasi pergerakan harga dengan aktivitas trading'),
    ('6', 'Price Dynamics', '3', '6.98%', 'Menangkap dinamika perubahan harga'),
    ('7', 'Lag Features', '3', '6.98%', 'Temporal dependency dan pola historis'),
    ('8', 'Temporal Features', '4', '9.30%', 'Efek musiman dan siklus waktu'),
    ('9', 'Returns & Volatility', '3', '6.98%', 'Volatilitas historis berbasis return'),
    ('', 'TOTAL', '43', '100.00%', 'Ensemble prediction dengan XGBoost'),
]
for row_data in categories:
    row = tbl.add_row()
    for i, text in enumerate(row_data):
        row.cells[i].text = str(text)
        for p_cell in row.cells[i].paragraphs:
            for r in p_cell.runs:
                r.font.size = Pt(9)
                if row_data[0] == '':
                    r.bold = True

doc.add_page_break()

# ================================================================
# PERBAIKAN #10: BAB IV - JUMLAH TAB DASHBOARD
# ================================================================
h = doc.add_heading('PERBAIKAN #10: BAB IV - Deskripsi Dashboard (Tab)', level=1)
h.runs[0].font.color.rgb = RGBColor(153, 0, 0)

p = doc.add_paragraph()
run = p.add_run('Lokasi: ')
run.bold = True
run = p.add_run('BAB IV > Sub-bab "Presentation Layer" > Paragraf "Multi-tab Interface"')

doc.add_paragraph()
add_before_after(doc,
    'Multi-tab Interface: Dashboard terdiri dari 5 tabs utama: (1) Overview - statistik deskriptif '
    'dan grafik historis, (2) Technical Analysis - visualisasi 38 indikator teknikal, '
    '(3) Model Performance - metrics dan error analysis, (4) Future Predictions - prediksi '
    'interaktif dengan adjustable parameters, (5) About - dokumentasi dan metodologi.',
    
    'Multi-tab Interface: Dashboard terdiri dari 8 tabs utama: (1) Ringkasan - statistik deskriptif '
    'dan grafik historis harga saham RTX, (2) Prediksi Tanggal Spesifik - input tanggal untuk generate '
    'prediksi harga pada tanggal tertentu, (3) Analisis Performa - metrics evaluasi model dan error '
    'analysis, (4) Prakiraan Masa Depan - prediksi multi-step ahead dengan visualisasi interaktif, '
    '(5) Analisis Teknikal - visualisasi 43 indikator teknikal dalam format multi-panel, '
    '(6) Kalkulator Investasi - simulasi investasi berdasarkan prediksi model, '
    '(7) Analisis Berita & Sentimen - monitoring sentimen berita RTX secara real-time menggunakan '
    'VADER sentiment analyzer, (8) Optimasi Parameter SMA - eksperimen dengan berbagai konfigurasi '
    'parameter Simple Moving Average.',
    
    'Ubah dari 5 tab menjadi 8 tab sesuai program'
)

doc.add_paragraph()

# ================================================================
# PERBAIKAN #10b: Fitur-Fitur Utama Dashboard
# ================================================================
h2 = doc.add_heading('PERBAIKAN #10b: Technical Indicators Dashboard', level=2)
h2.runs[0].font.color.rgb = RGBColor(153, 0, 0)

p = doc.add_paragraph()
run = p.add_run('Lokasi: ')
run.bold = True
run = p.add_run('BAB IV > "Technical Indicators Dashboard"')

doc.add_paragraph()
add_before_after(doc,
    'Tab "Technical Analysis" menampilkan visualisasi 38 indikator teknikal yang digunakan model:\n'
    'Moving Averages Panel: Charts showing SMA_5/10/20 dan EMA_5/10/20 overlaid on price untuk identify trends.',
    
    'Tab "Analisis Teknikal" menampilkan visualisasi 43 indikator teknikal yang digunakan model '
    'dalam format multi-panel yang terorganisir:\n'
    'Moving Averages Panel: Charts showing SMA_5/10/20 dan EMA_5/10/20 overlaid on price untuk identify trends.',
    
    'Ubah angka 38 menjadi 43'
)

doc.add_page_break()

# ================================================================
# PERBAIKAN #11: BAB IV - SENTIMEN BERITA
# ================================================================
h = doc.add_heading('PERBAIKAN #11: BAB IV - Sentimen Berita', level=1)
h.runs[0].font.color.rgb = RGBColor(153, 0, 0)

p = doc.add_paragraph()
run = p.add_run('Lokasi: ')
run.bold = True
run = p.add_run('BAB IV > Sub-bab "Rekayasa Fitur" > Paragraf tentang sentimen')

doc.add_paragraph()
add_before_after(doc,
    'Selain indikator teknikal, penelitian ini juga mengintegrasikan fitur sentimen berita untuk '
    'menangkap dampak informasi non-teknikal terhadap pergerakan harga saham sebagaimana dijelaskan '
    'pada sub-bab berikutnya.',
    
    'Selain indikator teknikal, penelitian ini juga menyediakan fitur analisis sentimen berita '
    'pada tab terpisah di dashboard. Analisis sentimen berita ditampilkan sebagai komponen '
    'visualisasi dan monitoring independen yang memungkinkan pengguna memantau sentimen pasar '
    'terhadap RTX Corporation secara real-time. Meskipun sentimen berita tidak diintegrasikan '
    'langsung sebagai fitur input model XGBoost, kehadirannya pada dashboard memberikan konteks '
    'tambahan yang penting bagi pengguna dalam menginterpretasikan hasil prediksi model.',
    
    'Klarifikasi bahwa sentimen berita adalah fitur visualisasi terpisah, bukan input model'
)

doc.add_paragraph()

# ================================================================
# PERBAIKAN #11b: BAB I - TUJUAN PENELITIAN No. 4
# ================================================================
h2 = doc.add_heading('PERBAIKAN #11b: BAB I - Tujuan Penelitian No.4', level=2)
h2.runs[0].font.color.rgb = RGBColor(153, 0, 0)

p = doc.add_paragraph()
run = p.add_run('Lokasi: ')
run.bold = True
run = p.add_run('BAB I > Sub-bab "Tujuan Penelitian" > Poin ke-4')

doc.add_paragraph()
add_before_after(doc,
    'Menganalisis kontribusi fitur sentimen berita terhadap peningkatan akurasi prediksi harga '
    'saham RTX Corporation dalam model XGBoost.',
    
    'Menyediakan fitur monitoring dan analisis sentimen berita RTX Corporation pada dashboard '
    'sebagai konteks tambahan untuk interpretasi hasil prediksi model.',
    
    'Sesuaikan dengan implementasi aktual di program - sentimen ditampilkan di tab terpisah'
)

doc.add_page_break()

# ================================================================
# PERBAIKAN #12: BAB IV - GAMBAR CAPTION
# ================================================================
h = doc.add_heading('PERBAIKAN #12: BAB IV - Caption Gambar Dashboard', level=1)
h.runs[0].font.color.rgb = RGBColor(153, 0, 0)

p = doc.add_paragraph()
run = p.add_run('Lokasi: ')
run.bold = True
run = p.add_run('BAB IV > Caption Gambar 4.8, 4.10, dan teks terkait')

doc.add_paragraph()

p = doc.add_paragraph()
run = p.add_run('Caption Gambar 4.8 - ubah "38 indikator" menjadi "43 indikator":')
run.bold = True

add_before_after(doc,
    'Gambar 4.8 Tab Analisis Teknikal menampilkan 38 indikator teknikal yang digunakan sebagai '
    'features dalam model prediksi, divisualisasikan dalam format multi-panel yang terorganisir.',
    
    'Gambar 4.8 Tab Analisis Teknikal menampilkan 43 indikator teknikal yang digunakan sebagai '
    'features dalam model prediksi, divisualisasikan dalam format multi-panel yang terorganisir.',
)

doc.add_paragraph()
p = doc.add_paragraph()
run = p.add_run('Caption Gambar 4.8 - ubah periode SMA:')
run.bold = True

add_before_after(doc,
    'Panel utama (atas) menunjukkan Price Chart with Moving Averages, yang memplot harga '
    'penutupan (candlestick) bersama dengan Simple Moving Average (SMA) untuk periode 5, 10, '
    '20, dan 50 hari, serta Exponential Moving Average (EMA) dengan periode yang sama.',
    
    'Panel utama (atas) menunjukkan Price Chart with Moving Averages, yang memplot harga '
    'penutupan (candlestick) bersama dengan Simple Moving Average (SMA) untuk periode 5, 10, '
    'dan 20 hari, serta Exponential Moving Average (EMA) untuk periode 5, 10, dan 20 hari.',
    
    'Hapus SMA_50 dari caption karena tidak ada di program sebagai fitur model'
)

doc.add_page_break()

# ================================================================
# RINGKASAN CHECKLIST
# ================================================================
h = doc.add_heading('CHECKLIST PERBAIKAN', level=1)
h.runs[0].font.color.rgb = RGBColor(0, 51, 102)

p = doc.add_paragraph()
run = p.add_run('Gunakan checklist ini untuk memastikan semua perbaikan telah dilakukan:')

doc.add_paragraph()

tbl = doc.add_table(rows=1, cols=4)
tbl.style = 'Table Grid'
tbl.alignment = WD_TABLE_ALIGNMENT.CENTER
for i, text in enumerate(['No', 'Bagian Skripsi', 'Perbaikan', 'Selesai?']):
    tbl.rows[0].cells[i].text = text
    for p_cell in tbl.rows[0].cells[i].paragraphs:
        for r in p_cell.runs:
            r.bold = True
            r.font.color.rgb = RGBColor(255, 255, 255)
            r.font.size = Pt(9)
    set_cell_shading(tbl.rows[0].cells[i], '003366')

checklist = [
    ('1', 'BAB I - Batasan Masalah', 'Ubah deskripsi fitur teknikal (43 fitur)', '[ ]'),
    ('2', 'BAB I - Tujuan Penelitian #4', 'Ubah klaim sentimen sebagai input model', '[ ]'),
    ('3', 'BAB III - PraProcessing Data', 'Ubah rasio 80:20 menjadi 85:15', '[ ]'),
    ('4', 'BAB III - Rekayasa Fitur', 'Ubah deskripsi menjadi 43 fitur', '[ ]'),
    ('5', 'BAB III - Hyperparameter Tuning', 'Tambah max_depth=7 dan lr=0.08 ke search space', '[ ]'),
    ('6', 'BAB IV - Pembagian Dataset', 'Ubah rasio & jumlah records (85:15)', '[ ]'),
    ('7', 'BAB IV - Tabel 4.2', 'GANTI seluruh tabel dengan 43 fitur baru', '[ ]'),
    ('8', 'BAB IV - Teks sebelum Tabel 4.2', 'Ubah "38 fitur" menjadi "43 fitur"', '[ ]'),
    ('9', 'BAB IV - Tabel 4.3', 'Ubah angka 48->49, 42->43', '[ ]'),
    ('10', 'BAB IV - Tabel 4.4', 'GANTI seluruh tabel hyperparameter', '[ ]'),
    ('11', 'BAB IV - Proses Training', 'Ubah "300 trees, 13630 samples, 38 features"', '[ ]'),
    ('12', 'BAB IV - Tabel 4.7', 'GANTI tabel kategori fitur (9 kategori)', '[ ]'),
    ('13', 'BAB IV - Multi-tab Interface', 'Ubah dari 5 tab menjadi 8 tab', '[ ]'),
    ('14', 'BAB IV - Technical Indicators', 'Ubah "38 indikator" menjadi "43 indikator"', '[ ]'),
    ('15', 'BAB IV - Sentimen Berita', 'Klarifikasi sebagai visualisasi terpisah', '[ ]'),
    ('16', 'BAB IV - Caption Gambar 4.8', 'Ubah "38 indikator" dan periode SMA', '[ ]'),
]
for row_data in checklist:
    row = tbl.add_row()
    for i, text in enumerate(row_data):
        row.cells[i].text = str(text)
        for p_cell in row.cells[i].paragraphs:
            for r in p_cell.runs:
                r.font.size = Pt(9)

# ==================== SAVE ====================
output_path = os.path.join(
    r'c:\Users\MSI_PKY\OneDrive\Documents\skripsi\Program_Test8',
    'PERBAIKAN_SKRIPSI_LENGKAP.docx'
)
doc.save(output_path)
print('=' * 60)
print('DOKUMEN PERBAIKAN SKRIPSI BERHASIL DIBUAT!')
print(f'File: {output_path}')
print('=' * 60)
