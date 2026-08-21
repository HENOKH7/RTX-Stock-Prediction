# -*- coding: utf-8 -*-
"""Wireframe dashboard penelitian RTX berdasarkan struktur nyata dashboard_app_advanced.py."""

import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle, FancyBboxPatch


BG = "#e6e6e6"
PANEL = "#f3f3f3"
LINE = "#2f2f2f"
MID = "#666666"
TEXT = "#1f1f1f"


def add_box(ax, x, y, w, h, label=None, lw=1.6, roundness=0.0, dashed=False, fill=PANEL, fs=8.5):
    if roundness > 0:
        patch = FancyBboxPatch(
            (x, y),
            w,
            h,
            boxstyle=f"round,pad=0.002,rounding_size={roundness}",
            linewidth=lw,
            edgecolor=LINE,
            facecolor=fill,
            linestyle="--" if dashed else "-",
        )
    else:
        patch = Rectangle(
            (x, y),
            w,
            h,
            linewidth=lw,
            edgecolor=LINE,
            facecolor=fill,
            linestyle="--" if dashed else "-",
        )
    ax.add_patch(patch)

    if label:
        ax.text(x + 0.006, y + h - 0.01, label, ha="left", va="top", fontsize=fs, color=TEXT, fontweight="bold")


def center_text(ax, x, y, text, fs=8.2, weight="normal"):
    ax.text(x, y, text, ha="center", va="center", fontsize=fs, color=TEXT, fontweight=weight)


def x_placeholder(ax, x, y, w, h, lw=1.2):
    add_box(ax, x, y, w, h, lw=lw)
    ax.plot([x, x + w], [y, y + h], color=MID, linewidth=lw)
    ax.plot([x + w, x], [y, y + h], color=MID, linewidth=lw)


def draw_sidebar(ax):
    add_box(ax, 0.04, 0.10, 0.23, 0.82, label="SIDEBAR PENGATURAN", lw=1.9)

    y = 0.85
    elements = [
        "Sumber Data (Yahoo/CSV)",
        "Freeze Data Toggle + Tanggal",
        "Tanggal Target Prediksi",
        "Metric: Hari ke Depan",
        "Rentang Data Pelatihan",
        "Horison Prakiraan (1-30)",
        "Toleransi Risiko",
        "Button: Muat Ulang Data",
        "Info Model (XGBoost, 43 fitur, split)",
    ]

    heights = [0.055, 0.07, 0.055, 0.045, 0.075, 0.05, 0.05, 0.05, 0.08]

    for txt, h in zip(elements, heights):
        add_box(ax, 0.055, y - h, 0.20, h, roundness=0.01, lw=1.15)
        center_text(ax, 0.155, y - h / 2, txt, fs=7.2)
        y -= h + 0.012


def draw_top(ax):
    add_box(ax, 0.29, 0.83, 0.67, 0.09, label="HEADER DASHBOARD", lw=1.8)
    center_text(ax, 0.625, 0.875, "PREDIKSI SAHAM RTX CORPORATION", fs=11.2, weight="bold")
    center_text(ax, 0.625, 0.852, "Pendekatan Perubahan Persentase Lanjutan", fs=8.5)

    add_box(ax, 0.29, 0.765, 0.67, 0.05, label="STATUS DATA", lw=1.4)
    center_text(ax, 0.625, 0.79, "Freeze/Real-time | Sumber data | Rentang tanggal | Total records | Last close", fs=7.4)

    add_box(ax, 0.29, 0.69, 0.67, 0.06, label="PERFORMANCE HIGHLIGHT", lw=1.5)
    for i, t in enumerate(["MAPE", "R2", "Fitur", "Directional Acc"]):
        x0 = 0.305 + i * 0.162
        add_box(ax, x0, 0.705, 0.145, 0.03, roundness=0.006, lw=1.0)
        center_text(ax, x0 + 0.072, 0.72, t, fs=7.2)


def draw_tabs(ax):
    add_box(ax, 0.29, 0.63, 0.67, 0.05, label="TAB NAVIGASI (8 TAB)", lw=1.4)
    tabs = [
        "Ringkasan",
        "Prediksi Tanggal",
        "Analisis Performa",
        "Prakiraan",
        "Analisis Teknikal",
        "Kalkulator",
        "Berita & Sentimen",
        "Optimasi SMA",
    ]

    x = 0.302
    widths = [0.074, 0.086, 0.092, 0.072, 0.092, 0.072, 0.098, 0.082]
    for i, (tab, w) in enumerate(zip(tabs, widths)):
        fill = "#d7d7d7" if i == 0 else "#efefef"
        add_box(ax, x, 0.642, w, 0.026, lw=1.0, roundness=0.006, fill=fill)
        center_text(ax, x + w / 2, 0.655, tab, fs=6.5)
        x += w + 0.006


