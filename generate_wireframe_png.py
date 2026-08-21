# -*- coding: utf-8 -*-
"""Generate PNG wireframe for RTX dashboard."""

import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle


def draw_box(ax, x, y, w, h, label, fs=9, lw=1.6, dashed=False):
    linestyle = "--" if dashed else "-"
    rect = Rectangle((x, y), w, h, linewidth=lw, edgecolor="#496a9e", facecolor="#ffffff", linestyle=linestyle)
    ax.add_patch(rect)
    ax.text(x + 0.01, y + h - 0.02, label, va="top", ha="left", fontsize=fs, color="#1f2a44", fontweight="bold")


def main() -> None:
    fig, ax = plt.subplots(figsize=(16, 10), dpi=150)
    fig.patch.set_facecolor("#f5f7fb")
    ax.set_facecolor("#f5f7fb")
    ax.set_xlim(0, 1)
    ax.set_ylim(0, 1)
    ax.axis("off")

    ax.text(0.02, 0.965, "Wireframe - RTX Stock Prediction Advanced Dashboard", fontsize=16, fontweight="bold", color="#1f2a44")
    ax.text(0.02, 0.94, "Subbab wireframe ditempatkan sebelum screenshot dashboard", fontsize=10, color="#4a5568")

    draw_box(ax, 0.02, 0.05, 0.18, 0.86, "SIDEBAR")
    draw_box(ax, 0.03, 0.82, 0.16, 0.07, "Sumber Data")
    draw_box(ax, 0.03, 0.73, 0.16, 0.08, "Freeze Data")
    draw_box(ax, 0.03, 0.63, 0.16, 0.08, "Tanggal Prediksi")
    draw_box(ax, 0.03, 0.50, 0.16, 0.11, "Rentang Pelatihan")
    draw_box(ax, 0.03, 0.43, 0.16, 0.06, "Horison 1-30 Hari")
    draw_box(ax, 0.03, 0.36, 0.16, 0.06, "Toleransi Risiko")
    draw_box(ax, 0.03, 0.29, 0.16, 0.05, "Button Muat Ulang")
    draw_box(ax, 0.03, 0.10, 0.16, 0.17, "Info Model", dashed=True)

    draw_box(ax, 0.22, 0.05, 0.76, 0.86, "KONTEN UTAMA")
    draw_box(ax, 0.23, 0.82, 0.74, 0.08, "HEADER DASHBOARD")
    draw_box(ax, 0.23, 0.73, 0.74, 0.07, "PERFORMANCE HIGHLIGHT")
    draw_box(ax, 0.23, 0.66, 0.74, 0.055, "TAB NAVIGATION")

    for i in range(7):
        x = 0.24 + i * 0.105
        tab = Rectangle((x, 0.67), 0.095, 0.03, linewidth=1.0, edgecolor="#6f8fc3", facecolor="#e8edf7")
        ax.add_patch(tab)

    draw_box(ax, 0.23, 0.52, 0.74, 0.12, "ROW METRIK (4-5 KARTU)")
    for i in range(5):
        x = 0.24 + i * 0.145
        draw_box(ax, x, 0.535, 0.13, 0.08, "Kartu", fs=8, lw=1.0, dashed=True)

    draw_box(ax, 0.23, 0.24, 0.47, 0.25, "AREA GRAFIK UTAMA")
    ax.plot([0.25, 0.30, 0.35, 0.42, 0.48, 0.56, 0.66], [0.28, 0.33, 0.30, 0.37, 0.34, 0.40, 0.36], color="#4f6fa3", linewidth=2)

    draw_box(ax, 0.72, 0.24, 0.25, 0.25, "PANEL DETAIL")
    draw_box(ax, 0.735, 0.41, 0.22, 0.06, "Daftar Prediksi", fs=8, lw=1.0, dashed=True)
    draw_box(ax, 0.735, 0.33, 0.22, 0.06, "Rekomendasi", fs=8, lw=1.0, dashed=True)
    draw_box(ax, 0.735, 0.25, 0.22, 0.06, "Confidence/Alert", fs=8, lw=1.0, dashed=True)

    draw_box(ax, 0.23, 0.07, 0.74, 0.14, "ANALISIS TAMBAHAN")
    draw_box(ax, 0.24, 0.09, 0.23, 0.09, "Error Analysis", fs=8, lw=1.0, dashed=True)
    draw_box(ax, 0.49, 0.09, 0.23, 0.09, "Feature Importance", fs=8, lw=1.0, dashed=True)
    draw_box(ax, 0.74, 0.09, 0.22, 0.09, "Sentimen/Signal", fs=8, lw=1.0, dashed=True)

    plt.tight_layout()
    fig.savefig("wireframe_dashboard_rtx.png", dpi=300, bbox_inches="tight")


if __name__ == "__main__":
    main()
