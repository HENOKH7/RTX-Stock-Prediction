from docx import Document

doc = Document('SKRIPSI.docx')
with open('SKRIPSI_CHECK.txt', 'w', encoding='utf-8') as f:
    for i, p in enumerate(doc.paragraphs):
        if p.text.strip():
            f.write(f'[P{i}] {p.text}\n')
    f.write('\n=== TABLES ===\n')
    for ti, table in enumerate(doc.tables):
        f.write(f'\n--- Table {ti+1} ---\n')
        for ri, row in enumerate(table.rows):
            cells = [cell.text.strip() for cell in row.cells]
            line = " | ".join(cells)
            f.write(f'  Row {ri}: {line}\n')

print('Done:', len(doc.paragraphs), 'paragraphs,', len(doc.tables), 'tables')
