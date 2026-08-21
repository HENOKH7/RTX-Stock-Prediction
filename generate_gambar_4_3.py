"""
Generate Gambar 4.3: Ilustrasi Arsitektur XGBoost Model (IMPROVED VERSION)
Menampilkan flow: Input → XGBoost → Output → Price Conversion
Layout yang lebih rapi tanpa text overlapping
"""
import matplotlib.pyplot as plt
import matplotlib.patches as mpatches
from matplotlib.patches import FancyBboxPatch, FancyArrowPatch, Rectangle
import numpy as np

# Create figure dengan size lebih besar
fig, ax = plt.subplots(figsize=(18, 11))
ax.set_xlim(0, 100)
ax.set_ylim(0, 100)
ax.axis('off')

# Colors
color_input = '#3b82f6'      # Blue
color_xgboost = '#8b5cf6'    # Purple
color_output = '#10b981'     # Green
color_price = '#f59e0b'      # Orange
color_arrow = '#6b7280'      # Gray

# ========== TITLE ==========
title_box = Rectangle((10, 92), 80, 6, facecolor='#e5e7eb', edgecolor='black', linewidth=2)
ax.add_patch(title_box)
ax.text(50, 95, 'ARSITEKTUR MODEL XGBOOST UNTUK PREDIKSI HARGA SAHAM RTX', 
        ha='center', va='center', fontsize=16, fontweight='bold')

# ========== INPUT LAYER ==========
input_box = Rectangle((5, 45), 18, 38, facecolor=color_input, alpha=0.15, 
                       edgecolor=color_input, linewidth=3)
ax.add_patch(input_box)

# Input header
ax.text(14, 81, 'INPUT LAYER', ha='center', va='center', 
        fontsize=13, fontweight='bold', color=color_input,
        bbox=dict(boxstyle='round,pad=0.5', facecolor='white', edgecolor=color_input, linewidth=2))

# Input content with better spacing
ax.text(14, 77, '43 FITUR TEKNIKAL', ha='center', va='center', 
        fontsize=11, fontweight='bold')

y = 73
features_list = [
    ('Moving Averages (6)', ['SMA_5, SMA_10, SMA_20', 'EMA_5, EMA_10, EMA_20']),
    ('MACD Variants (4)', ['MACD, MACD_Signal', 'MACD_Histogram, MACD_EMA_5']),
    ('RSI Variants (2)', ['RSI, RSI_EMA_14']),
    ('Price Ratios (4)', ['Price_SMA_5, Price_SMA_10', 'Price_SMA_20, Price_EMA_20']),
    ('Bollinger Bands (5)', ['BB_Upper, BB_Lower', 'BB_Mid, BB_Width, BB_Pos']),
    ('Stochastic (2)', ['Stochastic_K, Stochastic_D']),
    ('ATR & Volume (5)', ['ATR, Vol_SMA_20, Vol_Ratio', 'Vol_Change, Price_Volume']),
    ('Price Dynamics (3)', ['Price_Change, Price_Change_5', 'High_Low_Pct']),
    ('Lag Features (3)', ['Close_Lag_1, Vol_Lag_1', 'Price_Change_Lag_1']),
    ('Calendar/Volatility (7)', ['Day_of_Week, Month, Month_End', 'Month_Start, Return_1d, Vol_5d, Vol_20d'])
]

for category, items in features_list:
    ax.text(7, y, f'• {category}', ha='left', va='center', 
            fontsize=9, fontweight='bold', color='#1e40af')
    y -= 3.5
    for item in items:
        ax.text(8.5, y, item, ha='left', va='center', 
                fontsize=8, style='italic', color='#374151')
        y -= 3
    y -= 1

# RobustScaler note
ax.text(14, 48, 'Preprocessing: RobustScaler', ha='center', va='center',
        fontsize=9, fontweight='bold', 
        bbox=dict(boxstyle='round', facecolor='#fef3c7', edgecolor='#f59e0b'))

# ========== XGBOOST LAYER ==========
xgb_box = Rectangle((30, 45), 25, 38, facecolor=color_xgboost, alpha=0.15,
                     edgecolor=color_xgboost, linewidth=3)
ax.add_patch(xgb_box)

# XGBoost header
ax.text(42.5, 81, 'XGBOOST MODEL', ha='center', va='center',
        fontsize=13, fontweight='bold', color=color_xgboost,
        bbox=dict(boxstyle='round,pad=0.5', facecolor='white', edgecolor=color_xgboost, linewidth=2))

ax.text(42.5, 77, 'Gradient Boosting Framework', ha='center', va='center',
        fontsize=10, style='italic', color='#6b21a8')

# Hyperparameters
ax.text(42.5, 73, 'HYPERPARAMETERS', ha='center', va='center',
        fontsize=10, fontweight='bold', 
        bbox=dict(boxstyle='round', facecolor='#e9d5ff'))

