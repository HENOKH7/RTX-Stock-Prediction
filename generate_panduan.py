"""
Script untuk generate PANDUAN_UJIAN_HASIL_SKRIPSI.docx
"""
from docx import Document
from docx.shared import Pt, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH

doc = Document()

# ===== STYLES =====
style = doc.styles['Normal']
font = style.font
font.name = 'Times New Roman'
font.size = Pt(12)

# ===================== COVER =====================
doc.add_paragraph('')
doc.add_paragraph('')
p = doc.add_paragraph()
p.alignment = WD_ALIGN_PARAGRAPH.CENTER
r = p.add_run('PANDUAN PERSIAPAN UJIAN HASIL SKRIPSI')
r.bold = True
r.font.size = Pt(18)
r.font.color.rgb = RGBColor(0, 51, 102)

doc.add_paragraph('')

p = doc.add_paragraph()
p.alignment = WD_ALIGN_PARAGRAPH.CENTER
r = p.add_run(
    'Penerapan Algoritma XGBoost untuk Deteksi Pola dan\n'
    'Prediksi Harga Saham RTX Corporation (RTX)\n'
    'dalam Konteks Analisis Pasar'
)
r.bold = True
r.font.size = Pt(14)

doc.add_paragraph('')

p = doc.add_paragraph()
p.alignment = WD_ALIGN_PARAGRAPH.CENTER
r = p.add_run(
    'Michael Henokh \u2014 213030503111\n'
    'Teknik Informatika \u2014 Universitas Palangka Raya'
)
r.font.size = Pt(12)

doc.add_paragraph('')
p = doc.add_paragraph()
p.alignment = WD_ALIGN_PARAGRAPH.CENTER
r = p.add_run(
    'Dokumen ini berisi ringkasan lengkap penelitian,\n'
    'peta alur program, dan prediksi pertanyaan penguji'
)
r.italic = True
r.font.size = Pt(11)

doc.add_page_break()

# ===================== DAFTAR ISI =====================
doc.add_heading('DAFTAR ISI', level=1)
toc_items = [
    '1. Ringkasan Penelitian',
    '2. Peta Alur Program (Kode)',
    '3. Data & Preprocessing',
    '4. Feature Engineering (43 Fitur)',
    '5. Model XGBoost & Hyperparameter',
    '6. Hasil Evaluasi & Interpretasi',
    '7. Dashboard Streamlit',
    '8. Kekuatan & Kelemahan Penelitian',
    '9. Pertanyaan Penguji & Jawaban (14 Soal)',
    '10. Cheat Sheet Ujian',
]
for item in toc_items:
    doc.add_paragraph(item)

doc.add_page_break()

# =====================================================================
# BAGIAN 1: RINGKASAN PENELITIAN
# =====================================================================
doc.add_heading('1. RINGKASAN PENELITIAN', level=1)

doc.add_heading('1.1 Identitas Penelitian', level=2)
table = doc.add_table(rows=7, cols=2, style='Light Shading Accent 1')
data_id = [
    ('Judul', 'Penerapan Algoritma XGBoost untuk Deteksi Pola dan Prediksi '
              'Harga Saham RTX Corporation (RTX) dalam Konteks Analisis Pasar'),
    ('Penulis', 'Michael Henokh (213030503111)'),
    ('Program Studi', 'Teknik Informatika, Fakultas Teknik, '
                      'Universitas Palangka Raya'),
    ('Algoritma', 'XGBoost (Extreme Gradient Boosting) \u2014 Regresi'),
    ('Objek Penelitian', 'RTX Corporation \u2014 Perusahaan Aerospace & Defense '
                         '(Fortune 100)'),
    ('Data', 'Yahoo Finance API: 2 April 1962 \u2013 15 Januari 2026 '
             '(63+ tahun, ~15.846 records)'),
    ('Output', 'Model prediksi harga saham + Dashboard Streamlit '
               'interaktif (8 tab)'),
]
for i, (k, v) in enumerate(data_id):
    table.rows[i].cells[0].text = k
    table.rows[i].cells[1].text = v

doc.add_paragraph('')

doc.add_heading('1.2 Rumusan Masalah', level=2)
doc.add_paragraph(
    'Seberapa akurat algoritma XGBoost dalam memprediksi harga saham '
    'RTX Corporation menggunakan indikator teknikal sebagai fitur utama '
    'dalam konteks analisis pasar?'
)

doc.add_heading('1.3 Tujuan Penelitian (5 Tujuan)', level=2)
goals = [
    'Menerapkan XGBoost untuk mengidentifikasi pola pada data historis '
    'harga saham RTX.',
    'Membangun dan mengevaluasi model prediksi harga saham RTX menggunakan '
    'XGBoost dan indikator teknikal.',
    'Mengidentifikasi indikator teknikal yang paling berpengaruh '
    '(feature importance).',
    'Menyediakan fitur monitoring dan analisis sentimen berita RTX '
    'pada dashboard.',
    'Mengembangkan dashboard interaktif untuk visualisasi hasil prediksi '
    'secara real-time.',
]
for i, g in enumerate(goals, 1):
    doc.add_paragraph(f'{i}. {g}')

doc.add_heading('1.4 Batasan Masalah', level=2)
limits = [
    'Data: Yahoo Finance API, ticker RTX, periode penuh sejak 1962.',
    'Fitur: 43 indikator teknikal (9 kategori). BUKAN analisis fundamental.',
    'Split: 85% Training / 15% Testing (time-series split, BUKAN random).',
    'Metrik utama: MAPE. Metrik pendukung: RMSE, MAE, R\u00b2, '
    'Directional Accuracy.',
    'Sentimen berita: monitoring di dashboard saja, TIDAK masuk ke '
    'model XGBoost.',
]
for lim in limits:
    doc.add_paragraph(f'\u2022 {lim}')

doc.add_page_break()

# =====================================================================
# BAGIAN 2: PETA ALUR PROGRAM
# =====================================================================
doc.add_heading('2. PETA ALUR PROGRAM (KODE)', level=1)

doc.add_heading('2.1 Arsitektur File', level=2)
doc.add_paragraph(
    'Program utama: dashboard_app_advanced.py (~3.680 baris Python/Streamlit)'
)

