from docx import Document

doc = Document('SKRIPSI.docx')

print("=" * 80)
print("PENCARIAN LENGKAP STRUKTUR DOKUMEN")
print("=" * 80)

print("\nParagraf 85-95:")
for i in range(85, 96):
    if i < len(doc.paragraphs):
        para = doc.paragraphs[i]
        text = para.text.strip()
        if text:
            print(f"[{i}] {text[:100]}")
        else:
            print(f"[{i}] [EMPTY]")

# Find all BAB sections
print("\n\n" + "=" * 80)
print("SEMUA BAB DAN SUBBAB:")
print("=" * 80)

for i, para in enumerate(doc.paragraphs):
    text = para.text.strip()
    
    # Look for BAB or numbered subbab
    if 'BAB' in text or any(f'2.{n}' in text for n in range(1, 10)) or any(f'3.{n}' in text for n in range(1, 10)):
        if len(text) < 200:  # Subbab headings are usually short
            print(f"[{i}] {text}")

print("\n")
