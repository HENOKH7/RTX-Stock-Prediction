# -*- coding: utf-8 -*-
"""
Script untuk menghasilkan dokumen .docx berisi analisis perbedaan
antara SKRIPSI dan Program Dashboard
"""
from docx import Document
from docx.shared import Inches, Pt, RGBColor, Cm
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.enum.style import WD_STYLE_TYPE
from docx.oxml.ns import qn
from docx.oxml import OxmlElement
import os

def set_cell_shading(cell, color):
    """Set background color for a table cell"""
    shading = OxmlElement('w:shd')
    shading.set(qn('w:fill'), color)
    shading.set(qn('w:val'), 'clear')
    cell._tc.get_or_add_tcPr().append(shading)

def add_table_row(table, cells_data, bold=False, bg_color=None):
    """Add a row to table with formatting"""
    row = table.add_row()
    for i, text in enumerate(cells_data):
        cell = row.cells[i]
        cell.text = str(text)
        for paragraph in cell.paragraphs:
            paragraph.style.font.size = Pt(10)
            for run in paragraph.runs:
                run.font.size = Pt(10)
                if bold:
                    run.bold = True
                    run.font.color.rgb = RGBColor(255, 255, 255)
        if bg_color:
            set_cell_shading(cell, bg_color)
    return row

doc = Document()

# ==================== STYLES ====================
style = doc.styles['Normal']
style.font.name = 'Times New Roman'
style.font.size = Pt(12)
style.paragraph_format.line_spacing = 1.5

# ==================== TITLE PAGE ====================
doc.add_paragraph()
doc.add_paragraph()

title = doc.add_paragraph()
title.alignment = WD_ALIGN_PARAGRAPH.CENTER
run = title.add_run('DOKUMEN ANALISIS PERBEDAAN\n')
run.bold = True
run.font.size = Pt(16)
run.font.color.rgb = RGBColor(0, 51, 102)

run = title.add_run('SKRIPSI vs PROGRAM DASHBOARD\n')
run.bold = True
run.font.size = Pt(14)
run.font.color.rgb = RGBColor(0, 51, 102)

doc.add_paragraph()

subtitle = doc.add_paragraph()
subtitle.alignment = WD_ALIGN_PARAGRAPH.CENTER
run = subtitle.add_run('"Penerapan Algoritma XGBoost untuk Deteksi Pola dan\n')
run.font.size = Pt(12)
run.italic = True
run = subtitle.add_run('Prediksi Harga Saham RTX Corporation (RTX)\n')
run.font.size = Pt(12)
run.italic = True
run = subtitle.add_run('dalam Konteks Analisis Pasar"')
run.font.size = Pt(12)
run.italic = True

doc.add_paragraph()
doc.add_paragraph()

info = doc.add_paragraph()
info.alignment = WD_ALIGN_PARAGRAPH.CENTER
run = info.add_run('Disusun oleh: Michael Henokh (213030503111)\n')
run.font.size = Pt(11)
run = info.add_run('Program Studi Teknik Informatika\n')
run.font.size = Pt(11)
run = info.add_run('Fakultas Teknik - Universitas Palangka Raya\n')
run.font.size = Pt(11)
run = info.add_run('Februari 2026')
run.font.size = Pt(11)

doc.add_page_break()

# ==================== DAFTAR ISI ====================
h = doc.add_heading('DAFTAR ISI', level=1)
h.runs[0].font.color.rgb = RGBColor(0, 51, 102)

toc_items = [
    ('1.', 'Ringkasan Eksekutif', '3'),
    ('2.', 'Metodologi Perbandingan', '3'),
    ('3.', 'Temuan Perbedaan', '4'),
    ('  3.1', 'PERBEDAAN #1: Hyperparameter XGBoost (Tabel 4.4)', '4'),
    ('  3.2', 'PERBEDAAN #2: Daftar Fitur & Periode SMA/EMA (Tabel 4.2)', '6'),
    ('  3.3', 'PERBEDAAN #3: Rasio Pembagian Dataset', '8'),
    ('  3.4', 'PERBEDAAN #4: Jumlah Lag Features', '9'),
    ('  3.5', 'PERBEDAAN #5: Fitur yang Tidak Ada di Program', '10'),
    ('  3.6', 'PERBEDAAN #6: Fitur Sentimen Berita sebagai Input Model', '11'),
    ('  3.7', 'PERBEDAAN #7: Jumlah Tab Dashboard', '12'),
    ('4.', 'Tabel Ringkasan Seluruh Perbedaan', '13'),
    ('5.', 'Rekomendasi Tindakan Perbaikan', '14'),
    ('6.', 'Kesimpulan', '15'),
]

for num, item, page in toc_items:
    p = doc.add_paragraph()
    p.paragraph_format.tab_stops.add_tab_stop(Cm(14))
    run = p.add_run(f'{num}\t{item}')
    run.font.size = Pt(11)

doc.add_page_break()

# ==================== BAB 1: RINGKASAN EKSEKUTIF ====================
h = doc.add_heading('1. Ringkasan Eksekutif', level=1)
h.runs[0].font.color.rgb = RGBColor(0, 51, 102)

doc.add_paragraph(
    'Dokumen ini menyajikan hasil analisis perbandingan menyeluruh antara '
    'konten yang tertulis dalam dokumen skripsi (SKRIPSI.docx) dengan implementasi '
    'aktual pada program dashboard (dashboard_app_advanced.py). '
    'Perbandingan dilakukan untuk memastikan konsistensi antara dokumentasi penelitian '
    'dan kode program yang dihasilkan.'
)

p = doc.add_paragraph()
run = p.add_run('Hasil Utama: ')
run.bold = True
run = p.add_run(
    'Ditemukan 7 (tujuh) perbedaan signifikan antara skripsi dan program. '
    'Perbedaan ini mencakup konfigurasi hyperparameter model, daftar fitur teknikal, '
    'rasio pembagian dataset, jumlah lag features, fitur yang hilang dari program, '
    'integrasi sentimen berita, dan jumlah tab dashboard. '
    'Setiap perbedaan diuraikan secara detail beserta lokasi persis dalam dokumen '
    'skripsi dan baris kode program yang terkait.'
)