doc.add_heading('2.2 Alur Eksekusi Program', level=2)
steps = [
    ('LANGKAH 1: Import & Setup',
     'Import library: streamlit, yfinance, xgboost, sklearn, plotly, '
     'vaderSentiment, newsapi.\nSetup page config dan custom CSS futuristic.'),

    ('LANGKAH 2: load_data()',
     'Download data RTX dari Yahoo Finance API via yfinance.\n'
     'Parameter: start_date, end_date (freeze mode), source (API/CSV).\n'
     'Menggunakan @st.cache_data untuk caching efisien.\n'
     'Kode: df = yf.download("RTX", start=start_date, end=end_dt)'),

    ('LANGKAH 3: engineer_features()',
     'Menghitung 43 indikator teknikal dari data OHLCV mentah.\n'
     'Mencakup: SMA, EMA, MACD, RSI, Bollinger Bands, Stochastic, ATR, '
     'Volume metrics, Lag features, Temporal features.\n'
     'Output: DataFrame dengan 49 kolom (6 asli + 43 engineered).'),

    ('LANGKAH 4: train_model()',
     'Membuat target variable: df["Close"].pct_change(1).shift(-1) '
     '\u2014 percentage change.\n'
     'Split 85:15 berdasarkan urutan waktu (BUKAN random shuffle).\n'
     'Scaling dengan RobustScaler \u2014 fit HANYA pada data training.\n'
     'Training XGBRegressor dengan hyperparameter optimal.\n'
     'Evaluasi pada testing set \u2192 5 metrik.'),

    ('LANGKAH 5: Sidebar Configuration',
     'Toggle Freeze Data (default: ON, tanggal 15 Jan 2026).\n'
     'Pilih sumber data (Yahoo Finance / CSV lokal).\n'
     'Input tanggal prediksi, forecast horizon, risk tolerance.'),

    ('LANGKAH 6: Render 8 Tabs',
     'Tab 1: Ringkasan \u2014 harga terkini, grafik historis.\n'
     'Tab 2: Prediksi Tanggal Spesifik \u2014 input tanggal \u2192 harga.\n'
     'Tab 3: Analisis Performa \u2014 5 metrik, error distribution, '
     'feature importance.\n'
     'Tab 4: Prakiraan Masa Depan \u2014 multi-day forecast + confidence.\n'
     'Tab 5: Analisis Teknikal \u2014 visualisasi 43 indikator.\n'
     'Tab 6: Kalkulator Investasi \u2014 simulasi investasi.\n'
     'Tab 7: Analisis Berita & Sentimen \u2014 VADER + NewsAPI.\n'
     'Tab 8: Optimasi Parameter SMA.'),
]
for title, desc in steps:
    p = doc.add_paragraph()
    r = p.add_run(title)
    r.bold = True
    r.font.size = Pt(11)
    doc.add_paragraph(desc)

doc.add_heading('2.3 Fungsi-Fungsi Utama dalam Kode', level=2)
table = doc.add_table(rows=6, cols=3, style='Light Shading Accent 1')
table.rows[0].cells[0].text = 'Fungsi'
table.rows[0].cells[1].text = 'Baris'
table.rows[0].cells[2].text = 'Peran'
funcs = [
    ('load_data()', '~199-260',
     'Download data dari Yahoo Finance / CSV. Caching. Freeze date support.'),
    ('engineer_features()', '~263-375',
     'Menghitung 43 fitur teknikal dari data OHLCV.'),
    ('train_model()', '~377-500',
     'Split, scaling, training XGBRegressor, evaluasi 5 metrik.'),
    ('predict_specific_date()', '~501-690',
     'Prediksi harga untuk tanggal tertentu. Geometric Brownian Motion.'),
    ('predict_future()', '~770-870',
     'Forecast multi-hari ke depan dengan GBM.'),
]
for i, (f, b, p_text) in enumerate(funcs, 1):
    table.rows[i].cells[0].text = f
    table.rows[i].cells[1].text = b
    table.rows[i].cells[2].text = p_text

doc.add_page_break()

# =====================================================================
# BAGIAN 3: DATA & PREPROCESSING
# =====================================================================
doc.add_heading('3. DATA & PREPROCESSING', level=1)

doc.add_heading('3.1 Sumber dan Spesifikasi Data', level=2)
table = doc.add_table(rows=8, cols=2, style='Light Shading Accent 1')
specs = [
    ('Sumber', 'Yahoo Finance API via library yfinance (Python)'),
    ('Ticker', 'RTX (RTX Corporation)'),
    ('Periode', '2 April 1962 \u2013 15 Januari 2026'),
    ('Interval', 'Harian (1 trading day)'),
    ('Records Mentah', '~16.056'),
    ('Atribut', 'Date, Open, High, Low, Close, Volume'),
    ('Records Setelah Cleaning', '15.846 (dropna setelah rolling calculation)'),
    ('Freeze Mode', 'Data dibatasi s.d. 15 Jan 2026 untuk konsistensi skripsi'),
]
for i, (k, v) in enumerate(specs):
    table.rows[i].cells[0].text = k
    table.rows[i].cells[1].text = v

doc.add_heading('3.2 Tahapan Preprocessing', level=2)
table = doc.add_table(rows=5, cols=4, style='Light Shading Accent 1')
table.rows[0].cells[0].text = 'Tahap'
table.rows[0].cells[1].text = 'Records'
table.rows[0].cells[2].text = 'Fitur'
table.rows[0].cells[3].text = 'Keterangan'
preproc = [
    ('Data Mentah', '16.056', '6', 'OHLCV dari Yahoo Finance'),
    ('Feature Engineering', '16.056', '49', '6 original + 43 engineered'),
    ('Setelah dropna()', '15.846', '49', 'NaN dari rolling dihapus'),
    ('Fitur yang Digunakan', '15.846', '43',
     'Exclude target & variabel dasar OHLCV'),
]
for i, (a, b, c, d) in enumerate(preproc, 1):
    table.rows[i].cells[0].text = a
    table.rows[i].cells[1].text = b
    table.rows[i].cells[2].text = c
    table.rows[i].cells[3].text = d

doc.add_heading('3.3 Pembagian Dataset', level=2)
doc.add_paragraph(
    'Metode: Time-Series Split (BUKAN random split, karena data time series '
    'memiliki temporal dependency)'
)
table = doc.add_table(rows=3, cols=3, style='Light Shading Accent 1')
table.rows[0].cells[0].text = 'Subset'
table.rows[0].cells[1].text = 'Records'
table.rows[0].cells[2].text = 'Periode'
table.rows[1].cells[0].text = 'Training (85%)'
table.rows[1].cells[1].text = '13.469'
table.rows[1].cells[2].text = '1962 \u2013 ~2016'
table.rows[2].cells[0].text = 'Testing (15%)'
table.rows[2].cells[1].text = '2.377'
table.rows[2].cells[2].text = '~2016 \u2013 Jan 2026'

