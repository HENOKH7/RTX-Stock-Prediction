# -*- coding: utf-8 -*-
"""Generate grayscale wireframe closely matching the provided sketch style."""

import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle, FancyBboxPatch


BG = "#dcdcdc"
PANEL = "#efefef"
LINE = "#3f3f3f"
MID = "#7a7a7a"
DARK = "#2a2a2a"


def box(ax, x, y, w, h, lw=1.6, roundness=0.0, fill=PANEL, dash=False):
    if roundness > 0:
        patch = FancyBboxPatch(
            (x, y),
            w,
            h,
            boxstyle=f"round,pad=0.002,rounding_size={roundness}",
            linewidth=lw,
            edgecolor=LINE,
            facecolor=fill,
            linestyle="--" if dash else "-",
        )
    else:
        patch = Rectangle(
            (x, y),
            w,
            h,
            linewidth=lw,
            edgecolor=LINE,
            facecolor=fill,
            linestyle="--" if dash else "-",
        )
    ax.add_patch(patch)


def txt(ax, x, y, s, fs=9, w="normal", ha="left"):
    ax.text(x, y, s, fontsize=fs, color=DARK, fontweight=w, ha=ha, va="center")


def x_placeholder(ax, x, y, w, h, lw=1.4):
    box(ax, x, y, w, h, lw=lw)
    ax.plot([x, x + w], [y, y + h], color=MID, linewidth=lw)
    ax.plot([x + w, x], [y, y + h], color=MID, linewidth=lw)


def section_grid(ax, start_x, start_y, cols=5, card_w=0.13, card_h=0.095, gap=0.012):
    for i in range(cols):
        x = start_x + i * (card_w + gap)
        x_placeholder(ax, x, start_y, card_w, card_h)
        box(ax, x, start_y - 0.024, card_w * 0.95, 0.012, lw=1.0, fill="#909090")
        box(ax, x, start_y - 0.042, card_w * 0.58, 0.010, lw=1.0, fill="#9a9a9a")
        box(ax, x + card_w * 0.62, start_y - 0.042, card_w * 0.30, 0.010, lw=1.0, fill="#9a9a9a")
        box(ax, x, start_y - 0.058, card_w * 0.34, 0.009, lw=1.0, fill="#a5a5a5")
        box(ax, x + card_w * 0.38, start_y - 0.058, card_w * 0.36, 0.009, lw=1.0, fill="#a5a5a5")


def main() -> None:
    fig, ax = plt.subplots(figsize=(16, 8.8), dpi=240)
    fig.patch.set_facecolor(BG)
    ax.set_facecolor(BG)
    ax.set_xlim(0, 1)
    ax.set_ylim(0, 1)
    ax.axis("off")

    # Outer app frame
    box(ax, 0.04, 0.06, 0.92, 0.88, lw=2.4)

    # Browser top bar and URL bar
    box(ax, 0.04, 0.91, 0.92, 0.035, lw=2.0)
    txt(ax, 0.50, 0.928, "RTX Dashboard", fs=11, w="bold", ha="center")

    box(ax, 0.04, 0.856, 0.92, 0.048, lw=1.9)
    box(ax, 0.05, 0.866, 0.11, 0.028, lw=1.3, roundness=0.01)
    txt(ax, 0.066, 0.880, "<  >  R", fs=9, w="bold")
    box(ax, 0.17, 0.866, 0.77, 0.028, lw=1.3, roundness=0.004)
    txt(ax, 0.18, 0.880, "https://rtx-dashboard.streamlit.app/", fs=8)

    # Top tools row
    box(ax, 0.04, 0.805, 0.92, 0.048, lw=1.8)
    x_placeholder(ax, 0.07, 0.814, 0.09, 0.031, lw=1.3)
    box(ax, 0.19, 0.816, 0.32, 0.027, lw=1.4, roundness=0.015)
    txt(ax, 0.202, 0.829, "search...", fs=8, w="normal")

    btn_x = 0.75
    for label in ["Upload", "Noti.", "Sett."]:
        box(ax, btn_x, 0.812, 0.065, 0.031, lw=1.2, roundness=0.008)
        txt(ax, btn_x + 0.033, 0.828, label, fs=8, ha="center")
        btn_x += 0.075

    # Sidebar
    box(ax, 0.052, 0.09, 0.125, 0.70, lw=1.7)

    y = 0.736
    for label in ["Home", "My Channel", "Trending", "Subscription", "History", "Watch Later"]:
        box(ax, 0.065, y, 0.095, 0.035, lw=1.1, roundness=0.008)
        txt(ax, 0.112, y + 0.018, label, fs=8, ha="center")
        y -= 0.05

    txt(ax, 0.06, 0.315, "Quick Filters", fs=9, w="bold")
    yy = 0.285
    for _ in range(4):
        box(ax, 0.067, yy, 0.013, 0.022, lw=1.0)
        ax.plot([0.0695, 0.0775], [yy + 0.004, yy + 0.018], color=MID, linewidth=1.0)
        ax.plot([0.0775, 0.0695], [yy + 0.004, yy + 0.018], color=MID, linewidth=1.0)
        box(ax, 0.09, yy + 0.002, 0.07, 0.017, lw=1.0, fill="#8e8e8e")
        yy -= 0.04

    # Main nav buttons
    x0 = 0.36
    for label in ["Ringkasan", "Prediksi", "Performa"]:
        box(ax, x0, 0.74, 0.09, 0.035, lw=1.2, roundness=0.008)
        txt(ax, x0 + 0.045, 0.757, label, fs=8, ha="center")
        x0 += 0.105

    # Hero/banner
    x_placeholder(ax, 0.30, 0.59, 0.43, 0.15, lw=1.6)

    # Recommended section
    txt(ax, 0.12 + 0.11, 0.565, "Recommended", fs=11, w="bold")
    section_grid(ax, start_x=0.12 + 0.11, start_y=0.435, cols=5, card_w=0.14, card_h=0.095, gap=0.012)

    # Recently uploaded section
    txt(ax, 0.12 + 0.11, 0.305, "Recently Uploaded", fs=11, w="bold")
    section_grid(ax, start_x=0.12 + 0.11, start_y=0.175, cols=5, card_w=0.14, card_h=0.095, gap=0.012)

    # Caption
    txt(
        ax,
        0.05,
        0.025,
        "Gambar Wireframe Dashboard RTX - gaya sketsa hitam putih abu-abu (tanpa teks bertumpuk)",
        fs=10,
        w="bold",
    )

    plt.tight_layout(pad=0.5)
    fig.savefig("wireframe_dashboard_rtx_bw_precise.png", dpi=300, bbox_inches="tight")


if __name__ == "__main__":
    main()