# ==================== BAB 2: METODOLOGI ====================
doc.add_paragraph()
h = doc.add_heading('2. Metodologi Perbandingan', level=1)
h.runs[0].font.color.rgb = RGBColor(0, 51, 102)

doc.add_paragraph(
    'Perbandingan dilakukan dengan metode berikut:'
)
doc.add_paragraph('Ekstraksi teks dari SKRIPSI.docx (533 baris teks, termasuk tabel)', style='List Bullet')
doc.add_paragraph('Pembacaan kode sumber dashboard_app_advanced.py (3.663 baris kode)', style='List Bullet')
doc.add_paragraph('Cross-referencing setiap klaim teknis di skripsi dengan implementasi aktual di kode', style='List Bullet')
doc.add_paragraph('Identifikasi inkonsistensi pada: parameter, fitur, metrik, arsitektur, dan fungsionalitas', style='List Bullet')

p = doc.add_paragraph()
run = p.add_run('File yang dibandingkan:')
run.bold = True

tbl = doc.add_table(rows=1, cols=3)
tbl.style = 'Table Grid'
tbl.alignment = WD_TABLE_ALIGNMENT.CENTER
hdr = tbl.rows[0]
for i, text in enumerate(['Komponen', 'File', 'Ukuran']):
    hdr.cells[i].text = text
    for p_cell in hdr.cells[i].paragraphs:
        for r in p_cell.runs:
            r.bold = True
            r.font.color.rgb = RGBColor(255, 255, 255)
    set_cell_shading(hdr.cells[i], '003366')

add_table_row(tbl, ['Skripsi', 'SKRIPSI.docx', '533 baris teks (termasuk tabel)'])
add_table_row(tbl, ['Program', 'dashboard_app_advanced.py', '3.663 baris kode Python'])

doc.add_page_break()

# ==================== BAB 3: TEMUAN PERBEDAAN ====================
h = doc.add_heading('3. Temuan Perbedaan', level=1)
h.runs[0].font.color.rgb = RGBColor(0, 51, 102)

# ===== PERBEDAAN #1: HYPERPARAMETER =====
h2 = doc.add_heading('3.1 PERBEDAAN #1: Hyperparameter XGBoost', level=2)
h2.runs[0].font.color.rgb = RGBColor(153, 0, 0)

p = doc.add_paragraph()
run = p.add_run('Tingkat Keparahan: ')
run.bold = True
run = p.add_run('🔴 KRITIS')
run.bold = True
run.font.color.rgb = RGBColor(204, 0, 0)

p = doc.add_paragraph()
run = p.add_run('Lokasi di Skripsi: ')
run.bold = True
run = p.add_run('BAB IV → Tabel 4.4 "Konfigurasi Hyperparameter XGBoost"')

p = doc.add_paragraph()
run = p.add_run('Lokasi di Program: ')
run.bold = True
run = p.add_run('dashboard_app_advanced.py → Baris 453-466 (fungsi train_model())')

doc.add_paragraph(
    'Hyperparameter yang tercantum dalam Tabel 4.4 skripsi BERBEDA SIGNIFIKAN '
    'dengan yang diimplementasikan dalam kode program. Tabel berikut menunjukkan '
    'perbandingan detail setiap parameter:'
)

# Tabel hyperparameter
tbl = doc.add_table(rows=1, cols=5)
tbl.style = 'Table Grid'
tbl.alignment = WD_TABLE_ALIGNMENT.CENTER
headers = ['Parameter', 'Skripsi (Tabel 4.4)', 'Program (Baris 453-466)', 'Status', 'Dampak']
for i, text in enumerate(headers):
    tbl.rows[0].cells[i].text = text
    for p_cell in tbl.rows[0].cells[i].paragraphs:
        for r in p_cell.runs:
            r.bold = True
            r.font.color.rgb = RGBColor(255, 255, 255)
    set_cell_shading(tbl.rows[0].cells[i], '003366')

params = [
    ('n_estimators', '300', '500', '❌ BERBEDA', 'Jumlah pohon 67% lebih banyak'),
    ('max_depth', '4', '7', '❌ BERBEDA', 'Kedalaman hampir 2x lipat'),
    ('learning_rate', '0.05', '0.08', '❌ BERBEDA', 'Learning rate 60% lebih tinggi'),
    ('min_child_weight', '15', '10', '❌ BERBEDA', 'Kurang konservatif'),
    ('gamma', '0.3', '0.0', '❌ BERBEDA', 'Regularization dihilangkan total'),
    ('subsample', '0.8', '0.8', '✅ SAMA', '-'),
    ('colsample_bytree', '0.8', '0.8', '✅ SAMA', '-'),
    ('reg_alpha (L1)', '0.5', '0.0', '❌ BERBEDA', 'L1 regularization dihilangkan'),
    ('reg_lambda (L2)', '1.0', '1.0', '✅ SAMA', '-'),
    ('random_state', '42', '42', '✅ SAMA', '-'),
    ('objective', 'reg:squarederror', 'reg:squarederror', '✅ SAMA', '-'),
    ('importance_type', '(tidak disebutkan)', 'gain', '⚠️ TAMBAHAN', 'Tidak ada di skripsi'),
]

for row_data in params:
    add_table_row(tbl, row_data)

doc.add_paragraph()
p = doc.add_paragraph()
run = p.add_run('Analisis Dampak: ')
run.bold = True
run = p.add_run(
    'Dari 11 hyperparameter, 6 parameter BERBEDA (n_estimators, max_depth, learning_rate, '
    'min_child_weight, gamma, reg_alpha). Program menggunakan konfigurasi yang jauh lebih '
    '"agresif" — model lebih kompleks (depth lebih dalam), regularization lebih lemah '
    '(gamma=0.0, reg_alpha=0.0), dan learning rate lebih tinggi. '
    'Konfigurasi ini bisa menghasilkan metrik yang berbeda dari yang dilaporkan di skripsi. '
    'Selain itu, parameter importance_type="gain" ada di program tetapi tidak disebutkan di skripsi.'
)