doc.add_heading('3.4 Target Variable', level=2)
p = doc.add_paragraph()
r = p.add_run('Pendekatan Percentage Change (BUKAN harga absolut):')
r.bold = True
doc.add_paragraph(
    'Target = Close(t+1) / Close(t) - 1 = perubahan persentase harga harian'
)
doc.add_paragraph(
    'Alasan: Percentage change lebih stasioner dibanding harga absolut, '
    'membuat model lebih robust terhadap perbedaan level harga antara '
    'era 1960-an ($0.07) vs 2020-an ($200+).'
)
doc.add_paragraph(
    'Konversi kembali ke harga: '
    'Predicted_Price = Current_Price \u00d7 (1 + predicted_pct_change)'
)

doc.add_heading('3.5 Feature Scaling', level=2)
doc.add_paragraph('Metode: RobustScaler dari scikit-learn')
doc.add_paragraph(
    'Alasan dipilih: RobustScaler menggunakan median dan IQR (bukan mean/std), '
    'sehingga tahan terhadap outliers yang umum pada data finansial.'
)
p = doc.add_paragraph()
r = p.add_run(
    'KRITIS: Scaler di-fit HANYA pada data training (fit_transform), '
    'lalu transform diterapkan ke testing. Ini mencegah data leakage.'
)
r.bold = True

doc.add_page_break()

# =====================================================================
# BAGIAN 4: FEATURE ENGINEERING (43 FITUR)
# =====================================================================
doc.add_heading('4. FEATURE ENGINEERING (43 FITUR)', level=1)

doc.add_heading('4.1 Ringkasan 9 Kategori', level=2)
table = doc.add_table(rows=10, cols=4, style='Light Shading Accent 1')
table.rows[0].cells[0].text = 'No'
table.rows[0].cells[1].text = 'Kategori'
table.rows[0].cells[2].text = 'Jumlah'
table.rows[0].cells[3].text = 'Peran'
cats = [
    ('1', 'Moving Averages (SMA & EMA)', '6',
     'Tren jangka pendek-menengah'),
    ('2', 'Price Position (Rasio Harga/MA)', '4',
     'Posisi relatif harga terhadap MA'),
    ('3', 'Momentum (MACD, RSI, Stochastic)', '8',
     'Kekuatan & arah pergerakan'),
    ('4', 'Volatility (BB, ATR)', '8',
     'Volatilitas & kondisi pasar'),
    ('5', 'Volume', '4',
     'Validasi pergerakan via trading activity'),
    ('6', 'Price Dynamics', '3',
     'Dinamika perubahan harga'),
    ('7', 'Lag Features', '3',
     'Temporal dependency & pola historis'),
    ('8', 'Temporal', '4',
     'Efek musiman & siklus waktu'),
    ('9', 'Returns & Volatility', '3',
     'Volatilitas historis berbasis return'),
]
for i, (n, k, j, p_text) in enumerate(cats, 1):
    table.rows[i].cells[0].text = n
    table.rows[i].cells[1].text = k
    table.rows[i].cells[2].text = j
    table.rows[i].cells[3].text = p_text

doc.add_heading('4.2 Daftar Lengkap 43 Fitur', level=2)

fitur_all = [
    # Moving Averages
    ('SMA_5', 'Simple Moving Average 5 hari', 'Moving Averages'),
    ('SMA_10', 'Simple Moving Average 10 hari', 'Moving Averages'),
    ('SMA_20', 'Simple Moving Average 20 hari', 'Moving Averages'),
    ('SMA_50', 'Simple Moving Average 50 hari', 'Moving Averages'),
    ('EMA_5', 'Exponential Moving Average 5 hari', 'Moving Averages'),
    ('EMA_20', 'Exponential Moving Average 20 hari', 'Moving Averages'),
    # Price Position
    ('Price_to_SMA5', 'Close / SMA_5', 'Price Position'),
    ('Price_to_SMA20', 'Close / SMA_20', 'Price Position'),
    ('Price_to_SMA50', 'Close / SMA_50', 'Price Position'),
    ('SMA5_to_SMA20', 'SMA_5 / SMA_20 (golden/death cross signal)',
     'Price Position'),
    # Momentum
    ('MACD', 'EMA(12) - EMA(26)', 'Momentum'),
    ('MACD_Signal', 'EMA(MACD, 9)', 'Momentum'),
    ('MACD_Histogram', 'MACD - Signal', 'Momentum'),
    ('RSI', 'Relative Strength Index (14 hari)', 'Momentum'),
    ('Stochastic_K', '%K oscillator (14 hari)', 'Momentum'),
    ('Stochastic_D', '%D = SMA(%K, 3)', 'Momentum'),
    ('ROC', 'Rate of Change 10 hari', 'Momentum'),
    ('Momentum_10', 'Close(t) - Close(t-10)', 'Momentum'),
    # Volatility
    ('BB_Upper', 'SMA(20) + 2*StdDev(20)', 'Volatility'),
    ('BB_Lower', 'SMA(20) - 2*StdDev(20)', 'Volatility'),
    ('BB_Width', '(Upper - Lower) / SMA(20)', 'Volatility'),
    ('BB_Position', '(Close - Lower) / (Upper - Lower)', 'Volatility'),
    ('ATR', 'Average True Range 14 hari', 'Volatility'),
    ('ATR_Percent', 'ATR / Close * 100', 'Volatility'),
    ('Daily_Range', '(High - Low) / Close * 100', 'Volatility'),
    ('Daily_Gap', '(Open - Prev Close) / Prev Close * 100', 'Volatility'),
    # Volume
    ('Volume_SMA20', 'SMA Volume 20 hari', 'Volume'),
    ('Volume_Ratio', 'Volume / Volume_SMA20', 'Volume'),
    ('OBV', 'On-Balance Volume', 'Volume'),
    ('VWAP_Ratio', 'Close / VWAP', 'Volume'),
    # Price Dynamics
    ('Close_to_High', 'Close / High', 'Price Dynamics'),
    ('Close_to_Low', 'Close / Low', 'Price Dynamics'),
    ('Intraday_Range', '(High - Low) / Open * 100', 'Price Dynamics'),
    # Lag Features
    ('Close_Lag_1', 'Close(t-1)', 'Lag Features'),
    ('Close_Lag_5', 'Close(t-5)', 'Lag Features'),
    ('Close_Lag_10', 'Close(t-10)', 'Lag Features'),
    # Temporal
    ('Day_of_Week', 'Hari dalam minggu (0-4)', 'Temporal'),
    ('Month', 'Bulan (1-12)', 'Temporal'),
    ('Quarter', 'Kuartal (1-4)', 'Temporal'),
    ('Day_of_Year', 'Hari dalam tahun (1-366)', 'Temporal'),
    # Returns & Volatility
    ('Return_1d', 'Close.pct_change(1)', 'Returns'),
    ('Return_5d', 'Close.pct_change(5)', 'Returns'),
    ('Volatility_20d', 'StdDev(Return_1d, 20)', 'Returns'),
]

