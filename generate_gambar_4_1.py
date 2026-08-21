"""
Generate Full Historical Price Chart (1962-2026) untuk BAB IV Gambar 4.1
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

# Create line chart
fig = go.Figure()

fig.add_trace(go.Scatter(
    x=df.index,
    y=df['Close'],
    mode='lines',
    name='RTX Close Price',
    line=dict(color='#3b82f6', width=1.5),
    hovertemplate='<b>%{x|%Y-%m-%d}</b><br>Price: $%{y:.2f}<extra></extra>'
))

# Highlight major events
events = [
    {'date': '1987-10-19', 'label': 'Black Monday 1987', 'color': 'red'},
    {'date': '2000-03-10', 'label': 'Dot-com Peak 2000', 'color': 'orange'},
    {'date': '2008-09-15', 'label': 'Financial Crisis 2008', 'color': 'red'},
    {'date': '2020-03-16', 'label': 'COVID-19 Crash 2020', 'color': 'red'},
]

for event in events:
    try:
        fig.add_vline(
            x=event['date'], 
            line_dash="dash", 
            line_color=event['color'],
            annotation_text=event['label'],
            annotation_position="top"
        )
    except:
        pass

# Layout
fig.update_layout(
    title={
        'text': 'Grafik Pergerakan Harga Saham RTX Corporation (1962-2026)',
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
        x=0.01
    )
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

# Save as PNG (high resolution for thesis)
print("\nMenyimpan grafik sebagai PNG...")
fig.write_image("Gambar_4_1_RTX_Historical_Price.png", width=1400, height=600, scale=2)
print("OK: File disimpan: Gambar_4_1_RTX_Historical_Price.png")

# Save as HTML (interactive backup)
fig.write_html("Gambar_4_1_RTX_Historical_Price.html")
print("OK: HTML interaktif: Gambar_4_1_RTX_Historical_Price.html")

# Print statistics
print(f"\nStatistik Data:")
print(f"   - Periode: {df.index[0].date()} s/d {df.index[-1].date()}")
print(f"   - Total hari trading: {len(df):,} hari")
print(f"   - Harga terendah: ${df['Close'].min():.2f}")
print(f"   - Harga tertinggi: ${df['Close'].max():.2f}")
print(f"   - Harga rata-rata: ${df['Close'].mean():.2f}")
