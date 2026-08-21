from docx import Document

doc = Document('SKRIPSI.docx')

print("=" * 80)
print("DETAIL BAB II - INTI KONTEN (dari paragraph 100)")
print("=" * 80)

# BAB II starts at 100, BAB III starts at 167
bab2_start = 100
bab3_start = 167

print(f"\nMENGECEK PARAGRAF {bab2_start} hingga {bab3_start}:\n")

# Look for subbab structure
subbab_list = []
for i in range(bab2_start, bab3_start):
    para = doc.paragraphs[i]
    text = para.text.strip()
    
    # Check for subbab headings (short text, contains numbering like "2.x")
    if text and len(text) < 200:
        if any(f'2.{n}' in text for n in range(1, 15)):
            subbab_list.append((i, text))
            print(f"  [{i}] {text}")

print("\n" + "=" * 80)
if subbab_list:
    print(f"Ditemukan {len(subbab_list)} subbab dalam BAB II")
    print("=" * 80)
    
    # Check if 2.8 exists
    has_2_8 = any('2.8' in text for _, text in subbab_list)
    if has_2_8:
        print("✓ Subbab 2.8 DITEMUKAN")
        for idx, text in subbab_list:
            if '2.8' in text:
                print(f"  Lokasi: paragraph {idx}")
                print(f"  Isi: {text}")
    else:
        print("✗ Subbab 2.8 TIDAK DITEMUKAN")
        print(f"Subbab yang ada: {[text for _, text in subbab_list]}")
else:
    print("✗ Tidak ada subbab bernomor 2.x ditemukan!")
    
    # Check if content exists but with different format
    print("\n=Periksa apakah ada heading tanpa format 2.x:")
    for i in range(bab2_start, min(bab2_start + 20, bab3_start)):
        para = doc.paragraphs[i]
        text = para.text.strip()
        if text and len(text) < 200:
            print(f"  [{i}] {text[:150]}")

print("\n" + "=" * 80)
print("PENCARIAN SENTIMEN/VADER DI BAB II:")
print("=" * 80)

sentiment_paras = []
for i in range(bab2_start, bab3_start):
    para = doc.paragraphs[i]
    text = para.text.strip()
    
    if any(kw in text.lower() for kw in ['sentimen', 'vader', 'berita', 'news']):
        sentiment_paras.append((i, text))

if sentiment_paras:
    print(f"✓ Ditemukan {len(sentiment_paras)} paragraf terkait sentimen:\n")
    for idx, text in sentiment_paras[:5]:  # Show first 5
        print(f"  [{idx}] {text[:150]}...")
        print()
else:
    print("✗ TIDAK ditemukan diskusi sentimen/VADER di BAB II")
    print("\nKesimpulan: BAB II dalam SKRIPSI.docx BELUM DIUPDATE dengan subbab 2.8 Sentimen Analysis!")

print("\n")
