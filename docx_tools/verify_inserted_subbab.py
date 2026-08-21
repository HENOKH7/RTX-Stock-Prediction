from docx import Document

DOC_PATH = r"c:\Users\MSI_PKY\OneDrive\Documents\skripsi\Program_Test8\SKRIPSI_BAB2_XGBOOST_UPDATED.docx"
KEY = "Justifikasi Pemilihan XGBoost dibandingkan Algoritma Lain"

p = Document(DOC_PATH).paragraphs
for i, para in enumerate(p):
    if para.text.strip() == KEY:
        print(f"FOUND at index {i}, style={para.style.name}")
        for j in range(i, min(i + 8, len(p))):
            t = p[j].text.strip()
            if len(t) > 120:
                t = t[:120] + "..."
            print(f"{j:04d} | {p[j].style.name} | {t}")
        break
else:
    print("NOT FOUND")
