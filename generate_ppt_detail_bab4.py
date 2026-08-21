from __future__ import annotations

from datetime import datetime
from pathlib import Path
import re

from docx import Document
from pptx import Presentation
from pptx.util import Inches, Pt

INPUT_DOCX = Path("SKRIPSI.docx")
OUTPUT_PPTX = Path("PRESENTASI_SKRIPSI_DETAIL_BAB4.pptx")


def clean(text: str) -> str:
    text = text.replace("\t", " ").replace("\n", " ").strip()
    return re.sub(r"\s+", " ", text)


def find_heading_indices(paras: list[str], heading_prefix: str) -> list[int]:
    out = []
    for i, t in enumerate(paras):
        if t.startswith(heading_prefix):
            out.append(i)
    return out


def slice_between(paras: list[str], start_idx: int, end_idx: int) -> list[str]:
    return [clean(p) for p in paras[start_idx:end_idx] if clean(p)]


def first_n_sentences(paragraphs: list[str], n: int) -> list[str]:
    out: list[str] = []
    for p in paragraphs:
        p = clean(p)
        if not p:
            continue
        for s in re.split(r"(?<=[.!?])\s+", p):
            s = clean(s)
            if len(s) >= 25:
                out.append(s)
                if len(out) >= n:
                    return out
    return out


def add_title(prs: Presentation, title: str, subtitle: str) -> None:
    slide = prs.slides.add_slide(prs.slide_layouts[0])
    slide.shapes.title.text = title
    slide.placeholders[1].text = subtitle


def add_bullets(prs: Presentation, title: str, bullets: list[str], font_size: int = 20) -> None:
    slide = prs.slides.add_slide(prs.slide_layouts[1])
    slide.shapes.title.text = title
    tf = slide.placeholders[1].text_frame
    tf.clear()

    if not bullets:
        bullets = ["Konten belum tersedia."]

    for i, b in enumerate(bullets):
        p = tf.paragraphs[0] if i == 0 else tf.add_paragraph()
        p.text = b
        p.level = 0
        p.font.size = Pt(font_size)


def add_table_slide(prs: Presentation, title: str, headers: list[str], rows: list[list[str]]) -> None:
    slide = prs.slides.add_slide(prs.slide_layouts[5])
    slide.shapes.title.text = title

    n_rows = len(rows) + 1
    n_cols = len(headers)
    table_shape = slide.shapes.add_table(
        n_rows, n_cols, Inches(0.4), Inches(1.4), Inches(12.5), Inches(5.4)
    )
    table = table_shape.table

    for c, h in enumerate(headers):
        table.cell(0, c).text = h

    for r, row in enumerate(rows, start=1):
        for c, val in enumerate(row):
            table.cell(r, c).text = val

    for r in range(n_rows):
        for c in range(n_cols):
            cell = table.cell(r, c)
            for paragraph in cell.text_frame.paragraphs:
                for run in paragraph.runs:
                    run.font.size = Pt(12 if r == 0 else 11)


def table_to_rows(doc: Document, table_idx: int) -> list[list[str]]:
    table = doc.tables[table_idx]
    rows = []
    for r in table.rows:
        rows.append([clean(c.text) for c in r.cells])
    return rows


def get_paragraph_range(paras: list[str], heading: str, next_heading: str) -> list[str]:
    s = next((i for i, t in enumerate(paras) if heading.lower() in t.lower()), -1)
    if s == -1:
        return []
    e = next((i for i in range(s + 1, len(paras)) if next_heading.lower() in paras[i].lower()), len(paras))
    return [clean(x) for x in paras[s + 1:e] if clean(x)]


