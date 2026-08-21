import streamlit as st
import requests
import pandas as pd
from io import BytesIO
from datetime import datetime

# --- KONFIGURASI API ---
# Catatan Keamanan: Menyertakan API key langsung di dalam kode kurang disarankan untuk produksi (sebaiknya gunakan environment variables).
API_KEY = "3474ed961f5bd2696c0285d7f816fb66"
BASE_URL = "http://api.mediastack.com/v1/news"

# --- PENGATURAN HALAMAN DASHBOARD ---
st.set_page_config(page_title="Dashboard Berita RTX Corp", page_icon="📈", layout="wide")

st.title("📈 Dashboard Berita Saham: RTX Corporation (Raytheon)")
st.write("Menampilkan berita terbaru terkait RTX Corporation dari Mediastack API dan mengekstraknya ke dalam format Excel.")
st.markdown("---")

# --- FUNGSI MENGAMBIL DATA ---
@st.cache_data(ttl=3600) # Data di-cache selama 1 jam agar tidak menghabiskan limit API
def get_news_data():
    # Menggunakan kata kunci spesifik untuk menangkap nama baru dan lama
    params = {
        "access_key": API_KEY,
        "keywords": "Raytheon", # Ubah menjadi lebih sederhana, misalnya "Raytheon" atau "RTX"
        "languages": "en", 
        "sort": "published_desc",
        "limit": 100 
    }
    
    try:
        response = requests.get(BASE_URL, params=params)
        response.raise_for_status()
        json_data = response.json()
        
        # Mengecek apakah ada error dari API (misalnya limit habis)
        if "error" in json_data:
            st.error(f"API Error: {json_data['error']['message']}")
            return []
            
        return json_data.get("data", [])
        
    except requests.exceptions.RequestException as e:
        st.error(f"Gagal terhubung ke API: {e}")
        return []

# --- MEMUAT DAN MEMPROSES DATA ---
with st.spinner('Mengambil berita terbaru dari Mediastack...'):
    news_items = get_news_data()

if not news_items:
    st.warning("Tidak ada berita yang ditemukan atau terjadi kesalahan pada API.")
else:
    # Mengonversi JSON menjadi Pandas DataFrame untuk memudahkan manipulasi tabel
    df = pd.DataFrame(news_items)
    
    # Memilih kolom yang relevan untuk ditampilkan dan diekspor
    if not df.empty:
        # Menyesuaikan kolom jika API mengembalikan struktur yang berbeda
        columns_to_keep = ['published_at', 'title', 'source', 'author', 'description', 'url']
        df = df[[col for col in columns_to_keep if col in df.columns]]
        
        # Merapikan format tanggal
        df['published_at'] = pd.to_datetime(df['published_at']).dt.strftime('%Y-%m-%d %H:%M:%S')
        df.rename(columns={'published_at': 'Tanggal Publikasi', 'title': 'Judul Berita', 
                           'source': 'Sumber', 'author': 'Penulis', 
                           'description': 'Deskripsi', 'url': 'Tautan'}, inplace=True)
        
        # --- MENAMPILKAN DASHBOARD ---
        col1, col2 = st.columns([3, 1])
        
        with col1:
            st.subheader(f"Total Berita Ditemukan: {len(df)}")
            # Menampilkan tabel interaktif di Streamlit
            st.dataframe(df, use_container_width=True)
            
        with col2:
            st.subheader("Ekspor Data")
            st.write("Unduh data berita di samping ke dalam format Excel (.xlsx) untuk analisis lebih lanjut.")
            
            # Membuat file Excel di dalam memori (buffer) agar bisa diunduh
            buffer = BytesIO()
            with pd.ExcelWriter(buffer, engine='openpyxl') as writer:
                df.to_excel(writer, index=False, sheet_name='Berita RTX')
            
            # Tombol Unduh
            st.download_button(
                label="📥 Unduh Data ke Excel",
                data=buffer.getvalue(),
                file_name=f"Berita_RTX_Corporation_{datetime.now().strftime('%Y%m%d')}.xlsx",
                mime="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet"
            )
            
        # Menampilkan feed berita dalam format kartu
        st.markdown("---")
        st.subheader("📰 Sorotan Berita Terbaru")
        for i, row in df.head(5).iterrows(): # Menampilkan 5 berita teratas sebagai cuplikan
            st.markdown(f"**[{row['Judul Berita']}]({row['Tautan']})**")
            st.caption(f"{row['Sumber']} - {row['Tanggal Publikasi']}")
            st.write(row['Deskripsi'])
            st.markdown("---")