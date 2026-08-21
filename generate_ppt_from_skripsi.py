from __future__ import annotations

from datetime import datetime
import re
from pathlib import Path

from docx import Document
from pptx import Presentation
from pptx.util import Pt

INPUT_DOCX = Path("SKRIPSI.docx")
OUTPUT_PPTX = Path("PRESENTASI_SKRIPSI_AUTO.pptx")


def clean_text(text: str) -> str:
    text = text.replace("\t", " ").replace("\n", " ").strip()
    text = re.sub(r"\s+", " ", text)
    return text


def split_sentences(text: str) -> list[str]:
    text = clean_text(text)
    if not text:
        return []
    parts = re.split(r"(?<=[.!?])\s+", text)
    out = []
    for p in parts:
        p = p.strip(" -")
        if len(p) >= 25:
            out.append(p)
    return out


def first_sentences(paragraphs: list[str], n: int = 3) -> list[str]:
    out: list[str] = []
    for para in paragraphs:
        for s in split_sentences(para):
            out.append(s)
            if len(out) >= n:
                return out
    return out


def find_idx(paras: list[str], keyword: str, start: int = 0, end: int | None = None) -> int:
    end = len(paras) if end is None else end
    key = keyword.lower()
    for i in range(start, end):
        if key in paras[i].lower():
            return i
    return -1


def section_paras(paras: list[str], start_key: str, end_key: str | None = None) -> list[str]:
    s = find_idx(paras, start_key)
    if s == -1:
        return []
    e = len(paras)
    if end_key:
        e2 = find_idx(paras, end_key, s + 1)
        if e2 != -1:
            e = e2
    return [clean_text(x) for x in paras[s + 1 : e] if clean_text(x)]


def add_title_slide(prs: Presentation, title: str, subtitle: str) -> None:
    slide = prs.slides.add_slide(prs.slide_layouts[0])
    slide.shapes.title.text = title
    slide.placeholders[1].text = subtitle


def add_bullet_slide(prs: Presentation, title: str, bullets: list[str]) -> None:
    slide = prs.slides.add_slide(prs.slide_layouts[1])
    slide.shapes.title.text = title
    tf = slide.placeholders[1].text_frame
    tf.clear()

    if not bullets:
        bullets = ["Materi belum tersedia pada dokumen sumber."]

    for i, b in enumerate(bullets):
        p = tf.add_paragraph() if i > 0 else tf.paragraphs[0]
        p.text = b
        p.level = 0
        p.font.size = Pt(20)


def extract_metrics(full_text: str) -> list[str]:
    lines = []

    mape = re.search(r"MAPE[^\n]{0,40}?([0-9]+\.?[0-9]*)%", full_text, flags=re.IGNORECASE)
    r2 = re.search(r"R\W*\s*Score[^\n]{0,30}?([0-9]\.?[0-9]{0,5})", full_text, flags=re.IGNORECASE)
    rmse = re.search(r"RMSE[^\n]{0,40}?\$?\s*([0-9]+\.?[0-9]*)", full_text, flags=re.IGNORECASE)
    dir_acc = re.search(r"Directional\s*Accuracy[^\n]{0,30}?([0-9]+\.?[0-9]*)%", full_text, flags=re.IGNORECASE)

    if mape:
        lines.append(f"MAPE model: {mape.group(1)}%")
    if r2:
        lines.append(f"R2 score: {r2.group(1)}")
    if rmse:
        lines.append(f"RMSE: {rmse.group(1)}")
    if dir_acc:
        lines.append(f"Directional Accuracy: {dir_acc.group(1)}%")

    if not lines:
        lines = [
            "Model dievaluasi dengan MAPE, RMSE, MAE, dan R2.",
            "Hasil menunjukkan performa prediksi yang baik pada data uji.",
        ]

    return lines


def main() -> None:
    if not INPUT_DOCX.exists():
        raise FileNotFoundError(f"File tidak ditemukan: {INPUT_DOCX}")

    doc = Document(str(INPUT_DOCX))
    paras = [clean_text(p.text) for p in doc.paragraphs]
    full_text = "\n".join(paras)

    judul = "Penerapan Algoritma XGBoost untuk Prediksi Harga Saham RTX"
    nama = "Michael Henokh"

    # Sections
    latar = section_paras(paras, "Latar Belakang", "Rumusan Masalah")
    rumusan = section_paras(paras, "Rumusan Masalah", "Batasan Masalah")
    batasan = section_paras(paras, "Batasan Masalah", "Tujuan Penelitian")
    tujuan = section_paras(paras, "Tujuan Penelitian", "Manfaat Penelitian")
    bab2_xgb = section_paras(paras, "XGBoost", "Analisis Teknikal")
    bab2_sent = section_paras(paras, "Analisis Berita dan Sentimen dengan VADER", "BAB III")
    metodologi = section_paras(paras, "BAB III", "BAB IV")
    hasil = section_paras(paras, "BAB IV", "BAB V")
    kesimpulan = section_paras(paras, "BAB V", None)

    prs = Presentation()

    add_title_slide(
        prs,
        judul,
        f"Presentasi Skripsi\\n{nama}\\nDibuat otomatis: {datetime.now().strftime('%d-%m-%Y')}",
    )

    add_bullet_slide(prs, "Agenda", [
        "Latar belakang dan rumusan masalah",
        "Metodologi penelitian berbasis XGBoost",
        "Hasil pengujian model dan analisis dashboard",
        "Kesimpulan dan saran",
    ])

    add_bullet_slide(prs, "Latar Belakang", first_sentences(latar, 4))
    add_bullet_slide(prs, "Rumusan Masalah", first_sentences(rumusan, 2))
    add_bullet_slide(prs, "Tujuan Penelitian", first_sentences(tujuan, 5))

    batasan_points = first_sentences(batasan, 5)
    if not batasan_points:
        batasan_points = [
            "Data historis RTX dari Yahoo Finance.",
            "Fitur utama berupa indikator teknikal.",
            "Evaluasi menggunakan metrik akurasi prediksi.",
        ]
    add_bullet_slide(prs, "Batasan Penelitian", batasan_points)

    add_bullet_slide(prs, "Landasan Teori: XGBoost", first_sentences(bab2_xgb, 5))

    sent_bullets = first_sentences(bab2_sent, 5)
    if not sent_bullets:
        sent_bullets = [
            "Analisis sentimen menggunakan VADER pada berita RTX.",
            "Sumber berita berasal dari NewsAPI.",
            "Modul sentimen menjadi konteks non-teknikal dashboard.",
            "Sentimen tidak digunakan sebagai input model utama XGBoost.",
        ]
    add_bullet_slide(prs, "Analisis Berita dan Sentimen (VADER)", sent_bullets)

    add_bullet_slide(prs, "Metodologi Penelitian", first_sentences(metodologi, 5))

    metrics = extract_metrics(full_text)
    add_bullet_slide(prs, "Hasil Evaluasi Model", metrics)

    hasil_bullets = first_sentences(hasil, 5)
    add_bullet_slide(prs, "Implementasi Dashboard", hasil_bullets)

    add_bullet_slide(prs, "Kesimpulan", first_sentences(kesimpulan, 5))
    add_bullet_slide(prs, "Terima Kasih", [
        "Terima kasih atas perhatian Bapak/Ibu penguji.",
        "Siap menerima pertanyaan dan masukan.",
    ])

    prs.save(str(OUTPUT_PPTX))
    print(f"PPT berhasil dibuat: {OUTPUT_PPTX.resolve()}")


if __name__ == "__main__":
    main()
