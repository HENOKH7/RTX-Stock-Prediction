from docx import Document

doc = Document('SKRIPSI.docx')

print("=" * 80)
print("ANALISIS REVISI DOSEN - PENGECEKAN SKRIPSI.docx")
print("=" * 80)

# Extract all paragraphs with chapter info
print("\n[1] STRUKTUR BAB:\n")
for i, para in enumerate(doc.paragraphs):
    text = para.text.strip()
    if any(keyword in text for keyword in ['BAB I', 'BAB II', 'BAB III', 'BAB IV', 'BAB V']):
        print(f"  [{i}] {text}")

# Look for key revision points
paragraphs_text = [p.text for p in doc.paragraphs]
full_text = '\n'.join(paragraphs_text)

print("\n[2] PENGECEKAN REVISI DOSEN:\n")

# Revisi 1: Sentimen Analysis + VADER
print("✓ Revisi Ketua Penguji - Point 1: Analisis Sentimen")
if 'sentimen' in full_text.lower() or 'sentiment' in full_text.lower():
    print("  ✓ 'Sentimen/Sentiment' ditemukan")
    # Count mentions
    sentimen_count = full_text.lower().count('sentimen')
    sentiment_count = full_text.lower().count('sentiment')
    print(f"    - Jumlah penyebutan sentimen: {sentimen_count + sentiment_count} kali")
else:
    print("  ✗ 'Sentimen/Sentiment' TIDAK ditemukan")

if 'VADER' in full_text:
    print("  ✓ 'VADER' ditemukan")
    vader_count = full_text.count('VADER')
    print(f"    - Jumlah penyebutan VADER: {vader_count} kali")
else:
    print("  ✗ 'VADER' TIDAK ditemukan")

# Revisi 2: XGBoost justification
print("\n✓ Revisi Ketua Penguji - Point 2: Pemilihan XGBoost")
if 'XGBoost' in full_text:
    print("  ✓ 'XGBoost' ditemukan")
    xgboost_count = full_text.count('XGBoost')
    print(f"    - Jumlah penyebutan XGBoost: {xgboost_count} kali")
else:
    print("  ✗ 'XGBoost' TIDAK ditemukan")

# Revisi 3: Data split periode
print("\n✓ Revisi Ketua Penguji - Point 3: Periode Data Training & Testing")
if '85%' in full_text or '15%' in full_text:
    print("  ✓ Data split ratio ditemukan")
elif '80%' in full_text or '20%' in full_text:
    print("  ⚠ Split ratio yang berbeda ditemukan (80-20 bukan 85-15)")
else:
    print("  ✗ Data split ratio TIDAK tertera dengan jelas")

# Check for year ranges
if '2021' in full_text and '2026' in full_text:
    print("  ✓ Mencakup artikel 2021-2026")
elif '2021' in full_text:
    print("  ⚠ Ada artikel 2021 tapi belum ada 2026")
else:
    print("  ✗ Belum ada artikel tahun 2021-2026")

# Revisi 4: Dashboard
print("\n✓ Revisi Ketua Penguji - Point 4: Dashboard App")
if 'dashboard' in full_text.lower():
    print("  ✓ 'Dashboard' ditemukan")
    dashboard_count = full_text.lower().count('dashboard')
    print(f"    - Jumlah penyebutan dashboard: {dashboard_count} kali")
else:
    print("  ✗ 'Dashboard' TIDAK ditemukan")

# Additional checks
print("\n[3] PENGECEKAN TAMBAHAN:\n")

# Check for citations/references
if full_text.count('et al.') > 5:
    print(f"  ✓ Sudah ada '{full_text.count('et al.')}' sitasi yang baik")
else:
    print(f"  ⚠ Hanya '{full_text.count('et al.')}' sitasi, mungkin perlu lebih banyak")

# Check document length
print(f"  ✓ Total paragraf: {len(doc.paragraphs)}")
print(f"  ✓ Perkiraan halaman: ~{len(doc.paragraphs) // 25} halaman")

print("\n" + "=" * 80)
print("REKOMENDASI:")
print("=" * 80)

missing_items = []
if 'VADER' not in full_text:
    missing_items.append("1. VADER belum dijelaskan - perlu ditambahkan ke BAB II poin 2.8")
if '2.8' not in full_text:
    missing_items.append("2. Subbab 2.8 untuk Sentimen Analysis belum ada atau belum diberi nomor")
if 'sentimen' not in full_text.lower():
    missing_items.append("3. Bagian Sentimen Analysis belum ada sama sekali")

if missing_items:
    print("\nHAL YANG PERLU DIPERBAIKI:")
    for item in missing_items:
        print(f"  {item}")
else:
    print("\n✓ Semua revisi dosen tampaknya sudah diterapkan!")

print("\n")