def draw_content(ax):
    # Content wrapper
    add_box(ax, 0.29, 0.10, 0.67, 0.515, label="KONTEN UTAMA", lw=1.7)

    # Ringkasan tab layout (active)
    add_box(ax, 0.305, 0.515, 0.64, 0.085, label="Ringkasan: KPI Harga/Volume/52M", lw=1.2)
    for i in range(4):
        x = 0.318 + i * 0.156
        add_box(ax, x, 0.528, 0.14, 0.05, dashed=True, lw=1.0)

    add_box(ax, 0.305, 0.34, 0.41, 0.16, label="Price History Chart (Candlestick)", lw=1.2)
    ax.plot([0.325, 0.37, 0.41, 0.47, 0.55, 0.61, 0.69], [0.36, 0.43, 0.39, 0.47, 0.42, 0.48, 0.44], color=MID, linewidth=1.3)

    add_box(ax, 0.728, 0.34, 0.217, 0.16, label="Ringkasan Tambahan", lw=1.2)
    add_box(ax, 0.738, 0.445, 0.197, 0.042, dashed=True, lw=1.0)
    add_box(ax, 0.738, 0.396, 0.197, 0.042, dashed=True, lw=1.0)
    add_box(ax, 0.738, 0.347, 0.197, 0.042, dashed=True, lw=1.0)

    # Secondary panel for other tabs represented
    add_box(ax, 0.305, 0.125, 0.64, 0.195, label="Representasi Tab Lain (sesuai aplikasi)", lw=1.2)

    # Prediksi Tanggal Spesifik
    add_box(ax, 0.318, 0.235, 0.196, 0.072, label="Prediksi Tanggal", lw=1.0, dashed=True)
    center_text(ax, 0.416, 0.255, "Current | Predicted | Expected Change", fs=6.7)

    # Analisis Performa
    add_box(ax, 0.525, 0.235, 0.196, 0.072, label="Analisis Performa", lw=1.0, dashed=True)
    center_text(ax, 0.623, 0.255, "Actual vs Pred | Residual | Histogram", fs=6.7)

    # Analisis Teknikal
    add_box(ax, 0.732, 0.235, 0.196, 0.072, label="Analisis Teknikal", lw=1.0, dashed=True)
    center_text(ax, 0.83, 0.255, "Sinyal RSI/MACD/BB + Toggle indikator", fs=6.6)

    # Forecast / Sentimen / Kalkulator / Optimasi
    x_placeholder(ax, 0.318, 0.145, 0.196, 0.072, lw=1.0)
    center_text(ax, 0.416, 0.181, "Prakiraan Masa Depan", fs=6.8)
    x_placeholder(ax, 0.525, 0.145, 0.196, 0.072, lw=1.0)
    center_text(ax, 0.623, 0.181, "Kalkulator Investasi", fs=6.8)
    x_placeholder(ax, 0.732, 0.145, 0.196, 0.072, lw=1.0)
    center_text(ax, 0.83, 0.181, "Berita & Sentimen / Optimasi SMA", fs=6.4)


def main() -> None:
    fig, ax = plt.subplots(figsize=(18, 10), dpi=240)
    fig.patch.set_facecolor(BG)
    ax.set_facecolor(BG)
    ax.set_xlim(0, 1)
    ax.set_ylim(0, 1)
    ax.axis("off")

    # Outer frame
    add_box(ax, 0.02, 0.04, 0.96, 0.93, lw=2.2, fill=BG)

    # Title
    center_text(ax, 0.5, 0.955, "WIREFRAME DASHBOARD PENELITIAN RTX (Sesuai Struktur Website Asli)", fs=12, weight="bold")

    draw_sidebar(ax)
    draw_top(ax)
    draw_tabs(ax)
    draw_content(ax)

    center_text(
        ax,
        0.5,
        0.055,
        "Tema: hitam-putih-abu | Struktur mengikuti dashboard_app_advanced.py | Tidak ada teks bertumpuk",
        fs=8,
    )

    plt.tight_layout(pad=0.4)
    fig.savefig("wireframe_dashboard_penelitian_rtx_bw.png", dpi=300, bbox_inches="tight")


if __name__ == "__main__":
    main()