p = doc.add_paragraph()
run = p.add_run('Rekomendasi Perbaikan: ')
run.bold = True
run.font.color.rgb = RGBColor(0, 102, 0)

doc.add_paragraph(
    'OPSI A (Perbaiki Program): Ubah hyperparameter di baris 453-466 agar sesuai Tabel 4.4 skripsi '
    '(n_estimators=300, max_depth=4, learning_rate=0.05, min_child_weight=15, gamma=0.3, reg_alpha=0.5). '
    'Tambahkan importance_type="gain" ke dalam Tabel 4.4 jika memang digunakan.'
)
doc.add_paragraph(
    'OPSI B (Perbaiki Skripsi): Update Tabel 4.4 di skripsi untuk mencerminkan parameter aktual '
    'yang digunakan program (n_estimators=500, max_depth=7, dst). Tambahkan penjelasan mengapa '
    'parameter berbeda dari search space yang didefinisikan di Bab III.'
)

doc.add_page_break()

# ===== PERBEDAAN #2: FITUR SMA/EMA =====
h2 = doc.add_heading('3.2 PERBEDAAN #2: Daftar Fitur & Periode SMA/EMA', level=2)
h2.runs[0].font.color.rgb = RGBColor(153, 0, 0)

p = doc.add_paragraph()
run = p.add_run('Tingkat Keparahan: ')
run.bold = True
run = p.add_run('🔴 KRITIS')
run.bold = True
run.font.color.rgb = RGBColor(204, 0, 0)

p = doc.add_paragraph()
run = p.add_run('Lokasi di Skripsi: ')
run.bold = True
run = p.add_run('BAB IV → Tabel 4.2 "Daftar 42 Fitur yang Digunakan dalam Model"')

p = doc.add_paragraph()
run = p.add_run('Lokasi di Program: ')
run.bold = True
run = p.add_run('dashboard_app_advanced.py → Baris 256-364 (fungsi engineer_features())')

doc.add_paragraph(
    'Tabel 4.2 skripsi mencantumkan 42 fitur dengan periode SMA dan EMA tertentu, '
    'namun implementasi program menggunakan periode yang BERBEDA dan beberapa fitur TIDAK ADA.'
)

# Sub-tabel SMA
p = doc.add_paragraph()
run = p.add_run('A. Perbedaan Periode SMA:')
run.bold = True

tbl = doc.add_table(rows=1, cols=4)
tbl.style = 'Table Grid'
tbl.alignment = WD_TABLE_ALIGNMENT.CENTER
for i, text in enumerate(['Fitur', 'Skripsi (Tabel 4.2)', 'Program', 'Status']):
    tbl.rows[0].cells[i].text = text
    for p_cell in tbl.rows[0].cells[i].paragraphs:
        for r in p_cell.runs:
            r.bold = True
            r.font.color.rgb = RGBColor(255, 255, 255)
    set_cell_shading(tbl.rows[0].cells[i], '003366')

sma_data = [
    ('SMA_5', 'TIDAK ADA', 'ADA (baris 275)', '⚠️ Ada di program, tidak di skripsi'),
    ('SMA_10', 'ADA (No.1)', 'ADA (baris 275)', '✅ SAMA'),
    ('SMA_20', 'ADA (No.2)', 'ADA (baris 275)', '✅ SAMA'),
    ('SMA_50', 'ADA (No.3)', 'TIDAK ADA sebagai fitur', '❌ Tidak ada di program'),
    ('SMA_200', 'ADA (No.4)', 'TIDAK ADA', '❌ Tidak ada di program'),
]
for row_data in sma_data:
    add_table_row(tbl, row_data)

doc.add_paragraph()

# Sub-tabel EMA
p = doc.add_paragraph()
run = p.add_run('B. Perbedaan Periode EMA:')
run.bold = True

tbl = doc.add_table(rows=1, cols=4)
tbl.style = 'Table Grid'
tbl.alignment = WD_TABLE_ALIGNMENT.CENTER
for i, text in enumerate(['Fitur', 'Skripsi (Tabel 4.2)', 'Program', 'Status']):
    tbl.rows[0].cells[i].text = text
    for p_cell in tbl.rows[0].cells[i].paragraphs:
        for r in p_cell.runs:
            r.bold = True
            r.font.color.rgb = RGBColor(255, 255, 255)
    set_cell_shading(tbl.rows[0].cells[i], '003366')

ema_data = [
    ('EMA_5', 'TIDAK ADA', 'ADA (baris 279)', '⚠️ Ada di program, tidak di skripsi'),
    ('EMA_10', 'TIDAK ADA', 'ADA (baris 279)', '⚠️ Ada di program, tidak di skripsi'),
    ('EMA_12', 'ADA (No.5)', 'Hanya untuk kalkulasi MACD', '❌ Tidak jadi fitur mandiri'),
    ('EMA_20', 'TIDAK ADA', 'ADA (baris 279)', '⚠️ Ada di program, tidak di skripsi'),
    ('EMA_26', 'ADA (No.6)', 'Hanya untuk kalkulasi MACD', '❌ Tidak jadi fitur mandiri'),
]
for row_data in ema_data:
    add_table_row(tbl, row_data)

doc.add_paragraph()
p = doc.add_paragraph()
run = p.add_run('Analisis Dampak: ')
run.bold = True
run = p.add_run(
    'Periode SMA dan EMA yang digunakan di program sangat berbeda dari yang didokumentasikan '
    'di skripsi. Skripsi menggunakan SMA standar analisis teknikal (10, 20, 50, 200) dan EMA standar MACD '
    '(12, 26), sedangkan program menggunakan periode jangka pendek (5, 10, 20) untuk kedua jenis MA. '
    'SMA_50 dan SMA_200 (indikator tren jangka panjang yang penting) tidak ada di program. '
    'Ini mempengaruhi validitas klaim bahwa model menggunakan "42 fitur" seperti yang tercantum di Tabel 4.2.'
)

