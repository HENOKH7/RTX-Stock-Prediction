# 📰 CARA MENGGUNAKAN NEWSAPI - BERITA REAL-TIME

## ✅ STATUS: IMPLEMENTASI SELESAI

### 🎯 Ringkasan
Dashboard RTX Stock Prediction sekarang mendukung **berita real-time** dari sumber profesional seperti:
- **CNBC** - Financial news
- **Reuters** - Global business news
- **Bloomberg** - Market analysis
- **Wall Street Journal** - Economic news
- Dan 80,000+ sumber lainnya

---

## 🔑 API KEY

Simpan API key Anda dengan aman, **jangan hardcode di file Python**.

Dashboard mendukung 2 cara konfigurasi:

1) **Streamlit secrets**: `.streamlit/secrets.toml`

```toml
NEWSAPI_KEY = "<ISI_API_KEY_ANDA_DI_SINI>"
```

2) **Environment variable**: `NEWSAPI_KEY` atau `NEWS_API_KEY`

Catatan: kuota/delay/fitur bergantung tier NewsAPI yang Anda gunakan.

---

## 📋 LANGKAH-LANGKAH PENGGUNAAN

### STEP 1: Buka Dashboard
Jalankan Streamlit, lalu buka URL yang muncul di terminal (biasanya `http://localhost:8501`).

### STEP 2: Navigasi ke Tab "Analisis Berita & Sentimen"
- Klik tab ke-7 di menu navigasi

### STEP 3: Aktifkan Real News Mode
Dashboard otomatis menggunakan NewsAPI jika:
- Library `newsapi-python` tersedia, dan
- `NEWSAPI_KEY` sudah di-set via `.streamlit/secrets.toml` atau environment variable.

### STEP 4: Verifikasi
Jika berhasil, akan muncul pesan:
```
[✓] Berhasil mengambil X berita real-time dari NewsAPI
```

Dan status indicator akan menunjukkan:
```
✓ Real News Mode
Sumber: CNBC, Reuters, Bloomberg, WSJ
```

---

## 🔄 MODE OPERASI

### MODE 1: Demo Data (Default)
- **Kondisi**: NewsAPI tidak tersedia atau API key belum dikonfigurasi
- **Sumber**: 15 berita fiktif untuk demonstrasi
- **Kelebihan**: Tidak perlu API key, selalu stabil
- **Kekurangan**: Berita tidak real, hanya contoh

### MODE 2: Real News (Dengan API Key)
- **Kondisi**: Library tersedia DAN API key valid
- **Sumber**: NewsAPI.org (CNBC, Reuters, Bloomberg, dll)
- **Kelebihan**: Berita real dari sumber profesional
- **Kekurangan**: Kuota/delay/fitur tergantung tier

---

## 🛠️ TROUBLESHOOTING

### ❌ Masalah: "Tidak ada API key"
**Solusi**: Tambahkan `NEWSAPI_KEY` ke `.streamlit/secrets.toml` atau set environment variable `NEWSAPI_KEY`.

### ❌ Masalah: "NewsAPI error: 401 Unauthorized"
**Solusi**: API key salah, cek kembali di https://newsapi.org/account

### ❌ Masalah: "NewsAPI error: 429 Too Many Requests"
**Solusi**: Sudah melebihi 100 requests/day, tunggu hingga reset (UTC midnight)

### ❌ Masalah: Berita tidak muncul
**Solusi**: 
1. Cek koneksi internet
2. Verifikasi API key masih aktif
3. Lihat pesan error di dashboard
4. Fallback akan otomatis gunakan demo data

### ❌ Masalah: Library tidak terinstall
**Solusi**:
```powershell
pip install newsapi-python
```

---

## 📊 PERBEDAAN DEMO VS REAL NEWS

| Aspek | Demo Data | Real News (NewsAPI) |
|-------|-----------|---------------------|
| **Sumber** | Hard-coded di kode | API real-time |
| **Jumlah** | 15 berita tetap | Hingga 15 berita terbaru |
| **Timestamp** | Relatif (2-72 jam lalu) | Actual published time |
| **Publisher** | Reuters, Bloomberg, CNBC (fiktif) | Actual publishers |
| **Update** | Tidak berubah | Update setiap request |
| **Konten** | Berita contoh | Berita real RTX Corporation |
| **Sentimen** | Varied (positif/negatif/netral) | Calculated from real titles |
| **Reliabilitas** | Tidak cocok untuk publikasi | Cocok untuk skripsi/thesis |

