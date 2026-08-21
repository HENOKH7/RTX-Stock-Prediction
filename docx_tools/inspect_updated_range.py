from docx import Document

DOC_PATH = r"c:\Users\MSI_PKY\OneDrive\Documents\skripsi\Program_Test8\SKRIPSI_BAB2_XGBOOST_UPDATED.docx"

doc = Document(DOC_PATH)
for i in range(132, 146):
    p = doc.paragraphs[i]
    t = p.text.strip()
    if len(t) > 140:
        t = t[:140] + "..."
    print(f"{i:04d} | {p.style.name} | {t}")
