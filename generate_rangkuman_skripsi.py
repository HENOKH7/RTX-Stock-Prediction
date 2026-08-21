from __future__ import annotations

from pathlib import Path
import re

from docx import Document
from docx.shared import Pt, Inches
from docx.enum.text import WD_ALIGN_PARAGRAPH

INPUT = Path('SKRIPSI.docx')
OUTPUT = Path('RANGKUMAN_LENGKAP_SKRIPSI.docx')


def clean(text: str) -> str:
    text = text.replace('\t', ' ').replace('\n', ' ').strip()
    return re.sub(r'\s+', ' ', text)


def sentencize(text: str) -> list[str]:
    text = clean(text)
    if not text:
        return []
    parts = re.split(r'(?<=[.!?])\s+', text)
    return [p.strip() for p in parts if len(p.strip()) >= 20]


def first_sentences(paragraphs: list[str], count: int) -> list[str]:
    out: list[str] = []
    for para in paragraphs:
        for s in sentencize(para):
            out.append(s)
            if len(out) >= count:
                return out
    return out


def extract_between(paras: list[str], start_key: str, end_key: str | None = None) -> list[str]:
    start = next((i for i, t in enumerate(paras) if start_key.lower() in t.lower()), None)
    if start is None:
        return []
    end = len(paras)
    if end_key:
        end = next((i for i in range(start + 1, len(paras)) if end_key.lower() in paras[i].lower()), len(paras))
    return [clean(x) for x in paras[start + 1:end] if clean(x)]


def add_heading(doc: Document, text: str, level: int = 1):
    p = doc.add_heading(text, level=level)
    if p.runs:
        p.runs[0].font.name = 'Calibri'
    return p


def add_bullet(doc: Document, text: str):
    p = doc.add_paragraph(style='List Bullet')
    r = p.add_run(text)
    r.font.name = 'Calibri'
    r.font.size = Pt(11)
    return p


def add_number(doc: Document, text: str):
    p = doc.add_paragraph(style='List Number')
    r = p.add_run(text)
    r.font.name = 'Calibri'
    r.font.size = Pt(11)
    return p


def add_table(doc: Document, title: str, headers: list[str], rows: list[list[str]]):
    add_heading(doc, title, 2)
    table = doc.add_table(rows=1, cols=len(headers))
    table.style = 'Table Grid'
    hdr = table.rows[0].cells
    for i, h in enumerate(headers):
        hdr[i].text = h
    for row in rows:
        cells = table.add_row().cells
        for i, val in enumerate(row):
            cells[i].text = val
    doc.add_paragraph('')


def safe_rows(table: Document, table_idx: int, max_rows: int | None = None):
    rows = []
    t = table.tables[table_idx]
    limit = len(t.rows) if max_rows is None else min(max_rows, len(t.rows))
    for r in t.rows[:limit]:
        rows.append([clean(c.text) for c in r.cells])
    return rows