p = doc.add_paragraph()
run = p.add_run('Rekomendasi Perbaikan: ')
run.bold = True
run.font.color.rgb = RGBColor(0, 102, 0)
doc.add_paragraph(
    'OPSI A (Perbaiki Program): Tambahkan SMA_50, SMA_200, EMA_12, EMA_26 sebagai fitur mandiri di fungsi '
    'engineer_features(). Hapus SMA_5, EMA_5, EMA_10, EMA_20 jika tidak ada di skripsi, '
    'ATAU tambahkan ke Tabel 4.2 skripsi.'
)
doc.add_paragraph(
    'OPSI B (Perbaiki Skripsi): Update Tabel 4.2 untuk mencerminkan fitur aktual di program '
    '(SMA: 5, 10, 20; EMA: 5, 10, 20).'
)

doc.add_page_break()

# ===== PERBEDAAN #3: RASIO SPLIT =====
h2 = doc.add_heading('3.3 PERBEDAAN #3: Rasio Pembagian Dataset', level=2)
h2.runs[0].font.color.rgb = RGBColor(153, 0, 0)

p = doc.add_paragraph()
run = p.add_run('Tingkat Keparahan: ')
run.bold = True
run = p.add_run('🟡 SEDANG')
run.bold = True
run.font.color.rgb = RGBColor(204, 153, 0)

p = doc.add_paragraph()
run = p.add_run('Lokasi di Skripsi: ')
run.bold = True

doc.add_paragraph(
    'BAB III Sub-bab "PraProcessing Data": "...pembagian rasio dataset sebesar 80% untuk '
    'data latih (Training Set) dan 20% untuk data uji (Testing Set)."'
)
doc.add_paragraph(
    'BAB IV Sub-bab "Pembagian Dataset": "Training Set: 12.676 records (80%), Testing Set: 3.170 records (20%)"'
)

p = doc.add_paragraph()
run = p.add_run('Lokasi di Program: ')
run.bold = True
run = p.add_run('dashboard_app_advanced.py → Baris 415: split_idx = int(len(X) * 0.85)')

doc.add_paragraph()
tbl = doc.add_table(rows=1, cols=3)
tbl.style = 'Table Grid'
tbl.alignment = WD_TABLE_ALIGNMENT.CENTER
for i, text in enumerate(['Aspek', 'Skripsi', 'Program']):
    tbl.rows[0].cells[i].text = text
    for p_cell in tbl.rows[0].cells[i].paragraphs:
        for r in p_cell.runs:
            r.bold = True
            r.font.color.rgb = RGBColor(255, 255, 255)
    set_cell_shading(tbl.rows[0].cells[i], '003366')

add_table_row(tbl, ['Rasio Training', '80%', '85%  ❌'])
add_table_row(tbl, ['Rasio Testing', '20%', '15%  ❌'])
add_table_row(tbl, ['Training Records', '12.676', '~13.469'])
add_table_row(tbl, ['Testing Records', '3.170', '~2.377'])

doc.add_paragraph()
p = doc.add_paragraph()
run = p.add_run('Catatan Tambahan: ')
run.bold = True
run = p.add_run(
    'Di skripsi BAB IV terdapat inkonsistensi internal — di satu tempat menyebutkan "rasio 80:20" '
    'tetapi di tempat lain menyebutkan "rasio 85:15". Program menggunakan 0.85 (85:15). '
    'Ini perlu diharmonisasi.'
)

p = doc.add_paragraph()
run = p.add_run('Rekomendasi Perbaikan: ')
run.bold = True
run.font.color.rgb = RGBColor(0, 102, 0)
doc.add_paragraph(
    'Pilih SATU rasio yang konsisten (80:20 atau 85:15) dan gunakan di SEMUA tempat — '
    'BAB III, BAB IV, dan kode program (baris 415).'
)

doc.add_paragraph()

# ===== PERBEDAAN #4: LAG FEATURES =====
h2 = doc.add_heading('3.4 PERBEDAAN #4: Jumlah Lag Features', level=2)
h2.runs[0].font.color.rgb = RGBColor(153, 0, 0)

p = doc.add_paragraph()
run = p.add_run('Tingkat Keparahan: ')
run.bold = True
run = p.add_run('🟡 SEDANG')
run.bold = True
run.font.color.rgb = RGBColor(204, 153, 0)

p = doc.add_paragraph()
run = p.add_run('Lokasi di Skripsi: ')
run.bold = True
run = p.add_run('BAB IV → Tabel 4.2 Nomor 34-39 (6 Lag Features)')

p = doc.add_paragraph()
run = p.add_run('Lokasi di Program: ')
run.bold = True
run = p.add_run('dashboard_app_advanced.py → Baris 338-340 (3 Lag Features)')

tbl = doc.add_table(rows=1, cols=4)
tbl.style = 'Table Grid'
tbl.alignment = WD_TABLE_ALIGNMENT.CENTER
for i, text in enumerate(['Lag Feature', 'Skripsi (Tabel 4.2)', 'Program', 'Status']):
    tbl.rows[0].cells[i].text = text
    for p_cell in tbl.rows[0].cells[i].paragraphs:
        for r in p_cell.runs:
            r.bold = True
            r.font.color.rgb = RGBColor(255, 255, 255)
    set_cell_shading(tbl.rows[0].cells[i], '003366')

