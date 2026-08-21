# -*- coding: utf-8 -*-
"""Generate additional grayscale wireframes for remaining dashboard tabs."""

import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle, FancyBboxPatch


BG = "#e5e5e5"
PANEL = "#f2f2f2"
LINE = "#2f2f2f"
MID = "#666666"
TEXT = "#1f1f1f"


def add_box(ax, x, y, w, h, label=None, lw=1.4, rounded=False, dashed=False, fill=PANEL, fs=8):
    if rounded:
        patch = FancyBboxPatch(
            (x, y),
            w,
            h,
            boxstyle="round,pad=0.002,rounding_size=0.008",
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
        ax.text(x + 0.006, y + h - 0.01, label, fontsize=fs, color=TEXT, va="top", ha="left", fontweight="bold")


def ctext(ax, x, y, s, fs=7.8, weight="normal"):
    ax.text(x, y, s, fontsize=fs, color=TEXT, ha="center", va="center", fontweight=weight)


def x_box(ax, x, y, w, h, lw=1.1):
    add_box(ax, x, y, w, h, lw=lw)
    ax.plot([x, x + w], [y, y + h], color=MID, linewidth=lw)
    ax.plot([x + w, x], [y, y + h], color=MID, linewidth=lw)


def draw_common_frame(ax, title):
    add_box(ax, 0.02, 0.04, 0.96, 0.92, lw=2.0, fill=BG)
    ctext(ax, 0.5, 0.945, title, fs=12, weight="bold")

    # Sidebar
    add_box(ax, 0.04, 0.10, 0.22, 0.80, label="PENGATURAN", lw=1.7)
    y = 0.82
    items = [
        "Sumber Data",
        "Freeze Data",
        "Tanggal Prediksi",
        "Rentang Pelatihan",
        "Horison Prakiraan",
        "Toleransi Risiko",
    ]
    for item in items:
        add_box(ax, 0.055, y - 0.05, 0.19, 0.05, rounded=True, lw=1.0)
        ctext(ax, 0.15, y - 0.025, item, fs=7.2)
        y -= 0.075

    add_box(ax, 0.055, 0.19, 0.19, 0.05, rounded=True, lw=1.0)
    ctext(ax, 0.15, 0.215, "Muat Ulang Data", fs=7.2)

    add_box(ax, 0.055, 0.105, 0.19, 0.07, lw=1.0, dashed=True)
    ctext(ax, 0.15, 0.14, "Info Model", fs=7.2)

    # Main top area
    add_box(ax, 0.29, 0.78, 0.67, 0.12, label="PREDIKSI SAHAM RTX CORPORATION", lw=1.6)
    ctext(ax, 0.625, 0.84, "Status Data | Summary Metrics", fs=8.3)

    add_box(ax, 0.29, 0.72, 0.67, 0.05, label="TAB NAVIGASI", lw=1.2)
    tabs = ["Ringkasan", "Prediksi", "Performa", "Prakiraan", "Teknikal", "Kalkulator", "Sentimen", "Optimasi"]
    x = 0.30
    for t in tabs:
        add_box(ax, x, 0.728, 0.077, 0.03, rounded=True, lw=0.9)
        ctext(ax, x + 0.0385, 0.743, t, fs=6.2)
        x += 0.082


def fig_prediksi_tanggal(path):
    fig, ax = plt.subplots(figsize=(16, 9), dpi=220)
    fig.patch.set_facecolor(BG)
    ax.set_facecolor(BG)
    ax.set_xlim(0, 1)
    ax.set_ylim(0, 1)
    ax.axis("off")

    draw_common_frame(ax, "WIREFRAME TAB PREDIKSI TANGGAL SPESIFIK")

    add_box(ax, 0.29, 0.60, 0.67, 0.10, label="INPUT DAN RINGKASAN PREDIKSI", lw=1.2)
    add_box(ax, 0.305, 0.625, 0.20, 0.05, rounded=True, lw=1.0)
    ctext(ax, 0.405, 0.65, "Tanggal Target", fs=7.2)
    add_box(ax, 0.515, 0.625, 0.20, 0.05, rounded=True, lw=1.0)
    ctext(ax, 0.615, 0.65, "Hari ke Depan", fs=7.2)
    add_box(ax, 0.725, 0.625, 0.22, 0.05, rounded=True, lw=1.0)
    ctext(ax, 0.835, 0.65, "Confidence Prediksi", fs=7.2)

    add_box(ax, 0.29, 0.46, 0.67, 0.12, label="KARTU HASIL", lw=1.2)
    labels = ["Current Price", "Predicted Price", "Expected Change"]
    x = 0.305
    for lbl in labels:
        add_box(ax, x, 0.485, 0.21, 0.075, dashed=True, lw=1.0)
        ctext(ax, x + 0.105, 0.522, lbl, fs=7.4)
        x += 0.22

    add_box(ax, 0.29, 0.24, 0.43, 0.20, label="PRICE TRAJECTORY CHART", lw=1.2)
    ax.plot([0.31, 0.35, 0.39, 0.45, 0.50, 0.56, 0.69], [0.28, 0.33, 0.30, 0.36, 0.33, 0.38, 0.34], color=MID, linewidth=1.2)

    add_box(ax, 0.73, 0.24, 0.23, 0.20, label="REKOMENDASI", lw=1.2)
    add_box(ax, 0.745, 0.37, 0.20, 0.05, dashed=True, lw=1.0)
    ctext(ax, 0.845, 0.395, "Buy / Hold / Sell", fs=7.2)
    add_box(ax, 0.745, 0.305, 0.20, 0.05, dashed=True, lw=1.0)
    ctext(ax, 0.845, 0.33, "Risk Tolerance", fs=7.2)
    add_box(ax, 0.745, 0.24, 0.20, 0.05, dashed=True, lw=1.0)
    ctext(ax, 0.845, 0.265, "Warnings", fs=7.2)

    ctext(ax, 0.5, 0.06, "Gambar 4.8 Wireframe Tab Prediksi Tanggal Spesifik", fs=9, weight="bold")

    plt.tight_layout(pad=0.4)
    fig.savefig(path, dpi=300, bbox_inches="tight")
    plt.close(fig)


def fig_analisis_performa(path):
    fig, ax = plt.subplots(figsize=(16, 9), dpi=220)
    fig.patch.set_facecolor(BG)
    ax.set_facecolor(BG)
    ax.set_xlim(0, 1)
    ax.set_ylim(0, 1)
    ax.axis("off")

    draw_common_frame(ax, "WIREFRAME TAB ANALISIS PERFORMA MODEL")

    add_box(ax, 0.29, 0.58, 0.67, 0.12, label="METRIK EVALUASI", lw=1.2)
    x = 0.30
    for m in ["MAPE", "R2", "MAE", "RMSE", "Directional Acc"]:
        add_box(ax, x, 0.605, 0.128, 0.075, dashed=True, lw=1.0)
        ctext(ax, x + 0.064, 0.642, m, fs=7.0)
        x += 0.134

    add_box(ax, 0.29, 0.36, 0.33, 0.20, label="Actual vs Predicted", lw=1.2)
    x_box(ax, 0.305, 0.38, 0.30, 0.15, lw=1.1)

    add_box(ax, 0.63, 0.36, 0.33, 0.20, label="Scatter + Ideal Line", lw=1.2)
    x_box(ax, 0.645, 0.38, 0.30, 0.15, lw=1.1)

    add_box(ax, 0.29, 0.14, 0.33, 0.20, label="Residual Plot", lw=1.2)
    x_box(ax, 0.305, 0.16, 0.30, 0.15, lw=1.1)

    add_box(ax, 0.63, 0.14, 0.33, 0.20, label="Error Histogram", lw=1.2)
    x_box(ax, 0.645, 0.16, 0.30, 0.15, lw=1.1)

    add_box(ax, 0.29, 0.08, 0.67, 0.045, label="Feature Importance (Top Features + Contribution)", lw=1.1)

    ctext(ax, 0.5, 0.06, "Gambar 4.9 Wireframe Tab Analisis Performa", fs=9, weight="bold")

    plt.tight_layout(pad=0.4)
    fig.savefig(path, dpi=300, bbox_inches="tight")
    plt.close(fig)


def fig_analisis_teknikal(path):
    fig, ax = plt.subplots(figsize=(16, 9), dpi=220)
    fig.patch.set_facecolor(BG)
    ax.set_facecolor(BG)
    ax.set_xlim(0, 1)
    ax.set_ylim(0, 1)
    ax.axis("off")

    draw_common_frame(ax, "WIREFRAME TAB ANALISIS TEKNIKAL")

    add_box(ax, 0.29, 0.58, 0.33, 0.12, label="SINYAL TEKNIKAL", lw=1.2)
    y = 0.665
    for lbl in ["RSI", "MACD", "Bollinger Bands", "Moving Average"]:
        add_box(ax, 0.305, y - 0.03, 0.30, 0.025, dashed=True, lw=1.0)
        ctext(ax, 0.455, y - 0.017, lbl, fs=7.0)
        y -= 0.028

    add_box(ax, 0.63, 0.58, 0.33, 0.12, label="NILAI INDIKATOR", lw=1.2)
    y = 0.665
    for lbl in ["RSI Value", "MACD Value", "BB Position"]:
        add_box(ax, 0.645, y - 0.032, 0.30, 0.027, dashed=True, lw=1.0)
        ctext(ax, 0.795, y - 0.0185, lbl, fs=7.0)
        y -= 0.034

    add_box(ax, 0.29, 0.49, 0.67, 0.07, label="TOGGLE INDIKATOR", lw=1.2)
    x = 0.305
    for t in ["MA", "RSI", "MACD", "BB", "Volume"]:
        add_box(ax, x, 0.512, 0.12, 0.03, rounded=True, lw=1.0)
        ctext(ax, x + 0.06, 0.527, t, fs=7.0)
        x += 0.13

    add_box(ax, 0.29, 0.14, 0.67, 0.33, label="GRAFIK INDIKATOR MULTI-PANEL", lw=1.2)
    add_box(ax, 0.305, 0.37, 0.64, 0.085, dashed=True, lw=1.0)
    ctext(ax, 0.625, 0.412, "Harga + Moving Average", fs=7.2)
    add_box(ax, 0.305, 0.28, 0.64, 0.075, dashed=True, lw=1.0)
    ctext(ax, 0.625, 0.317, "RSI / MACD", fs=7.2)
    add_box(ax, 0.305, 0.19, 0.64, 0.075, dashed=True, lw=1.0)
    ctext(ax, 0.625, 0.227, "Bollinger Bands / Volume", fs=7.2)

    ctext(ax, 0.5, 0.06, "Gambar 4.10 Wireframe Tab Analisis Teknikal", fs=9, weight="bold")

    plt.tight_layout(pad=0.4)
    fig.savefig(path, dpi=300, bbox_inches="tight")
    plt.close(fig)


def fig_prakiraan_masa_depan(path):
    fig, ax = plt.subplots(figsize=(16, 9), dpi=220)
    fig.patch.set_facecolor(BG)
    ax.set_facecolor(BG)
    ax.set_xlim(0, 1)
    ax.set_ylim(0, 1)
    ax.axis("off")

    draw_common_frame(ax, "WIREFRAME TAB PRAKIRAAN MASA DEPAN")

    add_box(ax, 0.29, 0.60, 0.67, 0.09, label="KONTROL FORECAST", lw=1.2)
    add_box(ax, 0.305, 0.625, 0.20, 0.045, rounded=True, lw=1.0)
    ctext(ax, 0.405, 0.648, "Forecast Hari", fs=7.1)
    add_box(ax, 0.515, 0.625, 0.20, 0.045, rounded=True, lw=1.0)
    ctext(ax, 0.615, 0.648, "Rentang Data", fs=7.1)
    add_box(ax, 0.725, 0.625, 0.22, 0.045, rounded=True, lw=1.0)
    ctext(ax, 0.835, 0.648, "Mode Freeze/Real-Time", fs=7.1)

    add_box(ax, 0.29, 0.25, 0.46, 0.33, label="GRAFIK FORECAST", lw=1.2)
    ax.plot([0.31, 0.36, 0.42, 0.50, 0.58, 0.67, 0.73], [0.31, 0.39, 0.36, 0.43, 0.40, 0.47, 0.45], color=MID, linewidth=1.2)

    add_box(ax, 0.76, 0.25, 0.20, 0.33, label="DAFTAR PREDIKSI", lw=1.2)
    y = 0.53
    for _ in range(6):
        add_box(ax, 0.775, y - 0.042, 0.17, 0.035, dashed=True, lw=1.0)
        y -= 0.048

    add_box(ax, 0.29, 0.14, 0.67, 0.09, label="RINGKASAN HASIL", lw=1.2)
    x = 0.305
    for m in ["Min Prediksi", "Maks Prediksi", "Rata-rata", "Trend"]:
        add_box(ax, x, 0.162, 0.155, 0.05, dashed=True, lw=1.0)
        ctext(ax, x + 0.077, 0.187, m, fs=7.0)
        x += 0.165

    ctext(ax, 0.5, 0.06, "Gambar 4.11 Wireframe Tab Prakiraan Masa Depan", fs=9, weight="bold")

    plt.tight_layout(pad=0.4)
    fig.savefig(path, dpi=300, bbox_inches="tight")
    plt.close(fig)


def main():
    fig_prediksi_tanggal("wireframe_tab_prediksi_tanggal_bw.png")
    fig_analisis_performa("wireframe_tab_analisis_performa_bw.png")
    fig_analisis_teknikal("wireframe_tab_analisis_teknikal_bw.png")
    fig_prakiraan_masa_depan("wireframe_tab_prakiraan_masa_depan_bw.png")
    print("Generated 4 additional wireframe images.")


if __name__ == "__main__":
    main()
