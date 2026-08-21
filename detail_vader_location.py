from docx import Document

doc = Document('SKRIPSI.docx')

print("=" * 100)
print("PENCARIAN DETAIL: LOKASI DAN KONTEKS VADER")
print("=" * 100)

paragraphs_text = [(i, p.text) for i, p in enumerate(doc.paragraphs)]
full_text = '\n'.join([p[1] for p in paragraphs_text])

# Find all VADER mentions
vader_locations = []
for i, text in paragraphs_text:
    if 'VADER' in text:
        vader_locations.append((i, text))

print(f"\nDitemukan {len(vader_locations)} paragraf yang menyambut VADER:\n")

for idx, (para_num, text) in enumerate(vader_locations, 1):
    print(f"[{idx}] Paragraph {para_num}:")
    print(f"    {text[:200]}...")
    print()

# Now check the structure around sentiment analysis
print("\n" + "=" * 100)
print("KONTEKS: LOKASI DALAM STRUKTUR DOKUMEN")
print("=" * 100)

# Find BAB II and BAB III boundaries
bab2_start = None
bab3_start = None

for i, p in enumerate(doc.paragraphs):
    text = p.text.strip()
    if bab2_start is None and text.startswith('BAB II') and 'LANDASAN' in text:
        bab2_start = i
    if bab3_start is None and text.startswith('BAB III') and bab2_start is not None:
        bab3_start = i
        break

if bab2_start and bab3_start:
    vader_in_bab2 = any(bab2_start < pair[0] < bab3_start for pair in vader_locations)
    
    print(f"\nBAB II: Paragraph {bab2_start} - {bab3_start}")
    print(f"VADER ada di BAB II: {'✓ YA' if vader_in_bab2 else '✗ TIDAK'}")
    
    if vader_in_bab2:
        vader_in_range = [pair for pair in vader_locations if bab2_start < pair[0] < bab3_start]
        print(f"Jumlah VADER dalam BAB II: {len(vader_in_range)} paragraf")
        for para_num, _ in vader_in_range:
            pos = ((para_num - bab2_start) / (bab3_start - bab2_start)) * 100
            print(f"  - Paragraph {para_num} ({pos:.0f}% dari BAB II)")

# Check if there's a proper heading for sentiment section
print("\n" + "=" * 100)
print("STRUKTUR SUBBAB: PENGECEKAN HEADING")
print("=" * 100)

# Look for sentiment-related headings
sentiment_headings = []
for i, p in enumerate(doc.paragraphs):
    text = p.text.strip()
    if any(kw in text.lower() for kw in ['sentimen', 'VADER', 'berita', 'news']) and len(text) < 150:
        if not text.startswith(('Berdasarkan', 'Dalam', 'Penelitian', 'Dengan', 'Platform', 'Data')):
            sentiment_headings.append((i, text))

if sentiment_headings:
    print(f"\nDitemukan {len(sentiment_headings)} heading terkait sentimen:\n")
    for i, text in sentiment_headings:
        print(f"  [{i}] {text}")
else:
    print("\n✗ Tidak ditemukan heading/subbab khusus untuk sentimen")

# Final assessment
print("\n" + "=" * 100)
print("PENILAIAN AKHIR")
print("=" * 100)

assessments = []

if len(vader_locations) >= 2:
    assessments.append("✓ VADER cukup sering disebutkan")
else:
    assessments.append("⚠ VADER hanya disebutkan sedikit kali")

if vader_in_bab2:
    assessments.append("✓ VADER ada di BAB II (Landasan Teori)")
else:
    assessments.append("✗ VADER TIDAK ada di BAB II")

if sentiment_headings:
    assessments.append("✓ Ada heading/subbab khusus untuk sentimen analysis")
else:
    assessments.append("⚠ Tidak ada heading/subbab khusus - mungkin terintegrasi dalam heading umum")

print("\n".join(assessments))

print("\n" + "=" * 100)