table = doc.add_table(rows=len(fitur_all)+1, cols=4, style='Light Shading Accent 1')
table.rows[0].cells[0].text = 'No'
table.rows[0].cells[1].text = 'Nama Fitur'
table.rows[0].cells[2].text = 'Deskripsi'
table.rows[0].cells[3].text = 'Kategori'
for i, (nama, desc, kat) in enumerate(fitur_all, 1):
    table.rows[i].cells[0].text = str(i)
    table.rows[i].cells[1].text = nama
    table.rows[i].cells[2].text = desc
    table.rows[i].cells[3].text = kat

doc.add_page_break()

doc.add_heading('4.3 Penjelasan Indikator Teknikal Kunci (Wajib Hafal)', level=2)

indicators = [
    ('SMA (Simple Moving Average)',
     'Rata-rata harga penutupan selama N hari. SMA_5 = rata-rata 5 hari '
     'terakhir. Digunakan untuk mengidentifikasi tren. '
     'Jika harga > SMA \u2192 tren naik (bullish).'),

    ('EMA (Exponential Moving Average)',
     'Mirip SMA tapi memberikan bobot lebih besar pada harga terbaru, '
     'sehingga lebih responsif. EMA_5 lebih cepat bereaksi dibanding SMA_5.'),

    ('MACD (Moving Average Convergence Divergence)',
     'MACD Line = EMA(12) - EMA(26). Signal Line = EMA(MACD, 9). '
     'Histogram = MACD - Signal. '
     'Jika MACD > Signal \u2192 bullish signal.'),

    ('RSI (Relative Strength Index)',
     'Mengukur momentum harga, skala 0\u2013100. '
     'RSI > 70 = overbought (potensi turun). '
     'RSI < 30 = oversold (potensi naik). Periode = 14 hari.'),

    ('Bollinger Bands',
     'Upper = SMA(20) + 2\u00d7StdDev(20). '
     'Lower = SMA(20) - 2\u00d7StdDev(20). '
     'Harga di luar band = potensi reversal. Width = volatilitas.'),

    ('Stochastic Oscillator',
     '%K = (Close - Low14)/(High14 - Low14) \u00d7 100. '
     '%D = SMA(%K, 3). Mirip RSI tapi membandingkan harga penutupan '
     'dengan range high-low.'),

    ('ATR (Average True Range)',
     'Mengukur volatilitas pasar. True Range = max(High-Low, '
     '|High-PrevClose|, |Low-PrevClose|). '
     'ATR = rolling mean 14 hari dari TR.'),

    ('OBV (On-Balance Volume)',
     'Jika Close naik: OBV += Volume. Jika Close turun: OBV -= Volume. '
     'Mengukur tekanan beli/jual berdasarkan volume.'),
]
for name, desc in indicators:
    p = doc.add_paragraph()
    r = p.add_run(name)
    r.bold = True
    doc.add_paragraph(desc)

doc.add_heading('4.4 Mengapa Sentimen TIDAK Masuk Model?', level=2)
doc.add_paragraph(
    'Sentimen berita (VADER) tersedia di Tab 7 dashboard sebagai fitur '
    'MONITORING INDEPENDEN. Sentimen TIDAK dimasukkan sebagai fitur input '
    'model XGBoost karena:'
)
reasons = [
    'Penelitian fokus pada indikator teknikal sebagai fitur utama '
    '(sesuai rumusan masalah).',
    'Data berita dari NewsAPI terbatas (free tier: 30 hari terakhir saja), '
    'tidak mencakup seluruh periode training 63+ tahun.',
    'Sentimen bersifat kualitatif dan sulit di-quantify secara konsisten '
    'untuk periode historis panjang.',
    'Dashboard menampilkan sentimen sebagai konteks tambahan \u2014 pengguna '
    'bisa menginterpretasi prediksi bersamaan dengan sentimen pasar.',
]
for reason in reasons:
    doc.add_paragraph(f'\u2022 {reason}')

doc.add_page_break()

# =====================================================================
# BAGIAN 5: MODEL XGBOOST & HYPERPARAMETER
# =====================================================================
doc.add_heading('5. MODEL XGBOOST & HYPERPARAMETER', level=1)

doc.add_heading('5.1 Apa itu XGBoost?', level=2)
doc.add_paragraph(
    'XGBoost (Extreme Gradient Boosting) adalah algoritma ensemble learning '
    'berbasis gradient boosting decision tree. Dikembangkan oleh '
    'Tianqi Chen & Carlos Guestrin (2016).'
)
doc.add_paragraph(
    'Cara kerja: Membangun pohon keputusan SECARA BERURUTAN (sequential). '
    'Setiap pohon baru mempelajari RESIDUAL ERROR dari pohon-pohon sebelumnya. '
    'Setelah 500 pohon (n_estimators=500), prediksi final = jumlah kontribusi '
    'semua pohon.'
)
doc.add_paragraph(
    'Keunggulan: (1) Regularization bawaan mencegah overfitting; '
    '(2) Parallelisasi dalam pencarian split node; '
    '(3) Handling missing values otomatis; '
    '(4) Feature importance untuk interpretasi; '
    '(5) Sangat efisien untuk data tabular.'
)

doc.add_heading('5.2 Fungsi Objektif XGBoost', level=2)
doc.add_paragraph('Obj(\u03b8) = \u03a3 L(y\u1d62, \u0177\u1d62) + \u03a3 \u03a9(f\u2096)')
doc.add_paragraph('Di mana:')
doc.add_paragraph(
    '\u2022 L(y\u1d62, \u0177\u1d62) = Loss function \u2014 mengukur error prediksi '
    '(reg:squarederror \u2192 MSE)'
)
doc.add_paragraph(
    '\u2022 \u03a9(f\u2096) = Regularization \u2014 mengontrol kompleksitas model '
    '(mencegah overfitting)'
)
doc.add_paragraph(
    '\u2022 Regularization meliputi: gamma (min loss reduction), '
    'reg_alpha (L1/Lasso), reg_lambda (L2/Ridge)'
)

