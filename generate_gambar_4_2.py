"""
Generate Gambar 4.2: Visualisasi Pembagian Dataset Training dan Testing
Freeze sampai 2026-01-14 agar konsisten dengan evaluasi Bab IV.
"""
import pandas as pd
import plotly.graph_objects as go
import yfinance as yf
from datetime import datetime

# Download data
print("Mengunduh data RTX...")
end_date = pd.to_datetime(datetime(2026, 1, 15).date())
df = yf.download("RTX", start="1962-01-01", end=end_date, progress=False)
if isinstance(df.columns, pd.MultiIndex):
    df.columns = df.columns.get_level_values(0)
df = df.dropna()

print(f"Data terkumpul: {len(df)} baris dari {df.index[0].date()} hingga {df.index[-1].date()}")

# Target: Percentage Change (same as actual evaluation pipeline)
df['Target'] = df['Close'].pct_change().shift(-1)
df = df.dropna()

# Calculate split index (85% training, 15% testing)
split_idx = int(len(df) * 0.85)
split_date = df.index[split_idx]

print(f"\nSplit index: {split_idx}")
print(f"Split date: {split_date.date()}")
print(f"Training: {split_idx} records ({split_idx/len(df)*100:.1f}%)")
print(f"Testing: {len(df)-split_idx} records ({(len(df)-split_idx)/len(df)*100:.1f}%)")

# Create figure
fig = go.Figure()

# Training set (blue)
fig.add_trace(go.Scatter(
    x=df.index[:split_idx],
    y=df['Close'][:split_idx],
    mode='lines',
    name='Training Set (85%)',
    line=dict(color='#3b82f6', width=1.5),
    hovertemplate='<b>Training</b><br>%{x|%Y-%m-%d}<br>Price: $%{y:.2f}<extra></extra>'
))

# Testing set (green)
fig.add_trace(go.Scatter(
    x=df.index[split_idx:],
    y=df['Close'][split_idx:],
    mode='lines',
    name='Testing Set (15%)',
    line=dict(color='#10b981', width=1.5),
    hovertemplate='<b>Testing</b><br>%{x|%Y-%m-%d}<br>Price: $%{y:.2f}<extra></extra>'
))

# Add vertical line at split point
fig.add_shape(
    type="line",
    x0=split_date,
    x1=split_date,
    y0=0,
    y1=1,
    yref="paper",
    line=dict(color="red", width=2, dash="dash")
)

# Add annotation for split line
fig.add_annotation(
    x=split_date,
    y=1,
    yref="paper",
    text=f"Split Point: {split_date.strftime('%d %B %Y')}",
    showarrow=True,
    arrowhead=2,
    arrowsize=1,
    arrowwidth=2,
    arrowcolor="red",
    ax=0,
    ay=-40,
    bgcolor="rgba(255, 255, 255, 0.9)",
    bordercolor="red",
    borderwidth=2,
    borderpad=5,
    font=dict(size=12, color="red", family="Arial Bold")
)

# Layout
fig.update_layout(
    title={
        'text': 'Visualisasi Pembagian Dataset Training dan Testing (85:15)',
        'x': 0.5,
        'xanchor': 'center',
        'font': {'size': 20, 'family': 'Arial', 'color': '#1f2937'}
    },
    xaxis_title='Tahun',
    yaxis_title='Harga Penutupan (USD)',
    hovermode='x unified',
    template='plotly_white',
    width=1400,
    height=600,
    font=dict(size=12),
    showlegend=True,
    legend=dict(
        yanchor="top",
        y=0.99,
        xanchor="left",
        x=0.01,
        bgcolor="rgba(255, 255, 255, 0.8)",
        bordercolor="rgba(0,0,0,0.2)",
        borderwidth=1
    )
)

# Add annotations for periods
fig.add_annotation(
    x=df.index[int(split_idx/2)],
    y=df['Close'].max() * 0.9,
    text=f"<b>Training Period</b><br>{df.index[0].strftime('%Y-%m-%d')} to {split_date.strftime('%Y-%m-%d')}<br>{split_idx:,} records",
    showarrow=False,
    bgcolor="rgba(59, 130, 246, 0.1)",
    bordercolor="#3b82f6",
    borderwidth=1,
    borderpad=10,
    font=dict(size=11, color="#1e40af")
)

fig.add_annotation(
    x=df.index[split_idx + int((len(df)-split_idx)/2)],
    y=df['Close'].max() * 0.9,
    text=f"<b>Testing Period</b><br>{split_date.strftime('%Y-%m-%d')} to {df.index[-1].strftime('%Y-%m-%d')}<br>{len(df)-split_idx:,} records",
    showarrow=False,
    bgcolor="rgba(16, 185, 129, 0.1)",
    bordercolor="#10b981",
    borderwidth=1,
    borderpad=10,
    font=dict(size=11, color="#065f46")
)

# Update axes
fig.update_xaxes(
    showgrid=True,
    gridwidth=0.5,
    gridcolor='rgba(0,0,0,0.1)'
)

fig.update_yaxes(
    showgrid=True,
    gridwidth=0.5,
    gridcolor='rgba(0,0,0,0.1)'
)

# Save as PNG
print("\nMenyimpan grafik sebagai PNG...")
fig.write_image("Gambar_4_2_Train_Test_Split.png", width=1400, height=600, scale=2)
print("OK: File disimpan: Gambar_4_2_Train_Test_Split.png")

# Save as HTML
fig.write_html("Gambar_4_2_Train_Test_Split.html")
print("OK: HTML interaktif: Gambar_4_2_Train_Test_Split.html")

# Print summary
print(f"\nSummary:")
print(f"   - Total data: {len(df):,} hari trading")
print(f"   - Training: {split_idx:,} records ({split_idx/len(df)*100:.2f}%)")
print(f"   - Testing: {len(df)-split_idx:,} records ({(len(df)-split_idx)/len(df)*100:.2f}%)")
print(f"   - Split date: {split_date.strftime('%d %B %Y')}")
print(f"   - Training period: {df.index[0].strftime('%Y-%m-%d')} to {split_date.strftime('%Y-%m-%d')}")
print(f"   - Testing period: {split_date.strftime('%Y-%m-%d')} to {df.index[-1].strftime('%Y-%m-%d')}")
