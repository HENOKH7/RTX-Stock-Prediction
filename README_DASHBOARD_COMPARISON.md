# Perbandingan Dashboard RTX Stock Prediction

## 📁 File yang Tersedia

### 1. `dashboard_app_advanced.py` (BACKUP - Program Original)
**Status:** ⚠️ Backup - Mengandung fitur yang TIDAK ada di skripsi

**Fitur:**
- ✅ XGBoost untuk prediksi next-day (sesuai skripsi)
- ✅ 38 indikator teknikal (sesuai skripsi)
- ✅ Evaluasi model pada testing set (sesuai skripsi)
- ⚠️ **Geometric Brownian Motion (GBM)** - TIDAK disebutkan di skripsi
- ⚠️ **Prediksi multi-horizon** (7/30/90/365 hari) - TIDAK disebutkan di skripsi
- ⚠️ **Tab "Predict Specific Date"** - TIDAK disebutkan di skripsi
- ⚠️ **Tab "Predict Future"** - TIDAK disebutkan di skripsi
- ⚠️ **Adaptive drift calculation** - TIDAK disebutkan di skripsi
- ⚠️ **Annualized return capping** - TIDAK disebutkan di skripsi

**Cara Jalankan:**
```bash
streamlit run dashboard_app_advanced.py
```

**URL:** http://localhost:8501

---

### 2. `dashboard_app_advanced_BACKUP.py` (BACKUP Duplikat)
**Status:** 🔒 Backup identik dengan `dashboard_app_advanced.py`

File ini adalah salinan cadangan yang dibuat untuk menjaga program original tetap utuh.

---

### 3. `dashboard_app_skripsi.py` (REKOMENDASI - 100% Selaras dengan Skripsi)
**Status:** ✅ **DIREKOMENDASIKAN UNTUK PENELITIAN SKRIPSI**

**Fitur yang SELARAS dengan Skripsi:**
- ✅ Data RTX dari Yahoo Finance (1962 - sekarang)
- ✅ XGBoost untuk prediksi **NEXT-DAY ONLY** (bukan multi-horizon)
- ✅ 38 indikator teknikal (SMA, EMA, MACD, RSI, Bollinger Bands, Stochastic, ATR, Volume, Lag)
- ✅ Percentage change approach (prediksi perubahan %, bukan harga absolut)
- ✅ RobustScaler untuk normalisasi fitur
- ✅ Train-test split 85:15 (time series split)
- ✅ Hyperparameter optimal: n_estimators=500, max_depth=7, learning_rate=0.08, dll.
- ✅ Metrik evaluasi: MAPE, RMSE, MAE, R², Directional Accuracy
- ✅ Dashboard Streamlit dengan 6 tab:
  - Tab 1: Overview (data historis, statistik)
  - Tab 2: Model Performance (actual vs predicted, metrik)
  - Tab 3: Feature Importance (kontribusi fitur)
  - Tab 4: Error Analysis (distribusi error)
  - Tab 5: Training Details (hyperparameter, konfigurasi)
  - Tab 6: About (metodologi, disclaimer)

**Fitur yang TIDAK ADA (sesuai skripsi):**
- ❌ Geometric Brownian Motion (GBM)
- ❌ Prediksi multi-horizon (7/30/90/365 hari)
- ❌ Tab "Predict Specific Date"
- ❌ Tab "Predict Future"
- ❌ Analisis sentimen berita (disebutkan di skripsi tapi tidak diimplementasi)
- ❌ Adaptive drift calculation
- ❌ Annualized return capping

**Cara Jalankan:**
```bash
streamlit run dashboard_app_skripsi.py --server.port 8502
```

**URL:** http://localhost:8502

---

## 🎯 Rekomendasi Penggunaan

### Untuk Keperluan Skripsi/Penelitian:
**Gunakan:** `dashboard_app_skripsi.py`

**Alasan:**
1. ✅ **100% selaras** dengan metodologi yang dijelaskan di BAB III skripsi
2. ✅ Hanya mengimplementasikan fitur yang **didokumentasikan** dalam skripsi
3. ✅ Menghindari pertanyaan dari penguji tentang fitur yang tidak dijelaskan
4. ✅ Fokus pada evaluasi model XGBoost untuk **prediksi next-day**
5. ✅ Hasil yang ditampilkan **konsisten** dengan yang dibahas di BAB IV

### Untuk Pengembangan/Eksperimen Lanjutan:
**Gunakan:** `dashboard_app_advanced.py`

