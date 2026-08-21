#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Audit SKRIPSI.docx untuk temukan bagian yang perlu revisi
"""

from docx import Document
import re

doc = Document(r'c:\Users\MSI_PKY\OneDrive\Documents\skripsi\Program_Test8\SKRIPSI.docx')

# Keywords yang dicari
keywords = [
    ('16054', 'Total raw data'),
    ('16,054', 'Total raw data format'),
    ('15053', 'Total clean data'),
    ('15,053', 'Total clean data format'),
    ('15846', 'Old clean data'),
    ('15.846', 'Old clean data format'),
    ('14 Januari', 'End date raw'),
    ('15 Januari', 'End date yang salah'),
    ('13 Januari', 'End date clean'),
    ('5 hari terakhir', 'Sample 5 days'),
    ('Tabel 4.6', 'Table 4.6 label'),
    ('09 Jan', 'Sample date 1'),
    ('12 Jan', 'Sample date 2'),
    ('13 Jan', 'Sample date 3'),
    ('14 Jan', 'Sample date 4'),
    ('15 Jan', 'Sample date 5'),
    ('all-time high', 'ATH label'),
    ('201.92', 'ATH price'),
]

print("=" * 80)
print("AUDIT SKRIPSI.DOCX - TEMUAN YANG PERLU REVISI")
print("=" * 80)

findings = []

# Scan paragraf
for i, para in enumerate(doc.paragraphs):
    text = para.text
    for kw, desc in keywords:
        if kw.lower() in text.lower():
            findings.append((i, 'para', desc, text[:180]))

# Scan tabel
for t_idx, table in enumerate(doc.tables):
    for r_idx, row in enumerate(table.rows):
        cells_text = [cell.text for cell in row.cells]
        combined = ' '.join(cells_text)
        for kw, desc in keywords:
            if kw.lower() in combined.lower():
                findings.append((t_idx, 'table', desc, combined[:180]))
                break

# Deduplicate dan sort
seen = set()
unique_findings = []
for item in findings:
    key = (item[0], item[1], item[2])
    if key not in seen:
        seen.add(key)
        unique_findings.append(item)

# Output
for idx, el_type, desc, snippet in sorted(unique_findings):
    loc_str = f"[{el_type.upper()} {idx}]"
    print(f"\n{loc_str} {desc}")
    print(f"   └─ {snippet}")

print(f"\n{'=' * 80}")
print(f"Total temuan: {len(unique_findings)}")
print("=" * 80)
