from docx import Document

DOC_PATH = r"c:\Users\MSI_PKY\OneDrive\Documents\skripsi\Program_Test8\SKRIPSI.docx"
doc = Document(DOC_PATH)

for i, p in enumerate(doc.paragraphs):
    t = p.text.strip().replace('\n', ' ')
    if not t:
        continue
    s = p.style.name if p.style else ""
    if s.startswith("Heading") or s.startswith("sub") or t.startswith("BAB "):
        print(f"{i:04d} | {s} | {t}")