doc.add_heading('5.3 Konfigurasi Hyperparameter (Tabel 4.4)', level=2)
table = doc.add_table(rows=13, cols=3, style='Light Shading Accent 1')
table.rows[0].cells[0].text = 'Parameter'
table.rows[0].cells[1].text = 'Nilai'
table.rows[0].cells[2].text = 'Penjelasan untuk Penguji'
params = [
    ('n_estimators', '500',
     'Jumlah pohon. 500 cukup banyak untuk menangkap pola kompleks '
     '63 tahun data.'),
    ('max_depth', '7',
     'Kedalaman max tiap pohon. 7 = cukup dalam untuk pola non-linear '
     'harga saham.'),
    ('learning_rate', '0.08',
     'Shrinkage factor. Setiap pohon berkontribusi 8% ke prediksi final. '
     'Mencegah overfitting.'),
    ('min_child_weight', '10',
     'Min sampel per leaf. 10 = mencegah model terlalu sensitif '
     'terhadap noise harian.'),
    ('gamma', '0.0',
     'Min loss reduction untuk split. 0 = tanpa constraint, '
     'karena regularisasi sudah via L2.'),
    ('subsample', '0.8',
     '80% data di-sample per pohon. Menambah randomness \u2192 '
     'mencegah overfitting.'),
    ('colsample_bytree', '0.8',
     '80% fitur dipilih per pohon. Mendiversifikasi pohon \u2192 '
     'model lebih robust.'),
    ('reg_alpha', '0.0',
     'L1 regularization. Tidak diterapkan karena semua 43 fitur '
     'punya kontribusi.'),
    ('reg_lambda', '1.0',
     'L2 regularization (Ridge). Mengontrol magnitude weight \u2192 '
     'mencegah overfitting.'),
    ('importance_type', 'gain',
     'Feature importance dihitung berdasarkan gain '
     '(peningkatan akurasi saat split).'),
    ('random_state', '42',
     'Seed untuk reproducibility. Hasil bisa direplikasi dengan seed sama.'),
    ('objective', 'reg:squarederror',
     'Fungsi loss = MSE. Standard untuk masalah regresi.'),
]
for i, (p_name, v, e) in enumerate(params, 1):
    table.rows[i].cells[0].text = p_name
    table.rows[i].cells[1].text = v
    table.rows[i].cells[2].text = e

doc.add_heading('5.4 Metode Hyperparameter Tuning', level=2)
doc.add_paragraph('Metode: Grid Search dengan 5-Fold Time Series Cross-Validation')
doc.add_paragraph(
    '\u2022 Grid Search: exhaustive search semua kombinasi parameter '
    'dalam search space.'
)
doc.add_paragraph(
    '\u2022 Time Series Split: BUKAN random split. '
    'Fold 1: train[1..N], test[N+1..M]. '
    'Fold 2: train[1..M], test[M+1..P]. Dst. '
    'Menjaga urutan temporal \u2192 tidak ada data leakage.'
)
doc.add_paragraph(
    '\u2022 Metrik evaluasi tuning: MAPE '
    '(dipilih karena interpretasi intuitif dalam %).'
)

doc.add_page_break()

# =====================================================================
# BAGIAN 6: HASIL EVALUASI
# =====================================================================
doc.add_heading('6. HASIL EVALUASI & INTERPRETASI', level=1)

doc.add_heading('6.1 Metrik Evaluasi pada Testing Set', level=2)
p = doc.add_paragraph()
r = p.add_run(
    'CATATAN PENTING: Nilai metrik di bawah ini adalah hasil dari data freeze '
    's.d. 15 Jan 2026 (15.846 records). Nilai pada dashboard bersifat DINAMIS '
    '\u2014 bergantung pada rentang data yang dipilih pengguna.'
)
r.italic = True
r.font.color.rgb = RGBColor(200, 0, 0)

doc.add_paragraph('')

table = doc.add_table(rows=6, cols=3, style='Light Shading Accent 1')
table.rows[0].cells[0].text = 'Metrik'
table.rows[0].cells[1].text = 'Nilai'
table.rows[0].cells[2].text = 'Interpretasi (untuk menjawab penguji)'
metrics = [
    ('MAPE', '~1.26%',
     'Rata-rata error hanya 1.26% dari harga aktual. '
     'Jika harga $200, error ~$2.52. '
     'Jauh lebih baik dari benchmark Jange (2022): MAPE 4.01%.'),
    ('RMSE', '~$1.50',
     'Rata-rata jarak prediksi vs aktual = $1.50 per hari. '
     'Pada harga $150-200, ini hanya 0.75%-1%.'),
    ('MAE', '~$1.00',
     'Median error < $1. Artinya separuh hari, error < $1. Sangat kecil.'),
    ('R\u00b2 Score', '~0.9971',
     'Model menjelaskan 99.71% variasi harga saham. '
     'Hanya 0.29% variance tidak bisa dijelaskan = random noise.'),
    ('Directional Acc', '~48.17%',
     'Prediksi arah (naik/turun) benar 48% kasus. '
     'Sedikit di bawah random (50%). '
     'Trade-off dari percentage change approach.'),
]
for i, (m, v, interp) in enumerate(metrics, 1):
    table.rows[i].cells[0].text = m
    table.rows[i].cells[1].text = v
    table.rows[i].cells[2].text = interp

doc.add_heading(
    '6.2 Mengapa MAPE Rendah tapi Directional Accuracy ~50%?', level=2
)
p = doc.add_paragraph()
r = p.add_run('Ini adalah pertanyaan yang PASTI ditanyakan penguji. Jawaban:')
r.bold = True
r.font.color.rgb = RGBColor(200, 0, 0)

doc.add_paragraph(
    'Model memprediksi PERCENTAGE CHANGE (bukan harga absolut). '
    'Percentage change harian saham sangat kecil (~0.1%-0.5% per hari). '
    'Memprediksi TANDA (positif/negatif) dari angka sekecil itu sangat sulit.'
)
doc.add_paragraph(
    'Analogi: Bayangkan memprediksi suhu besok. Model bisa tepat \u00b10.5\u00b0C '
    '(MAPE rendah), tapi sulit menentukan apakah besok LEBIH HANGAT atau '
    'LEBIH DINGIN dari hari ini (directional accuracy ~50%).'
)
doc.add_paragraph(
    'Kesimpulan: Model SANGAT BAIK dalam memprediksi LEVEL HARGA '
    '(R\u00b2 0.9971), meskipun kurang dalam memprediksi ARAH harian.'
)
p = doc.add_paragraph()
r = p.add_run(
    'Ini bukan kelemahan \u2014 ini trade-off desain yang disengaja. '
    'Model absolute price prediction biasanya punya R\u00b2 tinggi DAN '
    'directional accuracy tinggi, tapi rentan terhadap data leakage '
    'karena harga Close(t) sangat mirip Close(t-1).'
)
r.italic = True

doc.add_heading('6.3 Error Distribution', level=2)
doc.add_paragraph(
    '\u2022 Distribusi error SIMETRIS dan BERPUSAT di NOL \u2192 '
    'tidak ada systematic bias (tidak selalu over/under predict).'
)
doc.add_paragraph('\u2022 70-80% error berada dalam range \u00b1$2-3.')
doc.add_paragraph(
    '\u2022 Outlier (error >$5) terjadi pada peristiwa ekstrem: '
    'COVID crash Maret 2020, reli vaksin Jan 2021, '
    'konflik Rusia-Ukraina, konflik Israel-Gaza. '
    'Ini wajar karena faktor fundamental/geopolitik tidak tercakup '
    'dalam indikator teknikal.'
)

