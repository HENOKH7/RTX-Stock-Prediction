from docx import Document

# Check the updated version
doc_updated = Document('SKRIPSI_BAB2_BAB3_SENTIMENT_UPDATED.docx')

print("=" * 80)
print("PENGECEKAN FILE: SKRIPSI_BAB2_BAB3_SENTIMENT_UPDATED.docx")
print("=" * 80)

# Find BAB sections
for i, para in enumerate(doc_updated.paragraphs):
    text = para.text.strip()
    if 'BAB II' in text or 'BAB III' in text:
        if len(text) < 50:
            print(f"[{i}] {text}")

print("\n" + "=" * 80)
print("PERBANDINGAN UKURAN FILE:")
print("=" * 80)

import os
size_original = os.path.getsize('SKRIPSI.docx')
size_updated = os.path.getsize('SKRIPSI_BAB2_BAB3_SENTIMENT_UPDATED.docx')

print(f"SKRIPSI.docx: {size_original} bytes")
print(f"SKRIPSI_BAB2_BAB3_SENTIMENT_UPDATED.docx: {size_updated} bytes")
print(f"Perbedaan: {size_updated - size_original} bytes")

if size_updated > size_original:
    print("\n✓ FILE UPDATED lebih besar = sudah ditambahkan konten baru")
else:
    print("\n✗ FILE UPDATED tidak lebih besar = mungkin ada masalah")

print("\n" + "=" * 80)
print("REKOMENDASI:")
print("=" * 80)
print("""
STATUS SAAT INI:
1. SKRIPSI.docx (file utama) - BELUM diupdate dengan subbab 2.8 sentimen
2. SKRIPSI_BAB2_BAB3_SENTIMENT_UPDATED.docx - SUDAH berisi sentimen (di file terpisah)

SOLUSI:
Perlu menggabungkan/menimpa SKRIPSI.docx dengan versi yang sudah diupdate.
""")
