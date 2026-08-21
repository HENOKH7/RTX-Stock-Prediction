from docx import Document

DOC_PATH = r"c:\Users\MSI_PKY\OneDrive\Documents\skripsi\Program_Test8\SKRIPSI.docx"

doc = Document(DOC_PATH)
for i, p in enumerate(doc.paragraphs):
    t = p.text.strip()
    if not t:
        continue
    if p.style and p.style.name.startswith("Heading") or "BAB " in t or t in {"XGBoost", "Analisis Teknikal", "Evaluasi Kinerja"}:
        print(f"{i:04d} | {p.style.name} | {t}")
