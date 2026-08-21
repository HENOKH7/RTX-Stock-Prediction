# -*- coding: utf-8 -*-
"""
Membuat file DOCX untuk subbab Wireframe dashboard skripsi.
"""

from docx import Document
from docx.shared import Pt
from docx.enum.text import WD_ALIGN_PARAGRAPH


def set_normal_style(doc: Document) -> None:
    style = doc.styles["Normal"]
    style.font.name = "Times New Roman"
    style.font.size = Pt(12)


def add_source_note(doc: Document) -> None:
    note = doc.add_paragraph("Sumber: Data diolah peneliti (2026)")
    note.runs[0].font.size = Pt(10)
    note.alignment = WD_ALIGN_PARAGRAPH.LEFT


def create_wireframe_docx() -> str:
    doc = Document()
    set_normal_style(doc)

    title = doc.add_heading("4.7 Wireframe Dashboard Aplikasi", level=2)
    title.alignment = WD_ALIGN_PARAGRAPH.LEFT

    intro = (
        "Sebelum tahap implementasi antarmuka dilakukan, perancangan wireframe disusun "
        "untuk memetakan struktur halaman, alur interaksi pengguna, dan prioritas komponen "
        "informasi pada dashboard prediksi harga saham RTX Corporation. Wireframe berfungsi "
        "sebagai blueprint visual agar proses pengembangan dashboard berjalan sistematis "
        "dan sesuai dengan kebutuhan analisis pengguna."
    )
    doc.add_paragraph(intro)

    h1 = doc.add_heading("4.7.1 Tujuan Perancangan Wireframe", level=3)
    h1.alignment = WD_ALIGN_PARAGRAPH.LEFT

    tujuan_items = [
        "Menentukan hierarki informasi yang ditampilkan pada halaman utama dashboard.",
        "Memastikan alur interaksi pengguna dari pengaturan parameter hingga pembacaan hasil prediksi bersifat intuitif.",
        "Mengurangi potensi perubahan besar pada tahap implementasi dengan validasi desain awal.",
        "Menyelaraskan kebutuhan fungsional model prediksi dengan kebutuhan visualisasi data.",
    ]
    for item in tujuan_items:
        doc.add_paragraph(item, style="List Bullet")

    h2 = doc.add_heading("4.7.2 Struktur dan Komponen Wireframe", level=3)
    h2.alignment = WD_ALIGN_PARAGRAPH.LEFT

    penjelasan = (
        "Wireframe dashboard dibagi menjadi tiga area utama, yaitu sidebar kontrol, "
        "area metrik ringkas, dan area visualisasi utama. Sidebar digunakan untuk "
        "mengatur rentang data, tanggal prediksi, serta horizon prediksi. Area metrik "
        "menampilkan ringkasan nilai penting seperti harga terkini, rentang prediksi, "
        "dan confidence level. Area visualisasi menampilkan grafik harga aktual dan "
        "prediksi beserta interval kepercayaan untuk mendukung interpretasi hasil model."
    )
    doc.add_paragraph(penjelasan)

    table_title = doc.add_paragraph("Tabel 4.9 Rancangan Halaman dan Komponen Wireframe")
    table_title.alignment = WD_ALIGN_PARAGRAPH.CENTER

    table = doc.add_table(rows=5, cols=4)
    table.style = "Light Grid Accent 1"

    headers = ["No", "Bagian", "Komponen Utama", "Fungsi"]
    for idx, text in enumerate(headers):
        cell = table.rows[0].cells[idx]
        cell.text = text
        for run in cell.paragraphs[0].runs:
            run.bold = True
            run.font.size = Pt(11)

    rows = [
        ("1", "Sidebar", "Date range, tanggal target, horizon prediksi", "Mengontrol parameter prediksi"),
        ("2", "Header Metrics", "Current price, predicted range, confidence level", "Memberi ringkasan cepat hasil prediksi"),
        ("3", "Main Chart", "Grafik aktual vs prediksi dan confidence interval", "Visualisasi utama performa prediksi"),
        ("4", "Tab Analisis", "Technical analysis, model performance", "Eksplorasi indikator dan evaluasi model"),
    ]

    for i, row_data in enumerate(rows, start=1):
        row = table.rows[i].cells
        for j, value in enumerate(row_data):
            row[j].text = value
            for run in row[j].paragraphs[0].runs:
                run.font.size = Pt(10)

    add_source_note(doc)

    doc.add_paragraph()
    fig_title = doc.add_paragraph("Gambar 4.7 Wireframe Antarmuka Dashboard")
    fig_title.alignment = WD_ALIGN_PARAGRAPH.CENTER

    fig_placeholder = doc.add_paragraph(
        "[Tempatkan gambar wireframe dashboard pada bagian ini. "
        "Contoh dapat berupa sketsa low-fidelity yang menampilkan susunan sidebar, "
        "metrics cards, area chart, dan tab analisis.]"
    )
    fig_placeholder.alignment = WD_ALIGN_PARAGRAPH.CENTER

    fig_desc = doc.add_paragraph(
        "Wireframe pada Gambar 4.7 menunjukkan rancangan awal tata letak dashboard "
        "yang menjadi acuan implementasi sebelum tahap screenshot antarmuka final."
    )

    filename = "BAB_IV_4_7_WIREFRAME_DASHBOARD.docx"
    doc.save(filename)
    return filename


if __name__ == "__main__":
    output_file = create_wireframe_docx()
    print(f"Berhasil membuat file: {output_file}")
