from docx import Document
from pathlib import Path
import shutil

DOC_PATH = Path(r"c:\Users\MSI_PKY\OneDrive\Documents\skripsi\Program_Test8\SKRIPSI.docx")
BACKUP_PATH = DOC_PATH.with_name("SKRIPSI_backup_before_bab2_bab3_sentiment.docx")
OUTPUT_PATH = DOC_PATH.with_name("SKRIPSI_BAB2_BAB3_SENTIMENT_UPDATED.docx")

BAB2_TITLE = "Analisis Berita dan Sentimen dengan VADER"
BAB3_TITLE_NEW = "Analisis Berita dan Sentimen (Modul Pendukung Dashboard)"

BAB2_BLOCKS = [
    ("sub 2", BAB2_TITLE),
    (
        "Normal",
        "Analisis berita dan sentimen dalam penelitian ini diposisikan sebagai komponen pendukung dashboard untuk memberikan konteks non-teknikal terhadap kondisi pasar. Komponen ini tidak digunakan sebagai variabel input pada model prediksi utama XGBoost, sehingga tidak memengaruhi proses pelatihan maupun hasil evaluasi metrik prediksi.",
    ),
    (
        "List Paragraph",
        "Sumber data berita diperoleh dari layanan NewsAPI yang menampilkan artikel terkait RTX Corporation secara near real-time.",
    ),
    (
        "List Paragraph",
        "Algoritma sentimen yang digunakan adalah VADER (Valence Aware Dictionary and sEntiment Reasoner), yaitu pendekatan lexicon dan rule-based yang efektif untuk teks berita pendek hingga menengah.",
    ),
    (
        "List Paragraph",
        "Skor sentimen dihitung menggunakan nilai compound pada rentang -1 sampai +1, kemudian diklasifikasikan ke dalam kategori positif, netral, atau negatif berdasarkan nilai ambang tertentu.",
    ),
    (
        "List Paragraph",
        "Peran utama modul ini adalah menyediakan informasi interpretatif tambahan bagi pengguna dashboard agar hasil prediksi harga dapat dibaca bersama dinamika sentimen berita pasar.",
    ),
    (
        "Normal",
        "Dengan pemisahan fungsi tersebut, penelitian ini tetap konsisten pada ruang lingkup utama, yaitu prediksi harga saham berbasis fitur teknikal menggunakan XGBoost, sedangkan analisis sentimen berfungsi sebagai lapisan analisis pendamping.",
    ),
]


def insert_bab2_section(doc: Document) -> bool:
    # Avoid duplicate insert
    if any(p.text.strip() == BAB2_TITLE for p in doc.paragraphs):
        return False

    bab3_anchor = None
    for p in doc.paragraphs:
        if p.text.strip().startswith("BAB III") and p.style and p.style.name.startswith("Heading"):
            bab3_anchor = p
            break

    if bab3_anchor is None:
        raise RuntimeError("Anchor BAB III tidak ditemukan untuk penyisipan BAB II 2.8.")

    for style_name, text in BAB2_BLOCKS:
        new_p = bab3_anchor.insert_paragraph_before(text)
        try:
            new_p.style = doc.styles[style_name]
        except KeyError:
            new_p.style = doc.styles["Normal"]

    return True


def update_bab3_sentiment(doc: Document) -> int:
    changes = 0

    for p in doc.paragraphs:
        t = p.text.strip()

        if t.startswith("Selain indikator teknikal, penelitian ini juga menyediakan fitur analisis sentimen berita"):
            p.text = (
                "Selain indikator teknikal, penelitian ini juga menyediakan modul analisis berita dan sentimen pada tab terpisah di dashboard. "
                "Modul ini bersifat pendukung untuk interpretasi kondisi pasar dan tidak diintegrasikan sebagai fitur input model XGBoost."
            )
            changes += 1

        elif t == "Ekstraksi Fitur Sentimen Berita":
            p.text = BAB3_TITLE_NEW
            changes += 1

        elif t.startswith("Untuk memperkaya model prediksi dengan informasi non-teknikal"):
            p.text = (
                "Analisis berita dan sentimen diterapkan sebagai komponen monitoring independen untuk menyajikan konteks pasar non-teknikal secara real-time. "
                "Pada penelitian ini, hasil sentimen tidak digunakan sebagai variabel pelatihan model prediksi harga."
            )
            changes += 1

        elif t.startswith("Sentiment Scoring: Analisis sentimen dilakukan menggunakan algoritma VADER"):
            p.text = (
                "Sentiment Scoring: Analisis sentimen dilakukan menggunakan algoritma VADER (Valence Aware Dictionary and sEntiment Reasoner). "
                "Skor compound VADER digunakan untuk mengklasifikasikan berita menjadi sentimen positif, netral, atau negatif sebagai informasi pendukung pada dashboard."
            )
            changes += 1

    return changes


def main() -> None:
    if not DOC_PATH.exists():
        raise FileNotFoundError(f"File tidak ditemukan: {DOC_PATH}")

    if not BACKUP_PATH.exists():
        shutil.copy2(DOC_PATH, BACKUP_PATH)

    doc = Document(str(DOC_PATH))

    added_bab2 = insert_bab2_section(doc)
    bab3_changes = update_bab3_sentiment(doc)

    try:
        doc.save(str(DOC_PATH))
        out = str(DOC_PATH)
    except PermissionError:
        doc.save(str(OUTPUT_PATH))
        out = str(OUTPUT_PATH)

    print(f"Output: {out}")
    print(f"BAB II section added: {added_bab2}")
    print(f"BAB III paragraphs updated: {bab3_changes}")
    print(f"Backup: {BACKUP_PATH}")


if __name__ == "__main__":
    main()
