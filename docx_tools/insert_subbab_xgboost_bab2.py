from docx import Document
from pathlib import Path
import shutil

DOC_PATH = Path(r"c:\Users\MSI_PKY\OneDrive\Documents\skripsi\Program_Test8\SKRIPSI.docx")
BACKUP_PATH = DOC_PATH.with_name("SKRIPSI_backup_before_bab2_xgboost.docx")
OUTPUT_PATH = DOC_PATH.with_name("SKRIPSI_BAB2_XGBOOST_UPDATED.docx")

SUBHEADING = "Justifikasi Pemilihan XGBoost dibandingkan Algoritma Lain"
ANCHOR_TEXT = "Yahoo Finance"

content_blocks = [
    ("sub 2", SUBHEADING),
    (
        "Normal",
        "Pemilihan algoritma dalam penelitian prediksi harga saham perlu didasarkan pada kesesuaian karakteristik data, kebutuhan akurasi, efisiensi komputasi, serta tingkat interpretabilitas model. Pada penelitian ini, XGBoost dipilih karena memberikan keseimbangan yang kuat antara performa prediksi dan kemampuan interpretasi pada data tabular time series berbasis fitur teknikal.",
    ),
    ("List Paragraph", "Pertama, dibandingkan Linear Regression, XGBoost lebih mampu menangkap hubungan non-linear antarfitur teknikal dan target harga yang cenderung kompleks."),
    ("List Paragraph", "Kedua, dibandingkan Random Forest, XGBoost umumnya memberikan kontrol overfitting yang lebih baik melalui regularisasi (reg_alpha, reg_lambda, gamma) serta boosting bertahap yang fokus pada residual error."),
    ("List Paragraph", "Ketiga, dibandingkan SVR, XGBoost lebih skalabel pada jumlah data historis yang besar dan lebih praktis dalam proses tuning untuk kasus prediksi harga harian."),
    ("List Paragraph", "Keempat, dibandingkan LSTM, XGBoost memiliki kebutuhan komputasi yang lebih rendah, waktu pelatihan lebih cepat, dan interpretasi fitur yang lebih langsung melalui feature importance."),
    (
        "Normal",
        "Selain aspek teknis, beberapa penelitian terdahulu juga menunjukkan bahwa pendekatan berbasis XGBoost dengan rekayasa fitur teknikal mampu menghasilkan akurasi yang kompetitif pada prediksi pasar saham. Dengan mempertimbangkan tujuan penelitian ini yang menekankan akurasi prediksi sekaligus transparansi model, XGBoost dinilai sebagai pilihan yang paling relevan untuk diterapkan.",
    ),
    (
        "Normal",
        "Meskipun demikian, penelitian ini tetap mengakui bahwa algoritma lain memiliki keunggulan pada konteks tertentu. Oleh karena itu, perbandingan dengan model alternatif seperti LightGBM atau LSTM direkomendasikan sebagai arah pengembangan lanjutan untuk menguji robustnes hasil pada skenario data dan horizon prediksi yang berbeda.",
    ),
]


def main() -> None:
    if not DOC_PATH.exists():
        raise FileNotFoundError(f"File tidak ditemukan: {DOC_PATH}")

    # Backup once
    if not BACKUP_PATH.exists():
        shutil.copy2(DOC_PATH, BACKUP_PATH)

    doc = Document(str(DOC_PATH))

    # Skip if already inserted
    if any(p.text.strip() == SUBHEADING for p in doc.paragraphs):
        print("Subbab sudah ada, tidak melakukan perubahan.")
        return

    anchor_para = None
    for p in doc.paragraphs:
        if p.text.strip() == ANCHOR_TEXT and p.style and p.style.name == "sub 2":
            anchor_para = p
            break

    if anchor_para is None:
        raise RuntimeError("Anchor 'Yahoo Finance' tidak ditemukan pada style 'sub 2'.")

    # Insert in natural order, each paragraph will be placed right before the anchor
    for style_name, text in content_blocks:
        new_p = anchor_para.insert_paragraph_before(text)
        try:
            new_p.style = doc.styles[style_name]
        except KeyError:
            # Fallback to Normal if style not found
            new_p.style = doc.styles["Normal"]

    try:
        doc.save(str(DOC_PATH))
        print("Berhasil menyisipkan subbab justifikasi XGBoost ke BAB II pada file utama.")
    except PermissionError:
        doc.save(str(OUTPUT_PATH))
        print("File utama terkunci. Perubahan disimpan ke file baru.")
        print(f"Output baru: {OUTPUT_PATH}")

    print(f"Backup tersimpan: {BACKUP_PATH}")


if __name__ == "__main__":
    main()