lag_data = [
    ('Lag_1 (Close)', 'ADA (No.34)', 'ADA → Close_Lag_1', '✅ SAMA'),
    ('Lag_2 (Close)', 'ADA (No.35)', 'TIDAK ADA', '❌ BERBEDA'),
    ('Lag_3 (Close)', 'ADA (No.36)', 'TIDAK ADA', '❌ BERBEDA'),
    ('Lag_5 (Close)', 'ADA (No.37)', 'TIDAK ADA', '❌ BERBEDA'),
    ('Lag_10 (Close)', 'ADA (No.38)', 'TIDAK ADA', '❌ BERBEDA'),
    ('Lag_20 (Close)', 'ADA (No.39)', 'TIDAK ADA', '❌ BERBEDA'),
    ('Volume_Lag_1', 'TIDAK ADA', 'ADA (baris 339)', '⚠️ Ekstra di program'),
    ('Price_Change_Lag_1', 'TIDAK ADA', 'ADA (baris 340)', '⚠️ Ekstra di program'),
]
for row_data in lag_data:
    add_table_row(tbl, row_data)

doc.add_paragraph()
p = doc.add_paragraph()
run = p.add_run('Analisis: ')
run.bold = True
run = p.add_run(
    'Skripsi mendokumentasikan 6 lag features (Lag_1 sampai Lag_20) untuk harga Close saja, '
    'tetapi program hanya mengimplementasikan 1 lag Close (Lag_1) ditambah '
    'Volume_Lag_1 dan Price_Change_Lag_1 yang TIDAK ada di skripsi.'
)

doc.add_page_break()

# ===== PERBEDAAN #5: FITUR YANG TIDAK ADA =====
h2 = doc.add_heading('3.5 PERBEDAAN #5: Fitur Skripsi yang Tidak Ada di Program', level=2)
h2.runs[0].font.color.rgb = RGBColor(153, 0, 0)

p = doc.add_paragraph()
run = p.add_run('Tingkat Keparahan: ')
run.bold = True
run = p.add_run('🔴 KRITIS')
run.bold = True
run.font.color.rgb = RGBColor(204, 0, 0)

doc.add_paragraph(
    'Berikut adalah fitur yang terdaftar di Tabel 4.2 skripsi tetapi TIDAK diimplementasikan di program:'
)

tbl = doc.add_table(rows=1, cols=4)
tbl.style = 'Table Grid'
tbl.alignment = WD_TABLE_ALIGNMENT.CENTER
for i, text in enumerate(['No. di Tabel 4.2', 'Nama Fitur', 'Kategori', 'Keterangan']):
    tbl.rows[0].cells[i].text = text
    for p_cell in tbl.rows[0].cells[i].paragraphs:
        for r in p_cell.runs:
            r.bold = True
            r.font.color.rgb = RGBColor(255, 255, 255)
    set_cell_shading(tbl.rows[0].cells[i], '003366')

missing = [
    ('3', 'SMA_50', 'Moving Average', 'Tidak dihitung sebagai fitur model'),
    ('4', 'SMA_200', 'Moving Average', 'Tidak ada di program'),
    ('5', 'EMA_12', 'Moving Average', 'Hanya untuk MACD, bukan fitur mandiri'),
    ('6', 'EMA_26', 'Moving Average', 'Hanya untuk MACD, bukan fitur mandiri'),
    ('19', 'Volatility_30', 'Volatilitas', 'Tidak ada di program'),
    ('22', 'OBV', 'Volume', 'Tidak ada di program'),
    ('23', 'Volume_Price_Trend', 'Volume', 'Tidak ada di program'),
    ('24', 'MFI_14', 'Volume', 'Tidak ada di program'),
    ('25', 'Price_ROC_10', 'Price Dynamics', 'Tidak ada di program'),
    ('26', 'High_Low_Ratio', 'Price Dynamics', 'Program menggunakan High_Low_Pct (berbeda formula)'),
    ('27', 'Close_Open_Ratio', 'Price Dynamics', 'Tidak ada di program'),
    ('28', 'Intraday_Range', 'Price Dynamics', 'Tidak ada di program'),
    ('29', 'Distance_to_SMA50', 'Price Dynamics', 'Tidak ada (karena SMA_50 tidak ada)'),
    ('30', 'Price_Acceleration', 'Price Dynamics', 'Tidak ada di program'),
    ('31', 'Upper_Shadow', 'Price Dynamics', 'Tidak ada di program'),
    ('32', 'Lower_Shadow', 'Price Dynamics', 'Tidak ada di program'),
    ('33', 'Body_Size', 'Price Dynamics', 'Tidak ada di program'),
    ('35-39', 'Lag_2, 3, 5, 10, 20', 'Lag Features', 'Hanya Lag_1 yang ada'),
    ('42', 'Quarter', 'Temporal', 'Tidak ada di program'),
]
for row_data in missing:
    add_table_row(tbl, row_data)

doc.add_paragraph()
p = doc.add_paragraph()
run = p.add_run('Analisis: ')
run.bold = True
run = p.add_run(
    f'Dari 42 fitur di Tabel 4.2, setidaknya 19 fitur TIDAK DIIMPLEMENTASIKAN '
    'atau memiliki formula yang berbeda di program. Sebaliknya, program memiliki beberapa '
    'fitur TAMBAHAN yang TIDAK ada di Tabel 4.2 (seperti Price_SMA_5, Price_SMA_10, '
    'Price_SMA_20, Price_EMA_20, MACD_EMA_5, RSI_EMA_14, BB_Distance_20, ATR_Percent, '
    'Volume_Change, Price_Volume, Price_Change, Volatility_5d, Volatility_20d, '
    'Return_1d, Is_Month_End, Is_Month_Start).'
)

doc.add_page_break()

# ===== PERBEDAAN #6: SENTIMEN =====
h2 = doc.add_heading('3.6 PERBEDAAN #6: Fitur Sentimen Berita sebagai Input Model', level=2)
h2.runs[0].font.color.rgb = RGBColor(153, 0, 0)

p = doc.add_paragraph()
run = p.add_run('Tingkat Keparahan: ')
run.bold = True
run = p.add_run('🟡 SEDANG')
run.bold = True
run.font.color.rgb = RGBColor(204, 153, 0)