params_col1 = [
    'n_estimators: 500',
    'max_depth: 7',
    'learning_rate: 0.08',
    'min_child_weight: 10',
    'gamma: 0.0'
]

params_col2 = [
    'subsample: 0.8',
    'colsample_bytree: 0.8',
    'reg_alpha: 0.0 (L1)',
    'reg_lambda: 1.0 (L2)',
    'objective: reg:squarederror'
]

y = 68
for param in params_col1:
    ax.text(36, y, param, ha='left', va='center', fontsize=8.5, family='monospace')
    y -= 3

y = 68
for param in params_col2:
    ax.text(45, y, param, ha='left', va='center', fontsize=8.5, family='monospace')
    y -= 3

# Trees visualization
ax.text(42.5, 51, '500 DECISION TREES', ha='center', va='center',
        fontsize=10, fontweight='bold', color='#6b21a8')

tree_positions = [34, 37.5, 41, 44.5, 48, 51.5]
for i, x_pos in enumerate(tree_positions):
    tree = Rectangle((x_pos, 46.5), 2.5, 3.5, facecolor='#ddd6fe', 
                     edgecolor='#6b21a8', linewidth=1.5)
    ax.add_patch(tree)
    ax.text(x_pos+1.25, 48.2, f'T{i+1}', ha='center', va='center',
            fontsize=8, fontweight='bold')

ax.text(42.5, 45.5, '... ensemble of 500 trees ...', ha='center', va='center',
        fontsize=7, style='italic', color='#6b21a8')

# ========== OUTPUT LAYER ==========
output_box = Rectangle((62, 55), 15, 28, facecolor=color_output, alpha=0.15,
                        edgecolor=color_output, linewidth=3)
ax.add_patch(output_box)

ax.text(69.5, 81, 'OUTPUT', ha='center', va='center',
        fontsize=13, fontweight='bold', color=color_output,
        bbox=dict(boxstyle='round,pad=0.5', facecolor='white', edgecolor=color_output, linewidth=2))

ax.text(69.5, 76, 'Percentage Change', ha='center', va='center',
        fontsize=11, fontweight='bold')
ax.text(69.5, 73, 'Prediction', ha='center', va='center',
        fontsize=11, fontweight='bold')

ax.text(69.5, 69, 'Format:', ha='center', va='center', fontsize=9, fontweight='bold')
ax.text(69.5, 66, 'y_pred = predicted_%_change', ha='center', va='center',
        fontsize=9, family='monospace',
        bbox=dict(boxstyle='round', facecolor='#d1fae5'))

ax.text(69.5, 62, 'Example:', ha='center', va='center', fontsize=9, fontweight='bold')
ax.text(69.5, 59, 'y_pred = +1.25%', ha='center', va='center',
        fontsize=10, fontweight='bold', family='monospace',
        bbox=dict(boxstyle='round', facecolor='#6ee7b7'))

ax.text(69.5, 56.5, 'Represents expected return', ha='center', va='center',
        fontsize=7.5, style='italic')

# ========== PRICE CONVERSION ==========
price_box = Rectangle((83, 55), 13, 28, facecolor=color_price, alpha=0.15,
                       edgecolor=color_price, linewidth=3)
ax.add_patch(price_box)

ax.text(89.5, 81, 'CONVERSION', ha='center', va='center',
        fontsize=12, fontweight='bold', color=color_price,
        bbox=dict(boxstyle='round,pad=0.5', facecolor='white', edgecolor=color_price, linewidth=2))

ax.text(89.5, 76, 'Convert % to', ha='center', va='center', fontsize=10)
ax.text(89.5, 73, 'Absolute Price', ha='center', va='center', fontsize=10, fontweight='bold')

ax.text(89.5, 69, 'Formula:', ha='center', va='center', fontsize=9, fontweight='bold')
ax.text(89.5, 66, 'Price_tomorrow =', ha='center', va='center', fontsize=8)
ax.text(89.5, 63.5, 'Price_today * (1 + y_pred/100)', ha='center', va='center',
        fontsize=8, family='monospace',
        bbox=dict(boxstyle='round', facecolor='#fef3c7'))

ax.text(89.5, 59.5, 'Example:', ha='center', va='center', fontsize=9, fontweight='bold')
ax.text(89.5, 57.5, 'Today: $200.00', ha='center', va='center', fontsize=8)
ax.text(89.5, 55.5, 'y_pred = +1.25%', ha='center', va='center', fontsize=8)
ax.text(89.5, 53.5, '────────────', ha='center', va='center', fontsize=8)
ax.text(89.5, 51.5, 'Tomorrow:', ha='center', va='center', fontsize=8, fontweight='bold')
ax.text(89.5, 49, '$200 * 1.0125', ha='center', va='center', fontsize=8, family='monospace')
ax.text(89.5, 46.5, '= $202.50', ha='center', va='center', fontsize=9, fontweight='bold',
        bbox=dict(boxstyle='round', facecolor='#fed7aa'))