doc.add_heading('6.4 Feature Importance', level=2)
doc.add_paragraph(
    'Semua 43 fitur memiliki importance yang MERATA '
    '(tidak ada single feature >10%).'
)
doc.add_paragraph(
    'Ini BERBEDA dari model absolute price \u2014 di mana Close_Lag_1 '
    'biasanya mendominasi >50%.'
)
doc.add_paragraph(
    'Distribusi merata menunjukkan model benar-benar belajar dari '
    'KOMBINASI indikator, bukan hanya "mengikuti harga kemarin".'
)

doc.add_page_break()

# =====================================================================
# BAGIAN 7: DASHBOARD
# =====================================================================
doc.add_heading('7. DASHBOARD STREAMLIT', level=1)

doc.add_heading('7.1 Arsitektur Three-Tier', level=2)
table = doc.add_table(rows=4, cols=2, style='Light Shading Accent 1')
table.rows[0].cells[0].text = 'Layer'
table.rows[0].cells[1].text = 'Implementasi'
layers = [
    ('Data Layer',
     'Yahoo Finance API (yfinance), CSV fallback, @st.cache_data caching'),
    ('Logic Layer',
     'Feature engineering pipeline, XGBoost model, RobustScaler, '
     'GBM prediction'),
    ('Presentation Layer',
     '8 tabs Streamlit, Plotly interactive charts, sidebar controls'),
]
for i, (lay, impl) in enumerate(layers, 1):
    table.rows[i].cells[0].text = lay
    table.rows[i].cells[1].text = impl

doc.add_heading('7.2 Fitur Freeze Data', level=2)
doc.add_paragraph('Dashboard memiliki toggle "Freeze Data" di sidebar:')
doc.add_paragraph(
    '\u2022 ON (default): Data dibatasi s.d. tanggal freeze (15 Jan 2026). '
    'Metrik KONSISTEN dengan skripsi.'
)
doc.add_paragraph(
    '\u2022 OFF: Data real-time dari Yahoo Finance. '
    'Metrik berubah dinamis sesuai data terbaru.'
)
doc.add_paragraph(
    'Tujuan freeze: Memastikan saat presentasi/ujian, '
    'angka metrik di dashboard = angka di skripsi.'
)

doc.add_heading('7.3 Daftar 8 Tab', level=2)
tabs = [
    ('Tab 1: Ringkasan',
     'Harga terkini, volume, perubahan harian, grafik historis.'),
    ('Tab 2: Prediksi Tanggal Spesifik',
     'Input tanggal \u2192 prediksi harga. '
     'Menggunakan Geometric Brownian Motion.'),
    ('Tab 3: Analisis Performa',
     '5 metrik cards, Actual vs Predicted chart, '
     'error distribution, feature importance.'),
    ('Tab 4: Prakiraan Masa Depan',
     'Forecast 1-30 hari ke depan dengan confidence interval.'),
    ('Tab 5: Analisis Teknikal',
     'Visualisasi 43 indikator teknikal: MA, RSI, MACD, BB, Volume, ATR.'),
    ('Tab 6: Kalkulator Investasi',
     'Simulasi investasi berdasarkan prediksi model.'),
    ('Tab 7: Analisis Berita & Sentimen',
     'VADER sentiment analyzer, NewsAPI, word cloud, sentiment timeline.'),
    ('Tab 8: Optimasi Parameter SMA',
     'Eksperimen berbagai konfigurasi parameter SMA.'),
]
for name, desc in tabs:
    p = doc.add_paragraph()
    r = p.add_run(name + ': ')
    r.bold = True
    p.add_run(desc)

doc.add_page_break()

# =====================================================================
# BAGIAN 8: KEKUATAN & KELEMAHAN
# =====================================================================
doc.add_heading('8. KEKUATAN & KELEMAHAN PENELITIAN', level=1)

doc.add_heading('8.1 Kekuatan', level=2)
strengths = [
    'Data historis SANGAT PANJANG (63+ tahun, 15.846 records) \u2014 '
    'model belajar dari berbagai siklus ekonomi.',
    'MAPE ~1.26% \u2014 jauh lebih baik dari benchmark '
    '(Jange 2022: 4.01% untuk BCA).',
    'R\u00b2 0.9971 \u2014 model menjelaskan 99.71% variasi harga.',
    '43 fitur teknikal dari 9 kategori \u2014 '
    'comprehensive feature engineering.',
    'Dashboard interaktif 8 tab \u2014 memungkinkan eksplorasi mendalam.',
    'Fitur Freeze Data \u2014 menjamin konsistensi metrik.',
    'Time-series split \u2014 menghindari data leakage.',
    'RobustScaler \u2014 tahan terhadap outliers.',
    'Percentage change approach \u2014 model lebih stasioner dan robust.',
]
for s in strengths:
    doc.add_paragraph(f'\u2713 {s}')

doc.add_heading('8.2 Kelemahan & Limitasi', level=2)
weaknesses = [
    'Directional accuracy ~48% \u2014 kurang optimal untuk prediksi '
    'arah harian.',
    'Tidak memperhitungkan faktor fundamental (earnings, P/E ratio).',
    'Sentimen berita tidak diintegrasikan ke model.',
    'Multi-day forecast menggunakan GBM (bukan iterative XGBoost).',
    'Data lama (1960-an) mungkin kurang relevan.',
    'Bergantung pada Yahoo Finance API.',
    'Tidak ada perbandingan dengan model lain (LSTM, ARIMA).',
]
for w in weaknesses:
    doc.add_paragraph(f'\u2717 {w}')

doc.add_heading('8.3 Saran Pengembangan', level=2)
doc.add_paragraph('Sesuai BAB V skripsi:')
suggestions = [
    'Integrasi sentimen berita sebagai fitur input model.',
    'Perbandingan dengan model deep learning (LSTM, GRU, Transformer).',
    'Hybrid model: XGBoost + LSTM.',
    'Tambahan data fundamental (earnings, revenue) sebagai fitur.',
    'Optimasi directional accuracy dengan classification approach terpisah.',
]
for i, s in enumerate(suggestions, 1):
    doc.add_paragraph(f'{i}. {s}')

doc.add_page_break()

# =====================================================================
# BAGIAN 9: PERTANYAAN PENGUJI & JAWABAN
# =====================================================================
doc.add_heading('9. PREDIKSI PERTANYAAN PENGUJI & JAWABAN', level=1)

