from docx import Document

DOC_PATH = r"c:\Users\MSI_PKY\OneDrive\Documents\skripsi\Program_Test8\SKRIPSI.docx"

doc = Document(DOC_PATH)
for i in range(108, 152):
    if i >= len(doc.paragraphs):
        break
    p = doc.paragraphs[i]
    t = p.text.strip().replace("\n", " ")
    if len(t) > 140:
        t = t[:140] + "..."
    print(f"{i:04d} | {p.style.name} | {t}")