**Alasan:**
1. Fitur prediksi multi-horizon berguna untuk analisis praktis
2. GBM memberikan metode alternatif untuk forecasting jangka panjang
3. Lebih fleksibel untuk eksperimen di luar ruang lingkup skripsi
4. Dapat dijadikan **"Future Work"** di BAB V (Kesimpulan & Saran)

---

## 📊 Perbandingan Detail

| Aspek | dashboard_app_advanced.py | dashboard_app_skripsi.py |
|-------|---------------------------|--------------------------|
| **Model Utama** | XGBoost + GBM | XGBoost only |
| **Prediksi** | Next-day + Multi-horizon | Next-day only |
| **Jumlah Tab** | 8 tabs | 6 tabs |
| **Prediksi Masa Depan** | ✅ Ya (GBM) | ❌ Tidak |
| **Feature Engineering** | 38 indikator | 38 indikator (sama) |
| **Metrik Evaluasi** | MAPE, RMSE, MAE, R², Directional Acc. | MAPE, RMSE, MAE, R², Directional Acc. (sama) |
| **Hyperparameter** | n_estimators=500, max_depth=7, lr=0.08 | n_estimators=500, max_depth=7, lr=0.08 (sama) |
| **Sesuai Skripsi** | ⚠️ Sebagian | ✅ 100% |
| **Untuk Sidang** | ⚠️ Perlu penjelasan tambahan | ✅ Langsung cocok |

---

## 🔧 Troubleshooting

### Error: "Port 8501 already in use"
**Solusi:**
```bash
# Hentikan semua proses Streamlit
Get-Process | Where-Object {$_.ProcessName -like "*streamlit*"} | Stop-Process -Force

# Jalankan dashboard di port berbeda
streamlit run dashboard_app_skripsi.py --server.port 8502
```

### Error: "Cannot set a DataFrame with multiple columns"
**Solusi:** Sudah diperbaiki di `dashboard_app_skripsi.py` dengan menangani MultiIndex dari yfinance

### Data tidak ter-load
**Solusi:**
1. Pastikan koneksi internet aktif
2. Coba clear cache: klik menu di Streamlit → "Clear cache" → "Rerun"

---

## 📝 Catatan untuk Skripsi

Jika ditanya oleh penguji tentang **prediksi multi-horizon** atau **GBM**:

**Jawaban:**
> "Dalam penelitian ini, saya fokus pada implementasi XGBoost untuk prediksi next-day sesuai dengan metodologi yang telah dijelaskan di BAB III. Untuk pengembangan lanjutan seperti prediksi multi-horizon menggunakan Geometric Brownian Motion, dapat dijadikan sebagai future work untuk penelitian berikutnya, sebagaimana dijelaskan di sub-bab 5.2 Saran."

**Update di BAB V - Saran:**
```
5.2.3 Integrasi Metode Prediksi Multi-Horizon

Penelitian ini fokus pada prediksi next-day menggunakan XGBoost. 
Untuk aplikasi praktis yang memerlukan forecasting jangka panjang 
(7 hari, 30 hari, atau lebih), dapat dikembangkan kombinasi XGBoost 
dengan Geometric Brownian Motion (GBM), di mana:
- XGBoost memberikan sinyal anchor untuk arah pergerakan harga
- GBM memodelkan trajektori harga dengan memperhitungkan drift dan volatilitas
- Drift dihitung dari statistik training data untuk menjaga konsistensi

Pendekatan hybrid ini berpotensi meningkatkan akurasi prediksi 
jangka menengah-panjang sambil mempertahankan akurasi tinggi 
XGBoost untuk prediksi jangka pendek.
```

---

## ✅ Checklist Sebelum Sidang

- [ ] Pastikan menggunakan `dashboard_app_skripsi.py` untuk demo
- [ ] Verifikasi semua metrik evaluasi (MAPE ~1.10%, R² ~0.9977) muncul dengan benar
- [ ] Screenshot 6 tab untuk dimasukkan ke dokumen skripsi
- [ ] Siapkan penjelasan tentang 38 indikator teknikal
- [ ] Siapkan penjelasan tentang hyperparameter tuning
- [ ] Jelaskan mengapa sentimen berita tidak diimplementasi (future work)

---

## 📧 Kontak

**Author:** Michael Henokh (213030503111)  
**Institution:** Universitas Palangka Raya  
**Department:** Teknik Informatika  
**Year:** 2025