def main():
    if not INPUT.exists():
        raise FileNotFoundError(INPUT)

    src = Document(str(INPUT))
    paras = [clean(p.text) for p in src.paragraphs]
    
    bab4_start = next((i for i, t in enumerate(paras) if t.startswith('BAB IV') and i > 250), 304)
    bab5_start = next((i for i, t in enumerate(paras) if t.startswith('BAB V') and i > bab4_start), 507)

    latar = extract_between(paras, 'Latar Belakang', 'Rumusan Masalah')
    rumusan = extract_between(paras, 'Rumusan Masalah', 'Batasan Masalah')
    batasan = extract_between(paras, 'Batasan Masalah', 'Tujuan Penelitian')
    tujuan = extract_between(paras, 'Tujuan Penelitian', 'Manfaat Penelitian')
    manfaat = extract_between(paras, 'Manfaat Penelitian', 'Sistematika Penulisan')
    bab2_xgb = extract_between(paras, 'XGBoost', 'Analisis Teknikal')
    bab2_sent = extract_between(paras, 'Analisis Berita dan Sentimen dengan VADER', 'BAB III')
    bab4 = [x for x in paras[bab4_start + 1:bab5_start] if x]

    # Quick numeric facts from source text
    facts = []
    for key in [
        ('records mentah', '16.056'),
        ('records setelah cleaning', '15.846'),
        ('fitur akhir', '43 fitur'),
        ('training set', '13.469'),
        ('testing set', '2.377'),
        ('MAPE', '1.23%'),
        ('RMSE', '$1.50'),
        ('MAE', '$0.99'),
        ('R2', '0.9972'),
        ('Directional Accuracy', '48.4%'),
    ]:
        if key[1] in '\n'.join(paras):
            facts.append(f'{key[0]}: {key[1]}')

    out = Document()
    normal = out.styles['Normal']
    normal.font.name = 'Calibri'
    normal.font.size = Pt(11)

    sec = out.sections[0]
    sec.top_margin = Inches(0.7)
    sec.bottom_margin = Inches(0.7)
    sec.left_margin = Inches(0.8)
    sec.right_margin = Inches(0.8)

    title = out.add_paragraph()
    title.alignment = WD_ALIGN_PARAGRAPH.CENTER
    r = title.add_run('RANGKUMAN LENGKAP SKRIPSI\n')
    r.bold = True
    r.font.size = Pt(20)
    r2 = title.add_run('Penerapan Algoritma XGBoost untuk Prediksi Harga Saham RTX Corporation (RTX)\n')
    r2.bold = True
    r2.font.size = Pt(15)
    r3 = title.add_run('Bahan belajar ringkas namun detail')
    r3.italic = True

    out.add_paragraph('')
    add_heading(out, '1. Inti Penelitian', 1)
    add_bullet(out, 'Penelitian ini memprediksi harga saham RTX Corporation menggunakan algoritma XGBoost berbasis data historis panjang.')
    add_bullet(out, 'Model memanfaatkan 43 fitur teknikal hasil feature engineering dari data harga dan volume saham.')
    add_bullet(out, 'Dashboard interaktif dibuat untuk menyajikan prediksi, evaluasi, indikator teknikal, dan analisis berita/sentimen.')
    add_bullet(out, 'Analisis sentimen VADER berfungsi sebagai konteks non-teknikal dan bukan input model utama XGBoost.')

    add_heading(out, '2. BAB I - Pendahuluan', 1)
    add_heading(out, '2.1 Latar Belakang', 2)
    for s in first_sentences(latar, 5):
        add_bullet(out, s)
    add_heading(out, '2.2 Rumusan Masalah', 2)
    for s in first_sentences(rumusan, 2):
        add_number(out, s)
    add_heading(out, '2.3 Batasan Masalah', 2)
    for s in first_sentences(batasan, 5):
        add_bullet(out, s)
    add_heading(out, '2.4 Tujuan Penelitian', 2)
    for s in first_sentences(tujuan, 4):
        add_number(out, s)
    add_heading(out, '2.5 Manfaat Penelitian', 2)
    for s in first_sentences(manfaat, 4):
        add_bullet(out, s)

    add_heading(out, '3. BAB II - Landasan Teori', 1)
    add_heading(out, '3.1 XGBoost', 2)
    for s in first_sentences(bab2_xgb, 6):
        add_bullet(out, s)
    add_heading(out, '3.2 Analisis Teknikal', 2)
    add_bullet(out, 'Indikator yang digunakan mencakup SMA, EMA, MACD, RSI, Bollinger Bands, Stochastic Oscillator, ATR, volume, lag features, temporal features, dan returns/volatility.')
    add_bullet(out, 'Indikator teknikal dipakai untuk menangkap tren, momentum, volatilitas, dan dinamika harga jangka pendek sampai menengah.')
    add_heading(out, '3.3 Analisis Berita dan Sentimen dengan VADER', 2)
    for s in first_sentences(bab2_sent, 5):
        add_bullet(out, s)
    add_heading(out, '3.4 Dashboard Interaktif', 2)
    add_bullet(out, 'Dashboard menyatukan prediksi, sinyal teknikal, sentimen berita, dan visualisasi model dalam satu antarmuka.')
    add_bullet(out, 'Tab yang tersedia mencakup ringkasan, prediksi tanggal spesifik, performa model, prakiraan masa depan, analisis teknikal, kalkulator investasi, berita/sentimen, dan optimasi SMA.')

    add_heading(out, '4. BAB III - Metodologi Penelitian', 1)
    add_bullet(out, 'Data diambil dari Yahoo Finance API dengan rentang historis panjang untuk menangkap berbagai kondisi pasar.')
    add_bullet(out, 'Pembagian data menggunakan time-series split 85% training dan 15% testing.')
    add_bullet(out, 'Feature engineering menghasilkan 43 fitur teknikal setelah preprocessing dan pembersihan data.')
    add_bullet(out, 'Model XGBoost dilatih dengan hyperparameter tetap agar hasil eksperimen konsisten.')
    add_bullet(out, 'Evaluasi dilakukan dengan MAPE, RMSE, MAE, R2 Score, dan Directional Accuracy.')

    add_heading(out, '5. BAB IV - Hasil dan Pembahasan', 1)
    add_bullet(out, 'Bab ini adalah bagian terpenting karena berisi angka, tabel, hasil, dan interpretasi model.')
    add_bullet(out, 'Pembahasan harus dipahami dengan menghubungkan angka statistik, proses preprocessing, hasil model, dan contoh prediksi.')

    add_heading(out, '5.1 Data Penelitian dan Statistik Deskriptif', 2)
    add_bullet(out, 'Periode data: 2 April 1962 sampai 15 Januari 2026.')
    add_bullet(out, 'Data mentah: 16.056 records; data setelah cleaning: 15.846 records.')
    add_bullet(out, 'Harga close minimum: $0.07; maksimum: $201.92; rata-rata: $20.74; standar deviasi: $31.42.')
    add_bullet(out, 'Volume rata-rata: 4.470.847; volume maksimum: 63.223.770.')

    add_table(out, 'Tabel Ringkas Statistik Deskriptif', ['Variabel', 'Nilai Penting'], [
        ['Open', 'Min $0.07, Max $200.09, Mean $20.74, Std $31.42'],
        ['High', 'Min $0.08, Max $202.17, Mean $20.93, Std $31.70'],
        ['Low', 'Min $0.07, Max $199.58, Mean $20.55, Std $31.13'],
        ['Close', 'Min $0.07, Max $201.92, Mean $20.74, Std $31.42'],
        ['Volume', 'Min 0, Max 63.223.770, Mean 4.470.847, Std 3.707.186'],
    ])

    add_heading(out, '5.2 Pembagian Data Training dan Testing', 2)
    add_bullet(out, 'Dataset dibagi menggunakan pendekatan time-series split, bukan shuffle acak.')
    add_bullet(out, 'Training set berisi 13.469 records (85%).')
    add_bullet(out, 'Testing set berisi 2.377 records (15%).')
    add_bullet(out, 'Testing set setara sekitar 7-8 tahun trading days, sehingga validasi model cukup substansial.')

    add_heading(out, '5.3 Preprocessing dan Feature Engineering', 2)
    add_bullet(out, 'Setelah feature engineering, jumlah kolom menjadi 49; setelah cleaning, fitur aktif yang dipakai model menjadi 43.')
    add_bullet(out, 'Missing values terutama muncul akibat rolling calculation di awal periode, lalu dibersihkan menggunakan dropna dan fill yang aman.')
    add_table(out, 'Tabel Ringkas Preprocessing', ['Tahap', 'Jumlah Records', 'Jumlah Fitur', 'Missing Values', 'Catatan'], [
        ['Data Mentah', '16.056', '6', '0', 'Data dari Yahoo Finance'],
        ['Setelah Feature Engineering', '16.056', '49', '20 baris awal', 'Rolling calculations (6 original + 43 engineered)'],
        ['Setelah Cleaning', '15.846', '49', '0', 'Ready for training'],
        ['Fitur yang Digunakan', '15.846', '43', '0', 'Exclude target & variabel dasar'],
    ])

    add_heading(out, '5.4 Kategori 43 Fitur', 2)
    add_bullet(out, 'Kategori fitur: Moving Averages, Price Position, Momentum, Volatility, Volume, Price Dynamics, Lag Features, Temporal Features, dan Returns/Volatility.')
    add_table(out, 'Tabel Kategori 43 Fitur', ['Kategori Fitur', 'Jumlah', 'Persentase', 'Peran'], [
        ['Moving Averages (SMA & EMA)', '6', '13.95%', 'Menangkap tren jangka pendek hingga menengah'],
        ['Price Position', '4', '9.30%', 'Mengukur posisi harga relatif terhadap moving average'],
        ['Momentum Indicators', '8', '18.60%', 'Mengukur kekuatan dan arah pergerakan harga'],
        ['Volatility Indicators', '8', '18.60%', 'Mengidentifikasi volatilitas dan kondisi pasar'],
        ['Volume Indicators', '4', '9.30%', 'Validasi pergerakan harga dengan aktivitas trading'],
        ['Price Dynamics', '3', '6.98%', 'Menangkap dinamika perubahan harga'],
        ['Lag Features', '3', '6.98%', 'Temporal dependency dan pola historis'],
        ['Temporal Features', '4', '9.30%', 'Efek musiman dan siklus waktu'],
        ['Returns & Volatility', '3', '6.98%', 'Volatilitas historis berbasis return'],
    ])

    add_heading(out, '5.5 Hyperparameter XGBoost', 2)
    add_bullet(out, 'Model memakai 500 trees, max_depth 7, learning_rate 0.08, subsample 0.8, colsample_bytree 0.8, dan reg_lambda 1.0.')
    add_table(out, 'Tabel Konfigurasi Hyperparameter', ['Parameter', 'Nilai', 'Fungsi'], [
        ['n_estimators', '500', 'Jumlah decision trees yang dibangun secara iteratif'],
        ['max_depth', '7', 'Kedalaman maksimum tree untuk menangkap pola kompleks'],
        ['learning_rate', '0.08', 'Tingkat pembelajaran / shrinkage factor'],
        ['min_child_weight', '10', 'Minimum sum of instance weight untuk child node'],
        ['gamma', '0.0', 'Minimum loss reduction untuk split'],
        ['subsample', '0.8', 'Proporsi sampel untuk training tiap tree'],
        ['colsample_bytree', '0.8', 'Proporsi fitur untuk setiap tree'],
        ['reg_alpha', '0.0', 'L1 regularization'],
        ['reg_lambda', '1.0', 'L2 regularization'],
        ['importance_type', 'gain', 'Metode feature importance'],
        ['random_state', '42', 'Seed reproduksibilitas'],
    ])

    add_heading(out, '5.6 Evaluasi Model pada Testing Set', 2)
    add_bullet(out, 'MAPE = 1.23% menunjukkan error relatif sangat kecil; akurasi harga sekitar 98.77%.')
    add_bullet(out, 'RMSE = $1.50 berarti rata-rata galat dalam dollar kecil terhadap rentang harga saham.')
    add_bullet(out, 'MAE = $0.99 menunjukkan error absolut rata-rata kurang dari $1.')
    add_bullet(out, 'R2 Score = 0.9972 berarti model menjelaskan 99.72% variasi harga.')
    add_bullet(out, 'Directional Accuracy = 48.4% artinya arah naik/turun masih lebih sulit daripada memprediksi level harga.')
    add_table(out, 'Tabel Hasil Evaluasi Model', ['Metrik', 'Nilai', 'Interpretasi'], [
        ['MAPE', '1.23%', 'Error rata-rata 1.23%, akurasi sekitar 98.77%'],
        ['RMSE', '$1.50', 'Root Mean Square Error dalam dollar'],
        ['MAE', '$0.99', 'Mean Absolute Error kurang dari $1'],
        ['R2 Score', '0.9972', 'Model menjelaskan 99.72% variasi harga'],
        ['Directional Accuracy', '48.4%', 'Akurasi prediksi arah naik/turun'],
    ])

    add_heading(out, '5.7 Analisis Sampel Prediksi 5 Hari Terakhir', 2)
    add_bullet(out, '09 Jan 2026: actual $193.85, prediksi $188.62, error -$5.23 (-2.70%).')
    add_bullet(out, '12 Jan 2026: actual $194.08, prediksi $193.97, error -$0.11 (-0.06%).')
    add_bullet(out, '13 Jan 2026: actual $198.84, prediksi $194.20, error -$4.64 (-2.33%).')
    add_bullet(out, '14 Jan 2026: actual $199.83, prediksi $198.97, error -$0.86 (-0.43%).')
    add_bullet(out, '15 Jan 2026: actual $201.92, prediksi $199.96, error -$1.96 (-0.97%).')
    add_bullet(out, 'Rata-rata 5 hari terakhir: actual $197.70, prediksi $195.14, error rata-rata -$2.56 atau -1.30%.')
    add_table(out, 'Tabel Sampel Prediksi', ['Tanggal', 'Actual Price', 'Predicted Price', 'Error', '% Error'], [
        ['09 Jan 2026', '$193.85', '$188.62', '-$5.23', '-2.70%'],
        ['12 Jan 2026', '$194.08', '$193.97', '-$0.11', '-0.06%'],
        ['13 Jan 2026', '$198.84', '$194.20', '-$4.64', '-2.33%'],
        ['14 Jan 2026', '$199.83', '$198.97', '-$0.86', '-0.43%'],
        ['15 Jan 2026', '$201.92', '$199.96', '-$1.96', '-0.97%'],
        ['Average', '$197.70', '$195.14', '-$2.56', '-1.30%'],
    ])

    add_heading(out, '5.8 Interpretasi Angka Penting', 2)
    for s in [
        '16.056 data mentah menunjukkan data historis sangat panjang.',
        '15.846 data setelah cleaning menunjukkan pembersihan data berjalan efektif.',
        '43 fitur aktif menandakan model memanfaatkan sinyal teknikal yang kaya.',
        '13.469 training dan 2.377 testing menunjukkan pembagian data masih seimbang untuk evaluasi.',
        'MAPE 1.23% adalah metrik paling penting untuk menjelaskan bahwa model sangat akurat pada level harga.',
        'Directional Accuracy 48.4% mengingatkan bahwa arah harga tetap sulit karena dipengaruhi faktor eksternal.',
    ]:
        add_bullet(out, s)

    add_heading(out, '5.9 Implementasi Dashboard', 2)
    add_bullet(out, 'Dashboard terdiri dari 8 tab: ringkasan, prediksi tanggal spesifik, performa model, prakiraan masa depan, analisis teknikal, kalkulator investasi, berita & sentimen, dan optimasi SMA.')
    add_bullet(out, 'Tab sentimen memakai NewsAPI + VADER untuk membaca berita RTX secara near real-time.')
    add_bullet(out, 'Tab teknikal menampilkan SMA, EMA, RSI, MACD, Bollinger Bands, volume, ATR, dan indikator lain secara visual.')

    add_heading(out, '6. BAB V - Kesimpulan', 1)
    for s in first_sentences(extract_between(paras, 'BAB V', None), 5):
        add_bullet(out, s)
    add_bullet(out, 'Kesimpulan utama: XGBoost sangat kuat untuk prediksi level harga saham RTX pada data historis panjang.')
    add_bullet(out, 'Kombinasi model, dashboard, dan sentimen membuat skripsi ini lebih informatif dan praktis.')

    add_heading(out, '7. Hal yang Harus Diingat Saat Belajar', 1)
    for s in [
        'Perbedaan antara level harga dan arah harga itu penting.',
        'Sentimen berita hanya konteks tambahan, bukan fitur model utama.',
        '43 fitur bukan data mentah, melainkan hasil feature engineering.',
        '85:15 split adalah split time-series, bukan shuffle acak.',
        'MAPE 1.23% adalah angka kunci yang paling sering ditanya penguji.',
    ]:
        add_number(out, s)

    add_heading(out, '8. Ringkasan Cepat', 1)
    quick = out.add_table(rows=1, cols=2)
    quick.style = 'Table Grid'
    quick.cell(0, 0).text = 'Aspek'
    quick.cell(0, 1).text = 'Nilai / Penjelasan'
    quick_data = [
        ('Total data mentah', '16.056 records'),
        ('Data setelah cleaning', '15.846 records'),
        ('Jumlah fitur akhir', '43 fitur'),
        ('Split data', '85% training / 15% testing'),
        ('Hyperparameter utama', 'n_estimators=500, max_depth=7, learning_rate=0.08'),
        ('MAPE', '1.23%'),
        ('RMSE', '$1.50'),
        ('MAE', '$0.99'),
        ('R2', '0.9972'),
        ('Directional Accuracy', '48.4%'),
        ('Error sample rata-rata', '-1.30%'),
        ('Prediksi paling akurat', '12 Jan 2026: -$0.11 (-0.06%)'),
    ]
    for a, b in quick_data:
        row = quick.add_row().cells
        row[0].text = a
        row[1].text = b
    for row in quick.rows:
        for cell in row.cells:
            for p in cell.paragraphs:
                for run in p.runs:
                    run.font.size = Pt(10)

    out.save(str(OUTPUT))
    print(f'Created {OUTPUT.resolve()}')


if __name__ == '__main__':
    main()
