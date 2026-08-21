# -*- coding: utf-8 -*-
"""Generate sketch-style wireframe PNG for RTX dashboard (no overlapping labels)."""

import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle, FancyBboxPatch


def add_rect(ax, x, y, w, h, label=None, lw=1.8, dashed=False, rounded=False, fs=10):
    if rounded:
        patch = FancyBboxPatch(
            (x, y),
            w,
            h,
            boxstyle="round,pad=0.004,rounding_size=0.01",
            linewidth=lw,
            edgecolor="#4a4a4a",
            facecolor="#f6f6f6",
            linestyle="--" if dashed else "-",
        )
    else:
        patch = Rectangle(
            (x, y),
            w,
            h,
            linewidth=lw,
            edgecolor="#4a4a4a",
            facecolor="#f6f6f6",
            linestyle="--" if dashed else "-",
        )
    ax.add_patch(patch)

    if label:
        ax.text(
            x + 0.008,
            y + h - 0.012,
            label,
            ha="left",
            va="top",
            fontsize=fs,
            color="#303030",
            fontweight="bold",
        )


def add_center_text(ax, x, y, text, fs=9, weight="normal"):
    ax.text(x, y, text, ha="center", va="center", fontsize=fs, color="#2f2f2f", fontweight=weight)


def main() -> None:
    fig, ax = plt.subplots(figsize=(16, 9), dpi=220)
    fig.patch.set_facecolor("#ececec")
    ax.set_facecolor("#ececec")
    ax.set_xlim(0, 1)
    ax.set_ylim(0, 1)
    ax.axis("off")

    # Outer frame
    add_rect(ax, 0.05, 0.06, 0.90, 0.88, lw=2.4)

    # Browser/header bars
    add_rect(ax, 0.07, 0.91, 0.86, 0.035, lw=2.0)
    add_center_text(ax, 0.50, 0.927, "RTX Dashboard", fs=11, weight="bold")

    add_rect(ax, 0.07, 0.862, 0.86, 0.04, lw=1.7)
    add_rect(ax, 0.085, 0.872, 0.08, 0.02, rounded=True, lw=1.4)
    add_rect(ax, 0.18, 0.872, 0.73, 0.02, rounded=True, lw=1.4)

    # Top utility row
    add_rect(ax, 0.07, 0.802, 0.86, 0.05, lw=1.7)
    add_rect(ax, 0.095, 0.812, 0.10, 0.03, dashed=True)
    add_rect(ax, 0.22, 0.812, 0.28, 0.03, rounded=True)
    add_center_text(ax, 0.27, 0.827, "search", fs=9)

    add_rect(ax, 0.76, 0.812, 0.05, 0.03, rounded=True)
    add_center_text(ax, 0.785, 0.827, "notif", fs=8)
    add_rect(ax, 0.82, 0.812, 0.05, 0.03, rounded=True)
    add_center_text(ax, 0.845, 0.827, "set", fs=8)
    add_rect(ax, 0.88, 0.812, 0.04, 0.03, rounded=True)
    add_center_text(ax, 0.90, 0.827, "usr", fs=8)

    # Sidebar
    add_rect(ax, 0.08, 0.14, 0.12, 0.64, label="Sidebar", lw=1.9)

    side_labels = [
        "Sumber Data",
        "Freeze Data",
        "Tanggal",
        "Rentang Train",
        "Horizon",
        "Risiko",
        "Reload",
    ]
    y = 0.73
    for label in side_labels:
        add_rect(ax, 0.093, y, 0.094, 0.043, rounded=True, lw=1.3)
        add_center_text(ax, 0.14, y + 0.0215, label, fs=7.8)
        y -= 0.057

    # Main content frame
    add_rect(ax, 0.22, 0.14, 0.69, 0.64, label="Main Content", lw=1.9)

    # Tabs row
    tab_names = [
        "Ringkasan",
        "Prediksi",
        "Performa",
        "Forecast",
        "Teknikal",
        "Sentimen",
    ]
    tab_x = 0.25
    for i, name in enumerate(tab_names):
        add_rect(ax, tab_x, 0.72, 0.10, 0.038, rounded=True, lw=1.2)
        add_center_text(ax, tab_x + 0.05, 0.739, name, fs=7.7)
        tab_x += 0.108

    # KPI cards
    card_x = 0.245
    for name in ["Harga", "MAPE", "R2", "Akurasi"]:
        add_rect(ax, card_x, 0.64, 0.155, 0.065, dashed=True)
        add_center_text(ax, card_x + 0.077, 0.673, name, fs=8.5, weight="bold")
        card_x += 0.17

    # Chart area
    add_rect(ax, 0.245, 0.40, 0.43, 0.22, label="Chart Prediksi", dashed=False)
    ax.plot(
        [0.265, 0.31, 0.35, 0.40, 0.47, 0.53, 0.60, 0.655],
        [0.44, 0.50, 0.47, 0.55, 0.49, 0.58, 0.53, 0.60],
        color="#5b5b5b",
        linewidth=1.8,
    )
    ax.plot([0.26, 0.66], [0.42, 0.42], color="#5b5b5b", linewidth=1.2)

    # Right detail panel
    add_rect(ax, 0.695, 0.40, 0.195, 0.22, label="Panel Prediksi")
    add_rect(ax, 0.708, 0.54, 0.17, 0.055, dashed=True)
    add_rect(ax, 0.708, 0.47, 0.17, 0.055, dashed=True)
    add_rect(ax, 0.708, 0.405, 0.17, 0.05, dashed=True)
    add_center_text(ax, 0.793, 0.567, "Daftar Tanggal", fs=7.8)
    add_center_text(ax, 0.793, 0.497, "Rekomendasi", fs=7.8)
    add_center_text(ax, 0.793, 0.43, "Confidence", fs=7.8)

    # Bottom analysis cards
    add_rect(ax, 0.245, 0.18, 0.645, 0.19, label="Analisis Tambahan")
    add_rect(ax, 0.26, 0.205, 0.195, 0.14, dashed=True)
    add_center_text(ax, 0.3575, 0.275, "Error Analysis", fs=8.5)
    add_rect(ax, 0.47, 0.205, 0.195, 0.14, dashed=True)
    add_center_text(ax, 0.5675, 0.275, "Feature Importance", fs=8.5)
    add_rect(ax, 0.68, 0.205, 0.195, 0.14, dashed=True)
    add_center_text(ax, 0.7775, 0.275, "Signal / Sentimen", fs=8.5)

    # Caption
    ax.text(
        0.05,
        0.03,
        "Gambar 4.7 Wireframe Dashboard Prediksi Harga Saham RTX (gaya sketsa monokrom)",
        fontsize=10,
        color="#222222",
        fontweight="bold",
    )

    plt.tight_layout(pad=0.8)
    fig.savefig("wireframe_dashboard_rtx_sketch.png", dpi=300, bbox_inches="tight")


if __name__ == "__main__":
    main()