p = doc.add_paragraph()
run = p.add_run('Lokasi di Skripsi: ')
run.bold = True

doc.add_paragraph(
    'BAB III Sub-bab 3.2.2.4 "Ekstraksi Fitur Sentimen Berita": '
    '"...penelitian ini mengintegrasikan analisis sentimen berita sebagai salah satu fitur input model."'
)
doc.add_paragraph(
    'BAB IV Sub-bab "Rekayasa Fitur": "Selain indikator teknikal, penelitian ini juga mengintegrasikan '
    'fitur sentimen berita untuk menangkap dampak informasi non-teknikal..."'
)
doc.add_paragraph(
    'BAB I Tujuan Penelitian No.4: "Menganalisis kontribusi fitur sentimen berita terhadap peningkatan '
    'akurasi prediksi harga saham RTX Corporation dalam model XGBoost."'
)

p = doc.add_paragraph()
run = p.add_run('Kondisi di Program: ')
run.bold = True

doc.add_paragraph(
    'Program memiliki Tab 7 "Analisis Berita & Sentimen" (baris 2976-3298) yang mengambil '
    'berita melalui NewsAPI dan menganalisis sentimen menggunakan VADER. NAMUN, sentimen berita '
    'hanya ditampilkan sebagai VISUALISASI TERPISAH dan TIDAK diintegrasikan sebagai fitur input '
    'ke dalam model XGBoost.'
)
doc.add_paragraph(
    'Dalam fungsi engineer_features() (baris 256-364), TIDAK ADA kode yang menambahkan kolom '
    'sentimen (seperti compound_score, news_sentiment, atau sejenisnya) ke dalam DataFrame fitur. '
    'Model XGBoost hanya dilatih menggunakan indikator teknikal saja.'
)

p = doc.add_paragraph()
run = p.add_run('Analisis Dampak: ')
run.bold = True
run = p.add_run(
    'Ini berarti klaim di Tujuan Penelitian No.4 ("Menganalisis kontribusi fitur sentimen berita...") '
    'tidak dapat dibuktikan dengan implementasi saat ini. Dashboard menampilkan sentimen berita, '
    'tetapi sentimen tersebut tidak mempengaruhi hasil prediksi model sama sekali.'
)

p = doc.add_paragraph()
run = p.add_run('Rekomendasi: ')
run.bold = True
run.font.color.rgb = RGBColor(0, 102, 0)
doc.add_paragraph(
    'OPSI A: Implementasikan integrasi sentimen ke dalam model (tambahkan compound_score, '
    'positive_count, negative_count sebagai fitur di engineer_features()). '
    'OPSI B: Ubah narasi skripsi untuk menjelaskan bahwa sentimen berita hanya dianalisis secara '
    'terpisah (eksploratoris), bukan sebagai fitur input model, dan perbaiki Tujuan Penelitian No.4.'
)

doc.add_paragraph()

# ===== PERBEDAAN #7: JUMLAH TAB =====
h2 = doc.add_heading('3.7 PERBEDAAN #7: Jumlah Tab Dashboard', level=2)
h2.runs[0].font.color.rgb = RGBColor(153, 0, 0)

p = doc.add_paragraph()
run = p.add_run('Tingkat Keparahan: ')
run.bold = True
run = p.add_run('🟢 RINGAN')
run.bold = True
run.font.color.rgb = RGBColor(0, 153, 0)

p = doc.add_paragraph()
run = p.add_run('Lokasi di Skripsi: ')
run.bold = True
run = p.add_run(
    'BAB IV → "Multi-tab Interface: Dashboard terdiri dari 5 tabs utama: '
    '(1) Overview, (2) Technical Analysis, (3) Model Performance, '
    '(4) Future Predictions, (5) About"'
)

p = doc.add_paragraph()
run = p.add_run('Kondisi di Program: ')
run.bold = True
run = p.add_run(
    'Program memiliki 8 tab: (1) Ringkasan, (2) Prediksi Tanggal Spesifik, '
    '(3) Analisis Performa, (4) Prakiraan Masa Depan, (5) Analisis Teknikal, '
    '(6) Kalkulator Investasi, (7) Analisis Berita & Sentimen, (8) Optimasi Parameter SMA'
)

tbl = doc.add_table(rows=1, cols=3)
tbl.style = 'Table Grid'
tbl.alignment = WD_TABLE_ALIGNMENT.CENTER
for i, text in enumerate(['No', 'Tab di Skripsi (5 tab)', 'Tab di Program (8 tab)']):
    tbl.rows[0].cells[i].text = text
    for p_cell in tbl.rows[0].cells[i].paragraphs:
        for r in p_cell.runs:
            r.bold = True
            r.font.color.rgb = RGBColor(255, 255, 255)
    set_cell_shading(tbl.rows[0].cells[i], '003366')

tab_data = [
    ('1', 'Overview', 'Ringkasan ✅'),
    ('2', 'Technical Analysis', 'Analisis Teknikal ✅'),
    ('3', 'Model Performance', 'Analisis Performa ✅'),
    ('4', 'Future Predictions', 'Prakiraan Masa Depan ✅'),
    ('5', 'About', 'TIDAK ADA ❌ (digantikan tab lain)'),
    ('6', '—', 'Prediksi Tanggal Spesifik ⚠️ (tambahan)'),
    ('7', '—', 'Kalkulator Investasi ⚠️ (tambahan)'),
    ('8', '—', 'Analisis Berita & Sentimen ⚠️ (tambahan)'),
    ('9', '—', 'Optimasi Parameter SMA ⚠️ (tambahan)'),
]
for row_data in tab_data:
    add_table_row(tbl, row_data)

doc.add_paragraph()
p = doc.add_paragraph()
run = p.add_run('Rekomendasi: ')
run.bold = True
run.font.color.rgb = RGBColor(0, 102, 0)
run = p.add_run(
    'Update deskripsi di skripsi BAB IV untuk mencerminkan 8 tab yang sebenarnya. '
    'Tambahkan tab "About" atau hapus referensinya.'
)

