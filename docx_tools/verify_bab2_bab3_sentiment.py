from docx import Document

DOC_PATH = r"c:\Users\MSI_PKY\OneDrive\Documents\skripsi\Program_Test8\SKRIPSI_BAB2_BAB3_SENTIMENT_UPDATED.docx"
KEYS = [
    "Analisis Berita dan Sentimen dengan VADER",
    "Analisis Berita dan Sentimen (Modul Pendukung Dashboard)",
    "tidak diintegrasikan sebagai fitur input model XGBoost",
    "hasil sentimen tidak digunakan sebagai variabel pelatihan model prediksi",
]

doc = Document(DOC_PATH)
for i,p in enumerate(doc.paragraphs):
    t = p.text.strip()
    for k in KEYS:
        if k in t:
            show = t if len(t) < 180 else t[:180] + "..."
            print(f"{i:04d} | {p.style.name} | {show}")
