"""
Generate Gambar 4.3: Diagram arsitektur XGBoost versi sederhana.
"""
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch, FancyArrowPatch


fig, ax = plt.subplots(figsize=(12, 4.5))
ax.set_xlim(0, 100)
ax.set_ylim(0, 100)
ax.axis('off')

box_style = dict(boxstyle='round,pad=0.8', facecolor='#f8fafc', edgecolor='#111827', linewidth=2)

boxes = [
    (5, 32, 18, 36, 'INPUT\n43 fitur'),
    (30, 32, 20, 36, 'XGBOOST\n500 trees'),
    (56, 32, 18, 36, 'OUTPUT\nPerubahan %'),
    (80, 32, 15, 36, 'KONVERSI\nHarga absolut'),
]

for x, y, w, h, label in boxes:
    ax.add_patch(FancyBboxPatch((x, y), w, h, **box_style))
    ax.text(x + w / 2, y + h / 2, label, ha='center', va='center', fontsize=12, fontweight='bold', color='#111827')

arrows = [
    ((23, 50), (30, 50)),
    ((50, 50), (56, 50)),
    ((74, 50), (80, 50)),
]

for start, end in arrows:
    ax.add_patch(FancyArrowPatch(start, end, arrowstyle='->', mutation_scale=20, linewidth=2.2, color='#111827'))

ax.text(50, 85, 'Arsitektur Model XGBoost', ha='center', va='center', fontsize=16, fontweight='bold', color='#111827')
ax.text(50, 16, 'Alur sederhana untuk Bab IV', ha='center', va='center', fontsize=10, style='italic', color='#374151')

plt.tight_layout()
plt.savefig('Gambar_4_3_Arsitektur_XGBoost.png', dpi=300, bbox_inches='tight', facecolor='white', edgecolor='none')
print('OK: Gambar_4_3_Arsitektur_XGBoost.png')

plt.savefig('Gambar_4_3_Arsitektur_XGBoost.pdf', bbox_inches='tight', facecolor='white', edgecolor='none')
print('OK: Gambar_4_3_Arsitektur_XGBoost.pdf')

plt.close()