doc.add_page_break()

# ==================== BAB 4: TABEL RINGKASAN ====================
h = doc.add_heading('4. Tabel Ringkasan Seluruh Perbedaan', level=1)
h.runs[0].font.color.rgb = RGBColor(0, 51, 102)

tbl = doc.add_table(rows=1, cols=5)
tbl.style = 'Table Grid'
tbl.alignment = WD_TABLE_ALIGNMENT.CENTER
for i, text in enumerate(['No', 'Aspek Perbedaan', 'Di Skripsi', 'Di Program', 'Severity']):
    tbl.rows[0].cells[i].text = text
    for p_cell in tbl.rows[0].cells[i].paragraphs:
        for r in p_cell.runs:
            r.bold = True
            r.font.color.rgb = RGBColor(255, 255, 255)
            r.font.size = Pt(9)
    set_cell_shading(tbl.rows[0].cells[i], '003366')

summary = [
    ('1', 'Hyperparameter XGBoost\n(Tabel 4.4)', 'n_est=300, depth=4,\nlr=0.05, gamma=0.3,\nalpha=0.5', 'n_est=500, depth=7,\nlr=0.08, gamma=0.0,\nalpha=0.0', '🔴 KRITIS'),
    ('2', 'Periode SMA', 'SMA 10, 20, 50, 200', 'SMA 5, 10, 20', '🔴 KRITIS'),
    ('3', 'Periode EMA', 'EMA 12, 26', 'EMA 5, 10, 20', '🔴 KRITIS'),
    ('4', 'Rasio Split Dataset', '80:20', '85:15', '🟡 SEDANG'),
    ('5', 'Jumlah Lag Features', '6 lag (Close)', '1 lag Close +\n2 fitur lain', '🟡 SEDANG'),
    ('6', 'Fitur yang hilang\ndari program', '19 fitur ada\ndi Tabel 4.2', 'Tidak\ndiimplementasikan', '🔴 KRITIS'),
    ('7', 'Fitur tambahan\ndi program', 'Tidak didokumentasi', '~16 fitur\ntambahan', '🟡 SEDANG'),
    ('8', 'Sentimen berita\nsebagai input model', 'Diintegrasikan ke\nmodel (Tujuan #4)', 'Hanya visualisasi,\nbukan fitur model', '🟡 SEDANG'),
    ('9', 'Jumlah tab dashboard', '5 tab', '8 tab', '🟢 RINGAN'),
    ('10', 'Total fitur klaim', '42 fitur', '~40 fitur\n(berbeda komposisi)', '🟡 SEDANG'),
]
for row_data in summary:
    add_table_row(tbl, row_data)

doc.add_page_break()

# ==================== BAB 5: REKOMENDASI ====================
h = doc.add_heading('5. Rekomendasi Tindakan Perbaikan', level=1)
h.runs[0].font.color.rgb = RGBColor(0, 51, 102)

doc.add_paragraph(
    'Berdasarkan analisis di atas, terdapat dua strategi perbaikan:'
)

h3 = doc.add_heading('Strategi A: Perbaiki PROGRAM agar sesuai SKRIPSI', level=3)
h3.runs[0].font.color.rgb = RGBColor(0, 102, 0)

doc.add_paragraph('Ubah hyperparameter di baris 453-466 sesuai Tabel 4.4 skripsi', style='List Number')
doc.add_paragraph('Tambahkan SMA_50, SMA_200, EMA_12, EMA_26 sebagai fitur mandiri', style='List Number')
doc.add_paragraph('Tambahkan semua 19 fitur yang hilang (OBV, MFI_14, VPT, Price_ROC_10, dll)', style='List Number')
doc.add_paragraph('Tambahkan Lag_2, Lag_3, Lag_5, Lag_10, Lag_20', style='List Number')
doc.add_paragraph('Ubah rasio split dari 0.85 menjadi 0.80 (baris 415)', style='List Number')
doc.add_paragraph('Integrasikan sentimen berita sebagai fitur model (bukan hanya visualisasi)', style='List Number')
doc.add_paragraph('Tambahkan fitur temporal "Quarter"', style='List Number')
doc.add_paragraph('Verifikasi ulang bahwa metrik MAPE=1.10% masih valid setelah perubahan', style='List Number')

p = doc.add_paragraph()
run = p.add_run('Kelebihan: ')
run.bold = True
run = p.add_run('Skripsi tidak perlu direvisi. Program akan 100% match dokumentasi.')
p = doc.add_paragraph()
run = p.add_run('Kekurangan: ')
run.bold = True
run = p.add_run('Metrik model (MAPE, R², dll) akan berubah dan mungkin tidak sebaik sebelumnya.')

doc.add_paragraph()

h3 = doc.add_heading('Strategi B: Perbaiki SKRIPSI agar sesuai PROGRAM', level=3)
h3.runs[0].font.color.rgb = RGBColor(0, 102, 153)

doc.add_paragraph('Update Tabel 4.4 dengan hyperparameter aktual program', style='List Number')
doc.add_paragraph('Revisi Tabel 4.2 dengan daftar fitur aktual yang digunakan program', style='List Number')
doc.add_paragraph('Perbaiki deskripsi rasio split (konsistenkan ke 85:15 atau 80:20)', style='List Number')
doc.add_paragraph('Sesuaikan jumlah lag features ke yang aktual (3 lag features)', style='List Number')
doc.add_paragraph('Revisi narasi sentimen berita — jelaskan sebagai analisis terpisah', style='List Number')
doc.add_paragraph('Update jumlah tab dashboard dari 5 menjadi 8', style='List Number')
doc.add_paragraph('Perbaiki Tujuan Penelitian No.4 terkait sentimen', style='List Number')
doc.add_paragraph('Re-generate tabel Kategori Fitur (Tabel 4.7) sesuai fitur aktual', style='List Number')

