from docx import Document
from copy import deepcopy
import re

SRC = r'c:\Users\MSI_PKY\OneDrive\Documents\skripsi\Program_Test8\SKRIPSI.docx'
DST = r'c:\Users\MSI_PKY\OneDrive\Documents\skripsi\Program_Test8\SKRIPSI_AUTOFIX.docx'

# Replacement map for paragraph-level simple replacements
REPLACEMENTS = {
    '15,053': '16,052',
    '15.053': '16.052',
    '15 053': '16 052',
    '16,053': '16,052',
    '16.053': '16.052',
    '\u2013': '-',
}

# Phrases to remove
REMOVE_PHRASES = [
    'all-time high',
    'all time high',
    '$201.92',
    '201.92',
]

# New Tabel 4.6 rows (header + rows)
TABLE_4_6_ROWS = [
    ['Tanggal', 'Actual (USD)', 'Prediksi (USD)', 'Error (USD)', '% Error'],
    ['06 Jan 2026', '$185.12', '$189.80', '$4.69', '2.53%'],
    ['07 Jan 2026', '$186.55', '$185.38', '-$1.17', '-0.63%'],
    ['08 Jan 2026', '$187.88', '$187.08', '-$0.79', '-0.42%'],
    ['09 Jan 2026', '$193.21', '$187.76', '-$5.45', '-2.82%'],
    ['12 Jan 2026', '$193.44', '$192.77', '-$0.66', '-0.34%'],
    ['Rata-rata', '$189.24', '$188.56', '-$0.68', '-0.34%'],
]


def replace_in_paragraph(paragraph):
    text = paragraph.text
    for old, new in REPLACEMENTS.items():
        if old in text:
            text = text.replace(old, new)
    for phrase in REMOVE_PHRASES:
        if phrase in text:
            text = text.replace(phrase, '')
    # If changed, rewrite runs to preserve basic formatting
    if text != paragraph.text:
        # remove existing runs
        for i in range(len(paragraph.runs)-1, -1, -1):
            paragraph.runs[i].clear()
            paragraph._p.remove(paragraph.runs[i]._r)
        paragraph.add_run(text)


def table_contains_header(table, header_snippet):
    # join all text in table and check snippet
    combined = '\n'.join(['\t'.join([cell.text for cell in row.cells]) for row in table.rows])
    return header_snippet.lower() in combined.lower()


def replace_table_4_6(doc):
    # find table that likely is Tabel 4.6 by header or by sample rows
    for t_idx, table in enumerate(doc.tables):
        if table_contains_header(table, 'sample prediksi') or table_contains_header(table, 'tabel 4.6'):
            # Replace entire table with new contents
            parent = table._tbl.getparent()
            tbl_idx = list(parent).index(table._tbl)
            # build new table
            # create a new temporary doc to build table then replace
            new_tbl = deepcopy(table._tbl)
            # clear rows
            # remove existing rows
            for _ in range(len(new_tbl.xpath('.//w:tr'))):
                # remove first row until empty
                try:
                    new_tbl.remove(new_tbl.xpath('.//w:tr')[0])
                except Exception:
                    break
            # construct rows
            from docx.oxml import OxmlElement
            from docx.oxml.ns import qn
            for row_data in TABLE_4_6_ROWS:
                tr = OxmlElement('w:tr')
                for cell_text in row_data:
                    tc = OxmlElement('w:tc')
                    p = OxmlElement('w:p')
                    r = OxmlElement('w:r')
                    t = OxmlElement('w:t')
                    t.text = str(cell_text)
                    r.append(t)
                    p.append(r)
                    tc.append(p)
                    tr.append(tc)
                new_tbl.append(tr)
            # replace table xml
            parent[tbl_idx] = new_tbl
            return True
    return False


def main():
    doc = Document(SRC)
    # paragraphs
    for para in doc.paragraphs:
        replace_in_paragraph(para)
    # tables: also replace cell text replacements
    for table in doc.tables:
        for row in table.rows:
            for cell in row.cells:
                text = cell.text
                for old, new in REPLACEMENTS.items():
                    if old in text:
                        text = text.replace(old, new)
                for phrase in REMOVE_PHRASES:
                    if phrase in text:
                        text = text.replace(phrase, '')
                if text != cell.text:
                    # clear and assign
                    for i in range(len(cell.paragraphs)-1, -1, -1):
                        cell._tc.remove(cell.paragraphs[i]._p)
                    cell.add_paragraph(text)
    # Replace table 4.6
    replaced = replace_table_4_6(doc)
    if not replaced:
        print('Warning: Tabel 4.6 tidak ditemukan otomatis; tidak diganti.')
    # save as new file
    doc.save(DST)
    print('Saved', DST)

if __name__ == '__main__':
    main()
