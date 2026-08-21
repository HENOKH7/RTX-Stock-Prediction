from docx import Document

doc = Document('SKRIPSI_BAB2_BAB3_SENTIMENT_UPDATED.docx')

print("=" * 80)
print("ANALISIS: SKRIPSI_BAB2_BAB3_SENTIMENT_UPDATED.docx")
print("=" * 80)

# Find BAB II and BAB III
bab2_idx = None
bab3_idx = None

for i, para in enumerate(doc.paragraphs):
    text = para.text.strip()
    if 'BAB II' in text and 'LANDASAN' in text:
        bab2_idx = i
    elif 'BAB III' in text and 'METODOLOGI' in text:
        bab3_idx = i
        break

print(f"\nBAB II: paragraph {bab2_idx}")
print(f"BAB III: paragraph {bab3_idx}")

if bab2_idx is not None and bab3_idx is not None:
    print(f"Total paragraf di BAB II: {bab3_idx - bab2_idx}")
    
    # List all potential subbab
    print("\n" + "-" * 80)
    print("STRUKTUR BAB II:")
    print("-" * 80)
    
    subbab_count = 0
    for i in range(bab2_idx, bab3_idx):
        para = doc.paragraphs[i]
        text = para.text.strip()
        
        if text and len(text) < 150:
            if '2.' in text or any(kw in text.lower() for kw in ['xgboost', 'indikator', 'time series', 'preprocessing', 'metrics', 'dashboard', 'sentimen', 'vader', 'berita', 'analisis']):
                print(f"[{i}] {text}")
                subbab_count += 1
    
    print(f"\nTotal subbab ditemukan: {subbab_count}")
    
    # Check for VADER
    print("\n" + "-" * 80)
    full_text = '\n'.join([p.text for p in doc.paragraphs])
    
    if 'VADER' in full_text:
        print("✓ VADER ada dalam file ini")
        vader_count = full_text.count('VADER')
        print(f"  Disebutkan: {vader_count} kali")
    else:
        print("✗ VADER TIDAK ada dalam file ini")
    
    # Check for citations
    print("\n" + "-" * 80)
    print("SITASI 2021-2026:")
    
    years = set()
    for year in range(2020, 2027):
        if str(year) in full_text:
            years.add(year)
    
    print(f"✓ Tahun yang ada: {sorted(years)}")
    
    print("\n" + "=" * 80)
    print("REKOMENDASI:")
    print("=" * 80)
    
    if bab3_idx - bab2_idx > 50 and subbab_count > 5:
        print("✓ File ini DAPAT digunakan untuk mengganti BAB II di SKRIPSI.docx")
    else:
        print("⚠ File ini PARTIAL atau belum lengkap")

print()
