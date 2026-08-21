from docx import Document

doc = Document('SKRIPSI.docx')

print("=" * 80)
print("DETAIL BAB II - LANDASAN TEORI")
print("=" * 80)

# Find BAB II section
bab2_start = None
bab3_start = None

for i, para in enumerate(doc.paragraphs):
    text = para.text.strip()
    if text == 'BAB II' or ('BAB II' in text and 'LANDASAN' in text):
        bab2_start = i
        print(f"\nBAB II dimulai di paragraph {i}")
    elif text == 'BAB III' or 'BAB III' in text:
        bab3_start = i
        print(f"BAB III dimulai di paragraph {i}\n")
        break

if bab2_start and bab3_start:
    print("SUBBAB DALAM BAB II:")
    print("-" * 80)
    for i in range(bab2_start, bab3_start):
        para = doc.paragraphs[i]
        text = para.text.strip()
        
        # Check for subbab headings
        if text and len(text) < 150:
            # Look for numbered sections like "2.1", "2.2", etc.
            if any(f'2.{num}' in text for num in range(1, 15)):
                print(f"  [{i}] {text}")

print("\n" + "=" * 80)
print("PENCARIAN SPESIFIK UNTUK SENTIMEN/VADER:")
print("=" * 80)

found_count = 0
for i in range(bab2_start, bab3_start):
    para = doc.paragraphs[i]
    text = para.text.strip()
    
    if any(keyword in text.lower() for keyword in ['sentimen', 'vader', 'news', 'berita']):
        print(f"  [{i}] {text[:150]}")
        found_count += 1

if found_count == 0:
    print("  ✗ Tidak ditemukan diskusi sentimen/VADER di BAB II")
else:
    print(f"\n✓ Ditemukan {found_count} paragraf yang membahas sentimen/VADER")

print("\n")