qa = [
    ('Kenapa memilih XGBoost, bukan LSTM atau Random Forest?',
     'XGBoost dipilih karena: '
     '(1) Systematic review terhadap 160 penelitian menunjukkan XGBoost '
     'paling konsisten untuk financial forecasting; '
     '(2) Keseimbangan optimal antara akurasi, kecepatan, dan interpretabilitas; '
     '(3) Built-in regularization mencegah overfitting; '
     '(4) Feature importance untuk identifikasi indikator berpengaruh; '
     '(5) Benchmark Jange (2022) dengan MAPE 4.01% untuk saham BCA. '
     'LSTM bagus untuk sequence modeling tapi "black box" (sulit interpretasi). '
     'Random Forest tidak sequential \u2014 tidak bisa mempelajari residual '
     'error iteratif seperti XGBoost.'),

    ('Kenapa memilih RTX Corporation?',
     'RTX Corporation dipilih karena: '
     '(1) Fortune 100 company, kapitalisasi pasar >$140 miliar; '
     '(2) Sektor aerospace & defense unik \u2014 harga dipengaruhi geopolitik, '
     'kontrak pemerintah, kebijakan pertahanan; '
     '(3) Volatilitas tinggi \u2014 ideal untuk menguji kemampuan model; '
     '(4) Data historis panjang (sejak 1962); '
     '(5) Karakteristik berbeda dari saham teknologi/perbankan biasa.'),

    ('Kenapa split 85:15 dan bukan 80:20 atau 70:30?',
     'Rasio 85:15 dipilih karena: '
     '(1) Memberikan lebih banyak data training untuk pola jangka panjang; '
     '(2) Testing set 15% masih substansial (~2.377 records = ~7-8 tahun); '
     '(3) Testing period mencakup 2016-2026 yang meliputi COVID, pandemi, '
     'pemulihan \u2014 representatif; '
     '(4) Dengan data time series, semakin banyak data historis untuk training, '
     'semakin baik model memahami berbagai kondisi pasar.'),

    ('Apa itu Percentage Change Approach dan kenapa dipilih?',
     'Daripada memprediksi harga absolut (misal $200), model memprediksi '
     'perubahan persentase harian (misal +0.5%). Alasan: '
     '(1) Percentage change lebih STASIONER \u2014 harga RTX bergerak dari '
     '$0.07 (1960s) ke $200+ (2026), tapi daily % change konsisten \u00b11-2%; '
     '(2) Model bisa belajar dari seluruh 63 tahun data tanpa terdistorsi; '
     '(3) Lebih robust secara statistik untuk time series. '
     'Konversi kembali: Predicted_Price = Current_Price \u00d7 '
     '(1 + predicted_change).'),

    ('Kenapa Directional Accuracy hanya ~48%? Bukankah itu buruk?',
     'Ini BUKAN kelemahan, ini TRADE-OFF yang disengaja. '
     'Model dioptimalkan untuk memprediksi MAGNITUDE perubahan harga dengan '
     'akurat (MAPE 1.26%, R\u00b2 0.9971), bukan hanya arah (naik/turun). '
     'Perubahan harga harian saham sangat kecil (0.1-0.5%) \u2014 '
     'memprediksi TANDA dari angka sekecil itu hampir tidak mungkin konsisten. '
     'Analogi: Model cuaca bisa tepat \u00b10.5\u00b0C (magnitude), '
     'tapi sulit menentukan apakah besok LEBIH HANGAT dari hari ini (arah). '
     'Bahkan trader profesional pun tidak konsisten >55%.'),

    ('Apa itu RobustScaler dan kenapa bukan StandardScaler?',
     'RobustScaler menggunakan MEDIAN dan IQR (Q3-Q1) untuk normalisasi, '
     'bukan mean dan standard deviation. Alasan: Data finansial sering '
     'memiliki OUTLIERS (crash, sudden spike). StandardScaler sensitif '
     'terhadap outliers karena menggunakan mean/std. RobustScaler tahan '
     'karena median dan IQR robust secara statistik. '
     'Penting: Scaler di-fit HANYA pada training data untuk mencegah '
     'data leakage.'),

    ('Kenapa sentimen berita tidak dimasukkan ke model?',
     'Sentimen berita (VADER) tersedia di Tab 7 dashboard sebagai '
     'MONITORING INDEPENDEN, bukan fitur input model. Alasan: '
     '(1) Penelitian fokus pada indikator teknikal sesuai rumusan masalah; '
     '(2) NewsAPI free tier hanya 30 hari \u2014 tidak mencakup 63 tahun '
     'data training; '
     '(3) Sentimen sulit di-quantify konsisten untuk periode panjang; '
     '(4) Sentimen pada dashboard memberi konteks TAMBAHAN.'),

    ('Bagaimana model menangani COVID crash Maret 2020?',
     'COVID crash menunjukkan error terbesar dalam testing period. '
     'Harga RTX turun dari ~$150 ke ~$100 dalam 2 minggu. '
     'Model memprediksi penurunan lebih bertahap. Ini WAJAR karena: '
     '(1) COVID adalah black swan event \u2014 tidak pernah terjadi sebelumnya; '
     '(2) Indikator teknikal hanya "melihat" pola historis harga; '
     '(3) Namun, model CEPAT RECOVERY setelah beberapa hari, '
     'menunjukkan adaptabilitas melalui lag features.'),

    ('Apakah model ini bisa digunakan untuk trading riil?',
     'Model ini menunjukkan potensi baik (MAPE ~1.26%), tetapi untuk '
     'trading riil perlu pertimbangan: '
     '(1) Directional accuracy ~48% \u2014 bukan alat utama buy/sell; '
     '(2) Tidak memperhitungkan biaya transaksi, slippage, likuiditas; '
     '(3) Sebaiknya sebagai SALAH SATU input analisis, bukan satu-satunya; '
     '(4) Perlu kombinasi dengan fundamental dan sentimen; '
     '(5) Dashboard ditujukan sebagai alat bantu analisis, bukan trading bot.'),

    ('Apa keunggulan dashboard yang Anda buat?',
     'Dashboard memiliki keunggulan: '
     '(1) 8 tab komprehensif; '
     '(2) Fitur Freeze Data untuk konsistensi metrik; '
     '(3) Dual data source (Yahoo Finance + CSV lokal); '
     '(4) Real-time prediction; '
     '(5) Visualisasi interaktif Plotly (zoom, pan, hover); '
     '(6) Sentimen berita real-time; '
     '(7) Desain futuristik dengan custom CSS.'),

    ('Apa perbedaan penelitian Anda dengan Jange (2022)?',
     'Perbedaan utama: '
     '(1) Objek: Jange \u2192 Bank BCA (perbankan Indonesia), '
     'Saya \u2192 RTX Corporation (aerospace & defense AS); '
     '(2) Data: Jange \u2192 4 tahun, Saya \u2192 63+ tahun; '
     '(3) Fitur: Jange \u2192 SMA, EMA, MACD, RSI saja, '
     'Saya \u2192 43 fitur dari 9 kategori; '
     '(4) Approach: Jange \u2192 absolute price, '
     'Saya \u2192 percentage change; '
     '(5) Hasil: Jange \u2192 MAPE 4.01%, Saya \u2192 MAPE ~1.26% '
     '(3\u00d7 lebih baik); '
     '(6) Output: Jange \u2192 model saja, '
     'Saya \u2192 model + dashboard interaktif 8 tab.'),

    ('Apa itu Time Series Split dan kenapa tidak pakai K-Fold biasa?',
     'Time Series Split membagi data BERDASARKAN URUTAN WAKTU. '
     'Train selalu menggunakan data MASA LALU untuk memprediksi MASA DEPAN. '
     'K-Fold biasa mengacak data secara random \u2014 ini BAHAYA untuk '
     'time series karena model bisa "melihat" data masa depan saat training '
     '(data leakage). Contoh: jika data 2025 masuk ke training set dan '
     'data 2024 ke testing set, model sudah "tahu" apa yang terjadi '
     'di masa depan.'),

    ('Bagaimana memastikan model tidak overfitting?',
     'Pencegahan overfitting dilakukan melalui: '
     '(1) Regularization: L2 (reg_lambda=1.0); '
     '(2) Subsample: 0.8 \u2014 hanya 80% data per pohon; '
     '(3) Colsample_bytree: 0.8 \u2014 hanya 80% fitur per pohon; '
     '(4) min_child_weight: 10 \u2014 min 10 sampel per leaf; '
     '(5) Time-series split \u2014 model TIDAK pernah melihat data testing; '
     '(6) RobustScaler fit hanya pada training; '
     '(7) Evaluasi pada testing set yang completely unseen.'),

    ('Apa yang dimaksud Feature Importance berbasis Gain?',
     'Gain = peningkatan akurasi yang dihasilkan ketika suatu fitur '
     'digunakan untuk split pada pohon keputusan. Fitur dengan gain tinggi '
     'berarti secara signifikan membantu mengurangi error prediksi. '
     'Dalam penelitian ini, semua 43 fitur memiliki importance yang relatif '
     'MERATA (tidak ada fitur tunggal >10%). Ini menunjukkan model '
     'benar-benar menggunakan KOMBINASI indikator.'),
]