p = doc.add_paragraph()
run = p.add_run('Kelebihan: ')
run.bold = True
run = p.add_run('Program tidak perlu diubah, sehingga metrik tetap valid.')
p = doc.add_paragraph()
run = p.add_run('Kekurangan: ')
run.bold = True
run = p.add_run('Perlu revisi skripsi di banyak bagian (BAB I, III, IV, dan tabel-tabel).')

doc.add_paragraph()

h3 = doc.add_heading('Strategi C (REKOMENDASI): Pendekatan Hybrid', level=3)
h3.runs[0].font.color.rgb = RGBColor(153, 0, 102)

doc.add_paragraph(
    'Strategi yang paling efisien adalah kombinasi keduanya: '
    'Perbaiki beberapa hal minor di program DAN sesuaikan dokumentasi skripsi '
    'untuk mencerminkan implementasi final. Berikut prioritas:'
)

tbl = doc.add_table(rows=1, cols=4)
tbl.style = 'Table Grid'
tbl.alignment = WD_TABLE_ALIGNMENT.CENTER
for i, text in enumerate(['Prioritas', 'Tindakan', 'Perbaiki Di', 'Alasan']):
    tbl.rows[0].cells[i].text = text
    for p_cell in tbl.rows[0].cells[i].paragraphs:
        for r in p_cell.runs:
            r.bold = True
            r.font.color.rgb = RGBColor(255, 255, 255)
    set_cell_shading(tbl.rows[0].cells[i], '003366')

recs = [
    ('1 (Tinggi)', 'Sinkronkan hyperparameter', 'SKRIPSI Tabel 4.4', 'Mengubah parameter di program akan ubah metrik'),
    ('2 (Tinggi)', 'Sinkronkan daftar fitur', 'SKRIPSI Tabel 4.2', 'Menambah fitur di program berisiko merusak model'),
    ('3 (Tinggi)', 'Konsistenkan rasio split', 'KEDUA-DUANYA', 'Pilih satu rasio, gunakan di semua tempat'),
    ('4 (Sedang)', 'Sesuaikan lag features', 'SKRIPSI Tabel 4.2', 'Lebih mudah ubah dokumentasi'),
    ('5 (Sedang)', 'Klarifikasi sentimen berita', 'SKRIPSI BAB III, IV', 'Jelaskan sebagai analisis terpisah'),
    ('6 (Rendah)', 'Update jumlah tab', 'SKRIPSI BAB IV', 'Perubahan kosmetik, mudah diperbaiki'),
]
for row_data in recs:
    add_table_row(tbl, row_data)

doc.add_page_break()

# ==================== BAB 6: KESIMPULAN ====================
h = doc.add_heading('6. Kesimpulan', level=1)
h.runs[0].font.color.rgb = RGBColor(0, 51, 102)

doc.add_paragraph(
    'Dari hasil analisis perbandingan menyeluruh antara dokumen skripsi (SKRIPSI.docx) '
    'dan program dashboard (dashboard_app_advanced.py), ditemukan 10 perbedaan yang dikategorikan sebagai berikut:'
)

tbl = doc.add_table(rows=1, cols=3)
tbl.style = 'Table Grid'
tbl.alignment = WD_TABLE_ALIGNMENT.CENTER
for i, text in enumerate(['Kategori', 'Jumlah', 'Perbedaan']):
    tbl.rows[0].cells[i].text = text
    for p_cell in tbl.rows[0].cells[i].paragraphs:
        for r in p_cell.runs:
            r.bold = True
            r.font.color.rgb = RGBColor(255, 255, 255)
    set_cell_shading(tbl.rows[0].cells[i], '003366')

add_table_row(tbl, ['🔴 KRITIS', '4', 'Hyperparameter, SMA/EMA, Fitur hilang, EMA mandiri'])
add_table_row(tbl, ['🟡 SEDANG', '5', 'Rasio split, Lag features, Fitur tambahan, Sentimen, Jumlah fitur total'])
add_table_row(tbl, ['🟢 RINGAN', '1', 'Jumlah tab dashboard'])

doc.add_paragraph()
doc.add_paragraph(
    'Perbedaan-perbedaan ini TIDAK mempengaruhi fungsionalitas dasar program — '
    'dashboard tetap berjalan dengan baik dan menghasilkan prediksi yang valid. '
    'Namun, untuk keperluan sidang dan konsistensi akademis, sangat disarankan '
    'untuk menyinkronkan dokumentasi skripsi dengan implementasi aktual program, '
    'atau sebaliknya, agar tidak terjadi pertanyaan dari penguji mengenai '
    'ketidaksesuaian antara apa yang tertulis dan apa yang dijalankan.'
)

p = doc.add_paragraph()
run = p.add_run(
    'Dokumen bagian skripsi yang HARUS diperbaiki (minimum):\n'
)
run.bold = True

affected_parts = [
    'BAB I → Tujuan Penelitian No.4 (sentimen berita)',
    'BAB III → Sub-bab PraProcessing Data (rasio split)',
    'BAB III → Sub-bab Hyperparameter Tuning (search space)',
    'BAB IV → Tabel 4.2 (daftar 42 fitur)',
    'BAB IV → Tabel 4.4 (konfigurasi hyperparameter)',
    'BAB IV → Sub-bab Pembagian Dataset (rasio & jumlah records)',
    'BAB IV → Sub-bab Implementasi Dashboard (jumlah tab)',
    'BAB IV → Tabel 4.7 (kategori fitur & kontribusi)',
]
for part in affected_parts:
    doc.add_paragraph(part, style='List Bullet')

# ==================== SAVE ====================
output_path = os.path.join(
    r'c:\Users\MSI_PKY\OneDrive\Documents\skripsi\Program_Test8',
    'ANALISIS_PERBEDAAN_SKRIPSI_VS_PROGRAM.docx'
)
doc.save(output_path)
print(f'\n{"="*60}')
print(f'DOKUMEN BERHASIL DIBUAT!')
print(f'File: {output_path}')
print(f'{"="*60}')