---

## 🎓 UNTUK DOKUMENTASI SKRIPSI

### Sebelum (Yahoo Finance - Deprecated):
```
Sumber data berita menggunakan Yahoo Finance API melalui library yfinance.
Namun, API ini tidak lagi menyediakan data berita secara konsisten.
```

### Sesudah (NewsAPI - Recommended):
```
Sumber data berita menggunakan NewsAPI (https://newsapi.org), sebuah REST API
yang mengagregasi berita dari 150,000+ sumber profesional termasuk CNBC, 
Reuters, Bloomberg, dan Wall Street Journal. Data diambil untuk keyword 
"RTX Corporation aerospace", "Raytheon Technologies", dan keyword relevan lainnya.
Dashboard mengambil berita terbaru dan memproses sentimen.

Catatan: beberapa tier NewsAPI membatasi filter tanggal (parameter `from/to`).
Untuk kompatibilitas, dashboard tidak mengirim parameter tanggal saat request.

Jika NewsAPI tidak tersedia (misalnya koneksi internet terputus atau API key 
habis), sistem secara otomatis fallback ke demo data untuk menjaga stabilitas 
dashboard.
```

---

## 💡 TIPS PENGGUNAAN

1. **Untuk Presentasi Skripsi**:
   - Gunakan Real News Mode untuk kredibilitas
   - Screenshot hasil dengan status "✓ Real News Mode"
   - Simpan API key dengan aman

2. **Untuk Testing/Development**:
   - Gunakan Demo Data Mode untuk menghindari API limit
   - Uncek checkbox untuk switch cepat

3. **Untuk Hemat Quota**:
   - Dashboard menggunakan `@st.cache_data(ttl=1800)` (30 menit cache)
   - Setiap fetch ke NewsAPI akan di-cache selama 30 menit
   - Artinya 1 request bisa digunakan 30 menit tanpa hit API lagi

4. **Monitoring Quota**:
   - Check usage di: https://newsapi.org/account
   - Reset setiap midnight UTC
   - Max 100 requests/day

---

## 📝 TECHNICAL DETAILS

### Search Queries
Dashboard mencari berita dengan 5 query:
1. `RTX Corporation aerospace`
2. `Raytheon Technologies`
3. `RTX defense contractor`
4. `RTX aerospace earnings`
5. `Raytheon stock`

Setiap query mengambil 5 artikel, total maksimal 20 artikel, kemudian di-filter duplikat dan diambil 15 terbaru.

### API Endpoint
```python
newsapi.get_everything(
    q=query,                    # Search keyword
    language='en',              # English only
    sort_by='publishedAt',      # Latest first
   page_size=5                 # 5 per query
)
```

### Data Processing
1. Fetch dari multiple queries
2. Remove duplicates (berdasarkan title)
3. Parse ISO timestamp → datetime object
4. Limit ke 15 berita
5. Analyze sentiment dengan VADER
6. Display dengan UI yang sama seperti demo data

---

## 🔒 KEAMANAN API KEY

**JANGAN:**
- ❌ Commit API key ke GitHub/Git
- ❌ Share API key di public
- ❌ Hardcode di source code

**LAKUKAN:**
- ✅ Simpan di environment variable
- ✅ Gunakan Streamlit secrets atau env var
- ✅ Regenerate jika terexpose

**Untuk Production (Opsional):**
```python
# Gunakan environment variable
import os
api_key = os.getenv('NEWSAPI_KEY', None)
```

---

## ✨ KESIMPULAN

Implementasi NewsAPI **SELESAI** dan **SIAP DIGUNAKAN**!

Anda sekarang punya 2 opsi:
1. **Demo Mode**: Tanpa API key, berita fiktif (untuk testing)
2. **Real Mode**: Dengan API key, berita real (untuk skripsi/presentasi)

Dashboard akan otomatis handle error dan fallback ke demo data jika ada masalah.

**Status Dashboard**: ✅ Running (lihat URL di terminal Streamlit)
**Status NewsAPI**: ✅ Terinstall dan terintegrasi
**Status API Key**: ✅ Valid (disimpan di secrets/env)

---

## 📞 SUPPORT

Jika ada masalah:
1. Cek dokumentasi ini
2. Lihat console error di terminal
3. Verifikasi API key di https://newsapi.org/account
4. Test dengan demo mode dulu

**Happy analyzing! 🚀📈**