for i, (q, a) in enumerate(qa, 1):
    p = doc.add_paragraph()
    r = p.add_run(f'Q{i}: {q}')
    r.bold = True
    r.font.color.rgb = RGBColor(0, 51, 153)
    doc.add_paragraph(f'Jawaban: {a}')
    doc.add_paragraph('')

doc.add_page_break()

# =====================================================================
# BAGIAN 10: CHEAT SHEET
# =====================================================================
doc.add_heading('10. CHEAT SHEET UJIAN (HALAMAN TERAKHIR \u2014 BAWA INI!)',
                level=1)

doc.add_heading('ANGKA-ANGKA PENTING', level=2)
table = doc.add_table(rows=15, cols=2, style='Light Shading Accent 1')
cheat = [
    ('Data RTX', '2 April 1962 \u2013 15 Jan 2026 (63+ tahun)'),
    ('Records mentah', '~16.056'),
    ('Records bersih', '15.846 (setelah dropna)'),
    ('Jumlah fitur', '43 fitur teknikal (9 kategori)'),
    ('Split', '85% Training (13.469) / 15% Testing (2.377)'),
    ('Algoritma', 'XGBRegressor (regresi)'),
    ('Target', 'Percentage change harian'),
    ('Scaler', 'RobustScaler (fit pada training saja)'),
    ('MAPE', '~1.26% (benchmark Jange: 4.01%)'),
    ('R\u00b2', '~0.9971 (99.71% variance explained)'),
    ('RMSE', '~$1.50'),
    ('MAE', '~$1.00'),
    ('Directional Acc', '~48% (trade-off dari % change approach)'),
    ('Dashboard', 'Streamlit, 8 tabs, Plotly charts'),
]
for i, (k, v) in enumerate(cheat):
    table.rows[i].cells[0].text = k
    table.rows[i].cells[1].text = v

doc.add_paragraph('')

doc.add_heading('FORMULA KUNCI', level=2)
doc.add_paragraph('MAPE = (1/n) \u00d7 \u03a3 |Actual - Predicted| / |Actual| \u00d7 100%')
doc.add_paragraph('RMSE = \u221a[(1/n) \u00d7 \u03a3 (Actual - Predicted)\u00b2]')
doc.add_paragraph('R\u00b2 = 1 - [\u03a3(Actual-Predicted)\u00b2 / \u03a3(Actual-Mean)\u00b2]')
doc.add_paragraph('Target = Close(t+1)/Close(t) - 1')
doc.add_paragraph('Predicted_Price = Current_Price \u00d7 (1 + predicted_pct_change)')
doc.add_paragraph('XGBoost Obj = \u03a3 Loss(y\u1d62,\u0177\u1d62) + \u03a3 Regularization(f\u2096)')

doc.add_heading('5 JAWABAN PALING PENTING', level=2)
doc.add_paragraph(
    '1. "Kenapa directional accuracy rendah?" \u2192 Trade-off. '
    'Model optimal untuk magnitude, bukan arah. Perubahan harian <0.5%, '
    'sulit prediksi tanda.'
)
doc.add_paragraph(
    '2. "Kenapa sentimen tidak masuk model?" \u2192 Monitoring independen. '
    'Data berita terbatas 30 hari, tidak bisa cover 63 tahun training.'
)
doc.add_paragraph(
    '3. "Kenapa XGBoost bukan LSTM?" \u2192 Interpretable, fast, robust, '
    'feature importance. LSTM black-box.'
)
doc.add_paragraph(
    '4. "Kenapa 85:15?" \u2192 63 tahun data, 85% = banyak pola. '
    '15% = 7-8 tahun testing, cukup representatif.'
)
doc.add_paragraph(
    '5. "Apakah bisa untuk trading riil?" \u2192 Sebagai salah satu input '
    'analisis, bukan satu-satunya. Perlu kombinasi dengan fundamental & sentimen.'
)

doc.add_paragraph('')
p = doc.add_paragraph()
r = p.add_run('SEMOGA SUKSES UJIANNYA! \U0001f393')
r.bold = True
r.font.size = Pt(16)
r.font.color.rgb = RGBColor(0, 102, 0)
p.alignment = WD_ALIGN_PARAGRAPH.CENTER

# ===== SAVE =====
output_path = 'PANDUAN_UJIAN_HASIL_SKRIPSI.docx'
doc.save(output_path)
print(f'[SUCCESS] File saved: {output_path}')
print(f'Total paragraphs: {len(doc.paragraphs)}')
print(f'Total tables: {len(doc.tables)}')