# ========== ARROWS ==========
# Input → XGBoost
arrow1 = FancyArrowPatch((23, 65), (30, 65), arrowstyle='->', mutation_scale=25,
                        linewidth=3, color=color_arrow, zorder=5)
ax.add_patch(arrow1)
ax.text(26.5, 68, '43 features', ha='center', va='center', fontsize=8.5,
        bbox=dict(boxstyle='round', facecolor='white', edgecolor=color_arrow))

# XGBoost → Output  
arrow2 = FancyArrowPatch((55, 65), (62, 65), arrowstyle='->', mutation_scale=25,
                        linewidth=3, color=color_arrow, zorder=5)
ax.add_patch(arrow2)
ax.text(58.5, 68, 'Ensemble', ha='center', va='center', fontsize=8.5,
        bbox=dict(boxstyle='round', facecolor='white', edgecolor=color_arrow))

# Output → Price
arrow3 = FancyArrowPatch((77, 65), (83, 65), arrowstyle='->', mutation_scale=25,
                        linewidth=3, color=color_arrow, zorder=5)
ax.add_patch(arrow3)
ax.text(80, 68, 'Convert', ha='center', va='center', fontsize=8.5,
        bbox=dict(boxstyle='round', facecolor='white', edgecolor=color_arrow))

# ========== WORKFLOW LINE ==========
workflow_line = Rectangle((5, 40), 91, 0.5, facecolor='#3b82f6', alpha=0.3)
ax.add_patch(workflow_line)
ax.text(50, 37.5, 'END-TO-END PREDICTION WORKFLOW', ha='center', va='center',
        fontsize=11, fontweight='bold', color='#1e40af',
        bbox=dict(boxstyle='round', facecolor='#dbeafe', edgecolor='#3b82f6', linewidth=1.5))

# ========== PERFORMANCE METRICS ==========
metrics_box = Rectangle((10, 20), 80, 12, facecolor='#fef2f2', 
                        edgecolor='#dc2626', linewidth=2.5)
ax.add_patch(metrics_box)

ax.text(50, 29.5, 'MODEL PERFORMANCE (Testing Set)', ha='center', va='center',
        fontsize=12, fontweight='bold', color='#991b1b')

# Metrics in organized layout
metric_y = 25.5
metrics_data = [
    ('MAPE: 1.28%', 'R²: 0.9970', 'RMSE: $1.55'),
    ('MAE: $1.04', 'Predictions: 2,408', '')
]

for row in metrics_data:
    x_positions = [25, 50, 75]
    for i, metric in enumerate(row):
        if metric:
            ax.text(x_positions[i], metric_y, metric, ha='center', va='center',
                   fontsize=10, fontweight='bold',
                   bbox=dict(boxstyle='round', facecolor='#fef9c3', edgecolor='#ca8a04'))
    metric_y -= 4

ax.text(50, 21.5, 'Training Time: ~15 seconds  |  Dataset: RTX (1962-2026, 16,054 records)',
        ha='center', va='center', fontsize=9, style='italic', color='#4b5563')

# ========== FOOTER ==========
footer_box = Rectangle((10, 8), 80, 8, facecolor='#f3f4f6', edgecolor='#6b7280', linewidth=1.5)
ax.add_patch(footer_box)

ax.text(50, 13.5, 'KEY INNOVATION: Percentage Change Approach', ha='center', va='center',
        fontsize=10, fontweight='bold', color='#374151')
ax.text(50, 11, '• Eliminates price scale bias from 63-year historical data ($0.07 - $201.92)', 
        ha='center', va='center', fontsize=8.5)
ax.text(50, 9.5, '• Model learns return patterns, not absolute prices → Better generalization',
        ha='center', va='center', fontsize=8.5)

ax.text(50, 5, 'Gambar 4.3: Arsitektur Model XGBoost dengan Percentage Change Approach',
        ha='center', va='center', fontsize=10, style='italic', color='#6b7280')

plt.tight_layout()
plt.savefig('Gambar_4_3_Arsitektur_XGBoost.png', dpi=300, bbox_inches='tight', 
            facecolor='white', edgecolor='none')
print("OK: File disimpan: Gambar_4_3_Arsitektur_XGBoost.png")

plt.savefig('Gambar_4_3_Arsitektur_XGBoost.pdf', bbox_inches='tight', 
            facecolor='white', edgecolor='none')
print("OK: PDF version: Gambar_4_3_Arsitektur_XGBoost.pdf")
plt.close()

print("\nImproved Diagram Created:")
print("   - Clean layout - no text overlapping")
print("   - Better spacing and organization")
print("   - Professional color scheme")
print("   - Clear workflow visualization")
print("   - Complete performance metrics")
print("   - High resolution (300 DPI)")