def main() -> None:
    if not INPUT_DOCX.exists():
        raise FileNotFoundError(f"Tidak ditemukan: {INPUT_DOCX}")

    doc = Document(str(INPUT_DOCX))
    paras = [clean(p.text) for p in doc.paragraphs]

    # Main body chapter indices (second occurrence)
    bab4_idx = [i for i in find_heading_indices(paras, "BAB IV") if i > 200]
    bab5_idx = [i for i in find_heading_indices(paras, "BAB V") if i > 300]
    bab4_start = bab4_idx[0] if bab4_idx else 304
    bab5_start = bab5_idx[0] if bab5_idx else 507

    bab1 = get_paragraph_range(paras, "Latar Belakang", "Rumusan Masalah")
    rumusan = get_paragraph_range(paras, "Rumusan Masalah", "Batasan Masalah")
    batasan = get_paragraph_range(paras, "Batasan Masalah", "Tujuan Penelitian")
    tujuan = get_paragraph_range(paras, "Tujuan Penelitian", "Manfaat Penelitian")

    bab4_paras = slice_between(paras, bab4_start + 1, bab5_start)

    # Extract special BAB IV paragraphs for interpretation
    p307 = paras[307] if len(paras) > 307 else ""
    p313 = paras[313] if len(paras) > 313 else ""
    p320 = paras[320] if len(paras) > 320 else ""
    p325 = paras[325] if len(paras) > 325 else ""
    p354 = paras[354] if len(paras) > 354 else ""
    p355 = paras[355] if len(paras) > 355 else ""
    p356 = paras[356] if len(paras) > 356 else ""
    p357 = paras[357] if len(paras) > 357 else ""
    p358 = paras[358] if len(paras) > 358 else ""

    # Tables from BAB IV
    t1 = table_to_rows(doc, 1)  # Statistik deskriptif
    t3 = table_to_rows(doc, 3)  # Preprocessing
    t4 = table_to_rows(doc, 4)  # Hyperparameter
    t5 = table_to_rows(doc, 5)  # Metrics
    t6 = table_to_rows(doc, 6)  # Sample prediksi
    t7 = table_to_rows(doc, 7)  # Kategori fitur

    prs = Presentation()

    add_title(
        prs,
        "Presentasi Skripsi: Prediksi Harga Saham RTX dengan XGBoost",
        f"Michael Henokh\nVersi detail otomatis dari SKRIPSI.docx\n{datetime.now().strftime('%d-%m-%Y')}",
    )

    add_bullets(prs, "Agenda Presentasi", [
        "Latar belakang, rumusan masalah, tujuan, dan batasan penelitian",
        "Metodologi: data, feature engineering 43 fitur, split 85:15, dan konfigurasi model",
        "BAB IV detail: statistik data, preprocessing, metrik evaluasi, error analysis, sample prediksi",
        "Implementasi dashboard, kesimpulan, dan saran pengembangan",
    ])

    add_bullets(prs, "Latar Belakang", first_n_sentences(bab1, 5), font_size=18)
    add_bullets(prs, "Rumusan Masalah", first_n_sentences(rumusan, 3), font_size=20)
    add_bullets(prs, "Tujuan Penelitian", first_n_sentences(tujuan, 5), font_size=18)
    add_bullets(prs, "Batasan Penelitian", first_n_sentences(batasan, 6), font_size=18)

    add_bullets(prs, "Kebaruan dan Ruang Lingkup", [
        "Prediksi harga saham RTX menggunakan XGBoost berbasis 43 fitur teknikal.",
        "Integrasi dashboard interaktif untuk visualisasi prediksi, performa model, dan indikator teknikal.",
        "Analisis berita dan sentimen (VADER) digunakan sebagai konteks non-teknikal, bukan fitur input model.",
        "Data historis sangat panjang (1962-2026) untuk menangkap banyak siklus pasar.",
    ])

    add_bullets(prs, "Metodologi Penelitian (Ringkas)", [
        "Pengumpulan data RTX dari Yahoo Finance API.",
        "Feature engineering 43 fitur teknikal + pembersihan data.",
        "Pembagian data time-series split 85% training dan 15% testing.",
        "Pelatihan model XGBoost dengan hyperparameter tetap (sesuai tabel konfigurasi).",
        "Evaluasi model menggunakan MAPE, RMSE, MAE, R2, dan Directional Accuracy.",
    ])

    add_bullets(prs, "BAB IV - Data dan Statistik Deskriptif", [
        "Periode data: 2 April 1962 sampai 15 Januari 2026 (setelah cleaning: 15.846 baris).",
        "Harga close minimum: $0.07 dan maksimum: $201.92.",
        "Rata-rata harga close: $20.74 dengan standar deviasi $31.42.",
        "Volume rata-rata: 4.470.847 transaksi per hari.",
        clean(p307)[:180],
    ], font_size=17)

    add_table_slide(prs, "BAB IV - Tabel 4.1 Statistik Deskriptif", t1[0], t1[1:6])

    add_bullets(prs, "BAB IV - Split Data dan Alasan Pemilihan", [
        "Metode split: time-series split (tanpa shuffle) untuk menjaga urutan waktu.",
        "Training set: 13.469 records (85%).",
        "Testing set: 2.377 records (15%).",
        "Testing set setara sekitar 7-8 tahun trading days, cukup kuat untuk validasi.",
        clean(p320)[:220],
    ], font_size=17)

    add_table_slide(prs, "BAB IV - Tabel 4.3 Sebelum/Sesudah Preprocessing", t3[0], t3[1:5])

    add_bullets(prs, "BAB IV - Feature Engineering 43 Fitur", [
        "Fitur dibangun dari 9 kategori: moving average, momentum, volatilitas, volume, lag, temporal, dan returns.",
        "Jumlah fitur model final: 43 fitur (setelah mengecualikan variabel dasar dan target).",
        "Penanganan missing value dan outlier dilakukan sebelum training.",
        clean(p325)[:220],
    ], font_size=17)

    add_table_slide(prs, "BAB IV - Tabel 4.7 Kategori 43 Fitur", t7[0], t7[1:10])

    add_table_slide(prs, "BAB IV - Tabel 4.4 Hyperparameter XGBoost", t4[0], t4[1:12])

    add_bullets(prs, "BAB IV - Setup Eksperimen", [
        "Perangkat uji: Windows PC, RAM 16GB, Intel Core i7 gen-13.",
        "Perkiraan waktu training: 10-15 detik untuk 500 trees.",
        "Ukuran training: 13.469 sampel x 43 fitur.",
        "Konfigurasi model menyeimbangkan akurasi dan generalisasi.",
    ])

    add_table_slide(prs, "BAB IV - Tabel 4.5 Hasil Evaluasi pada Testing Set", t5[0], t5[1:6])

    add_bullets(prs, "BAB IV - Interpretasi Metrik (Detail)", [
        "MAPE 1.23%: galat relatif sangat rendah; akurasi prediksi sekitar 98.77%.",
        "RMSE $1.50: rata-rata galat kuadrat dalam dollar masih kecil terhadap rentang harga saham.",
        "MAE $0.99: galat absolut median sangat kecil; banyak prediksi dekat nilai aktual.",
        "R2 0.9972: model menjelaskan 99.72% variasi harga pada testing set.",
        "Directional Accuracy 48.4%: akurasi arah naik/turun moderat, menunjukkan trade-off arah vs magnitudo.",
    ], font_size=17)

    add_table_slide(prs, "BAB IV - Tabel 4.6 Sampel Prediksi 5 Hari Terakhir", t6[0], t6[1:7])

    add_bullets(prs, "BAB IV - Analisis Sampel Prediksi (Jan 2026)", [
        "Prediksi paling akurat: 12 Jan 2026 dengan error -$0.11 (-0.06%).",
        "Error terbesar: 9 Jan 2026 sebesar -$5.23 (-2.70%).",
        "13 Jan 2026 juga menunjukkan error besar: -$4.64 (-2.33%).",
        "Rata-rata error 5 hari terakhir: -1.30%, masih sejalan dengan MAPE keseluruhan 1.23%.",
        "Model cenderung under-predict saat terjadi lonjakan harga mendadak karena faktor eksternal.",
    ], font_size=17)

    add_bullets(prs, "BAB IV - Error Analysis dan Implikasi", [
        "Error mayoritas berada pada rentang kecil, menunjukkan stabilitas model.",
        "Pada periode volatilitas tinggi, faktor eksternal (news/geopolitik) dapat mendominasi harga.",
        "Model berbasis teknikal sangat baik untuk level harga, tetapi arah harian tetap menantang.",
        "Kombinasi dashboard teknikal + sentimen membantu interpretasi hasil prediksi.",
    ])

    add_bullets(prs, "BAB IV - Implementasi Dashboard", [
        "Dashboard Streamlit terdiri dari 8 tab utama: ringkasan, prediksi tanggal spesifik, performa model, prakiraan, teknikal, kalkulator, sentimen, dan optimasi SMA.",
        "Visual utama mencakup harga historis, actual vs predicted, residual/error distribution, dan feature importance.",
        "Modul sentimen VADER membaca berita NewsAPI sebagai konteks non-teknikal pasar.",
        "Tab optimasi parameter SMA mendukung eksperimen tambahan untuk evaluasi sensitivitas fitur.",
    ], font_size=17)

    kesimpulan = get_paragraph_range(paras, "BAB V", "")
    add_bullets(prs, "Kesimpulan Penelitian", first_n_sentences(kesimpulan, 5), font_size=18)

    add_bullets(prs, "Saran Pengembangan", [
        "Tambahkan evaluasi multi-timeframe eksplisit (harian/mingguan/bulanan).",
        "Eksplorasi hybrid model (XGBoost + model sequence) untuk meningkatkan prediksi arah.",
        "Uji robustnes pada ticker dan sektor lain untuk generalisasi hasil.",
        "Perkuat integrasi faktor fundamental dan sentimen sebagai eksperimen lanjutan.",
    ])

    add_bullets(prs, "Terima Kasih", [
        "Terima kasih atas perhatian Bapak/Ibu penguji.",
        "Saya siap menerima pertanyaan dan masukan.",
    ])

    prs.save(str(OUTPUT_PPTX))
    print(f"PPT detail berhasil dibuat: {OUTPUT_PPTX.resolve()}")


if __name__ == "__main__":
    main()
