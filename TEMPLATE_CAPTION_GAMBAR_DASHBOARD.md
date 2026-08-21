# TEMPLATE CAPTION GAMBAR DASHBOARD
# Untuk Skripsi BAB IV - Implementasi Dashboard

---

## 📸 GAMBAR 4.7: Tampilan Utama Dashboard Aplikasi

### Instruksi Screenshot:
- **Tab yang aktif:** Future Predictions
- **Sidebar:** Terbuka, menampilkan controls (date picker, horizon slider)
- **Main area:** Grafik prediksi 7 hari dengan confidence interval
- **Metrics cards:** Visible di bagian atas (Current Price, Predicted Range, Confidence Level)
- **Resolusi:** Minimal 1920x1080, fullscreen
- **Zoom level:** 100% (pastikan semua elemen terbaca)

### Caption Detail:

**Gambar 4.7: Antarmuka Utama Dashboard Aplikasi Prediksi Harga Saham RTX**

Dashboard menampilkan prediksi harga saham RTX Corporation untuk 7 hari ke depan dengan visualisasi interaktif menggunakan framework Streamlit. Area utama menampilkan grafik prediksi yang menunjukkan: (1) **data historis** (garis biru solid) dari periode training yang dipilih pengguna, (2) **prediksi harga** (garis merah putus-putus) untuk horizon waktu yang ditentukan, dan (3) **confidence interval** (area biru muda transparan) yang merepresentasikan tingkat kepercayaan prediksi berdasarkan historical volatility dan model uncertainty. 

Sidebar kiri menyediakan kontrol interaktif yang memungkinkan pengguna untuk: mengatur rentang data training (minimum 3 bulan hingga maksimum 14 tahun), memilih tanggal target prediksi melalui date picker, dan menentukan jumlah hari prediksi (1-30 hari) menggunakan slider. Bagian atas dashboard menampilkan **metrics cards** yang menyajikan informasi penting: harga penutupan terkini (Current Price), rentang prediksi minimum-maksimum (Predicted Range), dan tingkat kepercayaan model (Confidence Level) dalam bentuk persentase.

Dashboard diimplementasikan dengan desain **futuristic dark theme** menggunakan gradient warna ungu-biru (color scheme: #667eea - #764ba2) dengan efek glassmorphism dan neon glow yang memberikan tampilan modern dan professional. Grafik menggunakan Plotly yang memungkinkan interaktivitas penuh seperti zoom, pan, hover tooltip untuk melihat nilai spesifik, dan toggle legend untuk menampilkan/menyembunyikan elemen grafik tertentu.

---

## 📸 GAMBAR 4.8: Tab Technical Analysis - Indikator Teknikal

### Instruksi Screenshot:
- **Tab yang aktif:** Technical Analysis
- **Panel yang visible:** Moving Averages, RSI, MACD, Bollinger Bands
- **Timeframe:** 6 bulan data historis (untuk clarity)
- **Annotations:** Pastikan label indikator terbaca jelas

### Caption Detail:

**Gambar 4.8: Visualisasi Indikator Teknikal Komprehensif pada Dashboard**

Tab Technical Analysis menampilkan 38 indikator teknikal yang digunakan sebagai features dalam model prediksi, divisualisasikan dalam format multi-panel yang terorganisir. Panel utama (atas) menunjukkan **Price Chart with Moving Averages**, yang memplot harga penutupan (candlestick) bersama dengan Simple Moving Average (SMA) untuk periode 5, 10, 20, dan 50 hari, serta Exponential Moving Average (EMA) dengan periode yang sama. Crossover antara SMA jangka pendek dan jangka panjang (misalnya SMA 5 memotong SMA 50) memberikan sinyal trend reversal yang penting untuk analisis.

Panel kedua menampilkan **Relative Strength Index (RSI)** dengan threshold overbought (>70, garis merah putus-putus) dan oversold (<30, garis hijau putus-putus). RSI mengukur momentum harga dalam skala 0-100, di mana nilai di atas 70 mengindikasikan kondisi overbought (potensi koreksi turun) dan nilai di bawah 30 mengindikasikan kondisi oversold (potensi rebound naik).

Panel ketiga visualisasi **MACD (Moving Average Convergence Divergence)** yang terdiri dari: MACD line (biru), Signal line (oranye), dan MACD Histogram (bar hijau/merah). Perpotongan antara MACD line dan Signal line menghasilkan sinyal bullish (cross upward) atau bearish (cross downward).

Panel keempat menampilkan **Bollinger Bands** dengan upper band (garis merah), middle band/SMA 20 (garis kuning), dan lower band (garis hijau), disertai shaded region yang menunjukkan volatility range. Ketika harga menyentuh upper band, saham dianggap overbought; ketika menyentuh lower band, dianggap oversold.

Setiap indikator dapat di-toggle on/off menggunakan checkboxes di sidebar untuk fokus pada analisis spesifik. Dashboard juga menampilkan **Volume Analysis** dan **Volatility Measures** (ATR, historical volatility) di panel tambahan yang dapat di-scroll.

---

## 📸 GAMBAR 4.9: Tab Model Performance - Evaluasi Metrics

### Instruksi Screenshot:
- **Tab yang aktif:** Model Performance
- **Metrics cards:** Semua visible (MAPE, R², MAE, RMSE, Directional Accuracy)
- **Grafik:** Actual vs Predicted (scatter plot dan line plot)
- **Error distribution:** Histogram dengan normal curve overlay

### Caption Detail:

**Gambar 4.9: Evaluasi Performa Model pada Testing Set**

Tab Model Performance menyajikan evaluasi komprehensif dari model XGBoost yang telah dilatih. Bagian atas menampilkan **5 metrics cards** utama dengan color-coded indicators:

1. **MAPE (Mean Absolute Percentage Error):** 0.94% dengan badge hijau "Excellent", menunjukkan rata-rata error prediksi kurang dari 1% dari harga aktual
2. **R² Score (Coefficient of Determination):** 0.9977 dengan badge hijau "Outstanding", mengindikasikan bahwa model menjelaskan 99.77% variance dalam data harga saham
3. **MAE (Mean Absolute Error):** $1.23 dengan interpretasi "Average error per prediction"
4. **RMSE (Root Mean Squared Error):** $1.67, memberikan penalty lebih besar pada error besar
5. **Directional Accuracy:** 72.4% dengan badge biru "Good", menunjukkan model memprediksi arah pergerakan harga (naik/turun) dengan benar pada 72.4% kasus

Panel visualisasi menampilkan **Actual vs Predicted Prices Plot** yang memplot harga aktual (garis biru solid) dan prediksi model (garis merah putus-putus) pada testing set (15% dari total data). Kedekatan kedua garis menunjukkan akurasi prediksi yang sangat tinggi. Di samping line plot, terdapat **scatter plot** dengan ideal fit line (garis diagonal hitam) di mana titik-titik yang berdekatan dengan garis diagonal mengindikasikan prediksi akurat.

Panel bawah menampilkan **Residuals Plot** (error = actual - predicted) yang menunjukkan distribusi error secara temporal, dan **Error Distribution Histogram** dengan overlay kurva normal (statistical annotations: mean, std, skewness, kurtosis). Histogram yang terpusat di sekitar 0 dengan distribusi simetris mengindikasikan bahwa error tidak memiliki systematic bias.

Dashboard juga menyediakan **Feature Importance Chart** (horizontal bar chart) yang menunjukkan top 20 features berdasarkan Gain score dari XGBoost, membantu interpretasi faktor-faktor yang paling berpengaruh dalam prediksi.

---

## 📸 GAMBAR 4.10: Demonstrasi Prediksi Spesifik Tanggal

### Instruksi Screenshot:
- **Sidebar:** Date picker dengan tanggal spesifik yang dipilih (contoh: 7 hari dari sekarang)
- **Button:** "🔮 Predict Future Price" sudah diklik
- **Result box:** Menampilkan prediction result dengan confidence interval
- **Visual indicator:** Color-coded prediction (hijau untuk prediksi naik, merah untuk turun)

### Caption Detail:

**Gambar 4.10: Demonstrasi Prediksi Harga untuk Tanggal Spesifik**

Fitur prediksi tanggal spesifik memungkinkan pengguna untuk mendapatkan estimasi harga saham RTX untuk tanggal tertentu di masa depan (maksimum 30 hari dari tanggal terakhir data historis). Pada contoh ini, pengguna memilih tanggal **7 Februari 2026** melalui date picker di sidebar, kemudian mengklik tombol "🔮 Predict Future Price".

Dashboard melakukan **multi-step prediction** secara iteratif: model memprediksi hari H+1 menggunakan data sampai hari H, kemudian hasil prediksi H+1 digunakan sebagai input untuk prediksi H+2, dan seterusnya hingga mencapai tanggal target. Untuk setiap step, model menghitung uncertainty yang terakumulasi seiring horizon waktu yang lebih jauh.

**Result box** (dengan border gradient dan glow effect) menampilkan:
- **Current Price:** Harga penutupan terakhir yang tersedia (contoh: $127.45)
- **Target Date:** Tanggal yang diminta pengguna (7 Feb 2026)
- **Predicted Price:** Estimasi harga (contoh: $130.82 ± $2.15)
- **Confidence Interval:** Range prediksi dengan confidence level 95% ($128.67 - $132.97)
- **Expected Change:** Perubahan absolut ($+3.37) dan persentase (+2.64%) dengan color indicator hijau (bullish)
- **Days Predicted:** Jumlah hari dari data terakhir (7 hari)
- **Prediction Path:** Mini-chart menunjukkan trajectory prediksi dari hari ini hingga tanggal target

Sistem juga memberikan **trading recommendation** berdasarkan prediction:
- ✅ **BUY Signal:** Jika predicted change > +2% dengan confidence > 70%
- ⚠️ **HOLD Signal:** Jika predicted change antara -2% hingga +2%
- ❌ **SELL Signal:** Jika predicted change < -2% dengan confidence > 70%

Rekomendasi dilengkapi dengan **risk assessment** (Low/Medium/High) berdasarkan volatility historis dan width dari confidence interval.

---

## 📸 GAMBAR 4.11: Sidebar Controls dan Settings

### Instruksi Screenshot:
- **Sidebar:** Fully expanded
- **Sections visible:** Training Range, Prediction Settings, Model Parameters
- **Sliders:** Dalam posisi custom (bukan default)
- **Expandable sections:** Beberapa dibuka untuk menunjukkan advanced settings

### Caption Detail:

**Gambar 4.11: Kontrol Interaktif dan Pengaturan Model di Sidebar**

Sidebar dashboard menyediakan kontrol komprehensif yang memungkinkan pengguna untuk mengkustomisasi berbagai aspek prediksi tanpa perlu coding. Kontrol dikelompokkan dalam beberapa section yang dapat di-expand/collapse:

**1. Training Data Range (Rentang Data Pelatihan):**
- **Start Date Slider:** Memungkinkan pengguna memilih tanggal mulai data training dari rentang 3 bulan hingga 14 tahun ke belakang. Default: 5 tahun
- **Data Summary:** Menampilkan jumlah hari trading yang akan digunakan dan rentang tanggal (contoh: "3,524 hari trading | 3 Jan 2012 - 29 Jan 2026")
- **Warning indicators:** Jika data kurang dari 6 bulan, muncul peringatan bahwa model mungkin kurang akurat

**2. Prediction Settings (Pengaturan Prediksi):**
- **Target Date Picker:** Calendar widget untuk memilih tanggal spesifik yang ingin diprediksi (validasi: maksimum 30 hari dari data terakhir)
- **Prediction Horizon Slider:** Range 1-30 hari untuk future predictions. Menampilkan warning jika horizon > 14 hari karena uncertainty meningkat
- **Confidence Level:** Dropdown untuk memilih confidence interval (90%, 95%, 99%)

**3. Model Parameters (Advanced Settings - Collapsible):**
- **Feature Selection:** Checkboxes untuk enable/disable feature groups (Price Features, Moving Averages, Momentum Indicators, Volume Features, Technical Indicators)
- **Model Type:** Dropdown untuk memilih antara XGBoost (default), Random Forest, atau LSTM (jika tersedia)
- **Retrain Model:** Button untuk retrain model dengan data terbaru atau settings baru

**4. Visualization Settings:**
- **Chart Theme:** Toggle antara dark theme dan light theme
- **Show Confidence Interval:** Toggle untuk menampilkan/menyembunyikan shaded confidence region
- **Technical Indicators Selection:** Multi-select untuk memilih indikator mana yang ditampilkan di Technical Analysis tab

**5. Export & Documentation:**
- **Download Predictions (CSV):** Button untuk export prediction results
- **Download Model Report (PDF):** Generate comprehensive report berisi metrics, feature importance, dan predictions
- **Screenshot Tool:** Built-in button untuk capture dashboard state

Setiap perubahan pada sidebar controls secara otomatis men-trigger re-computation dan update visualisasi tanpa perlu reload halaman (reactive programming pattern dari Streamlit).

---

## 📸 GAMBAR 4.12: Responsive Design & Mobile View (Optional)

### Instruksi Screenshot:
- **Browser:** Resize window ke mobile width (375px)
- **Layout:** Menunjukkan bagaimana sidebar collapse dan charts re-arrange

### Caption Detail:

**Gambar 4.12: Desain Responsif Dashboard pada Perangkat Mobile**

Dashboard diimplementasikan dengan **responsive design** yang memastikan usability optimal pada berbagai ukuran layar. Pada tampilan mobile (lebar layar < 768px), terjadi adaptasi layout berikut:

1. **Sidebar collapse otomatis** menjadi hamburger menu di kanan atas untuk menghemat ruang layar
2. **Metrics cards** re-arrange dari horizontal grid (desktop: 5 cards per row) menjadi vertical stack (mobile: 1 card per row)
3. **Grafik Plotly** adjust width ke 100% container dengan height yang diperkecil (450px → 350px)
4. **Font sizes** dan **padding** disesuaikan untuk readability optimal
5. **Touch-friendly controls:** Slider dan button diperbesar untuk akurasi touch interaction

Meskipun dashboard optimal untuk desktop use (recommended: minimal 1366x768), implementasi responsive design memastikan bahwa investor dapat monitoring prediksi on-the-go melalui smartphone atau tablet.

---

## 📸 GAMBAR 4.13: Error Handling & User Feedback

### Instruksi Screenshot:
- **Skenario:** Trigger error (misal: pilih date range yang terlalu pendek)
- **Error message:** Visible dengan styling yang jelas
- **Validation:** Input validation messages

### Caption Detail:

**Gambar 4.13: Implementasi Error Handling dan User Guidance**

Dashboard dilengkapi dengan **comprehensive error handling** dan **user feedback system** untuk meningkatkan user experience dan mencegah misuse:

**1. Input Validation:**
- **Date Range Validation:** Jika pengguna memilih training range < 3 bulan, muncul warning box berwarna merah dengan icon ❌ dan pesan: "⚠️ Data tidak cukup: Minimum 3 bulan data historis required. Current selection: XX hari"
- **Future Date Limit:** Jika target date > 30 hari dari data terakhir, muncul error: "🚫 Prediksi terlalu jauh: Maksimum 30 hari untuk maintaining accuracy"
- **Data Availability Check:** Jika tanggal dipilih adalah weekend/holiday (tidak ada trading), sistem auto-adjust ke trading day terdekat dengan info notification

**2. Loading States:**
- **Progress Indicators:** Ketika model sedang training atau predicting, muncul animated spinner dengan text "🔄 Training model... Please wait" atau "🔮 Generating predictions..."
- **Progress Bar:** Untuk long-running operations (contoh: retrain dengan 14 tahun data), muncul progress bar dengan estimasi waktu tersisa

**3. Success Feedback:**
- **Checkmark Animations:** Ketika prediksi berhasil, muncul ✅ dengan smooth fade-in animation
- **Highlight Effects:** Prediction result box mendapat temporary glow effect (2 detik) untuk menarik perhatian

**4. Warning & Info Messages:**
- **Accuracy Warnings:** Jika prediction horizon > 7 hari, muncul warning: "⚠️ Note: Prediction accuracy decreases for longer horizons. Current MAPE may increase from 0.94% to ~2-3%"
- **Market Hours Info:** Jika user akses diluar market hours (pre 09:30 atau post 16:00 EST), muncul info: "ℹ️ Market is currently closed. Predictions based on last closing price"

**5. Tooltips & Help Text:**
- Setiap control dilengkapi dengan **tooltip** (❓ icon) yang menjelaskan fungsi dan best practices
- **Contextual help:** Link ke documentation atau contoh use case

Error handling ini memastikan bahwa dashboard robust dan user-friendly, bahkan untuk pengguna yang tidak familiar dengan machine learning atau technical analysis.

---

## 📋 CHECKLIST UNTUK PENGAMBILAN SCREENSHOT

Sebelum screenshot, pastikan:

- [ ] Dashboard running di fullscreen mode (F11)
- [ ] Browser zoom = 100%
- [ ] Dark theme active (sesuai design)
- [ ] Tidak ada browser UI visible (address bar hidden via F11)
- [ ] Data terbaru sudah ter-load
- [ ] Sample predictions sudah di-generate (untuk tab Future Predictions)
- [ ] Semua charts fully rendered (tidak ada "loading..." state)
- [ ] Metrics cards menampilkan nilai yang reasonable
- [ ] Font anti-aliasing optimal (ClearType enabled di Windows)
- [ ] Screenshot dalam format PNG (bukan JPG) untuk quality
- [ ] Resolution minimal 1920x1080
- [ ] Crop ke content area (tidak termasuk Windows taskbar)

---

## 🎨 FORMAT CAPTION UNTUK WORD DOCUMENT

Ketika memasukkan ke dokumen Word:

1. **Insert gambar** di posisi yang tepat setelah paragraf yang mereferensikan gambar
2. **Format gambar:**
   - Width: 6.5 inches (fit page margins)
   - Alignment: Center
   - Wrap text: Top and Bottom
   - Add border: 0.5pt, Abu-abu gelap
3. **Tambahkan caption:**
   - Position: Below image
   - Font: Times New Roman, 11pt, Bold untuk "Gambar X.X:", Regular untuk deskripsi
   - Alignment: Justify
   - Spacing: 6pt before, 12pt after
4. **Cross-reference:**
   - Pastikan gambar dapat di-reference di paragraf sebelumnya
   - Format: "...seperti yang ditunjukkan pada Gambar 4.7..."

---

## 💡 TIPS TAMBAHAN

### Untuk Gambar yang Lebih Informatif:

1. **Annotate screenshots** dengan arrow atau callout boxes untuk highlight key elements (gunakan tool seperti Snagit atau Greenshot)
2. **Composite images:** Untuk memperlihatkan multiple states (contoh: before/after), gabungkan beberapa screenshot dalam 1 figure dengan panel labels (a), (b), (c)
3. **Add zoom insets:** Untuk detail kecil yang penting (contoh: zoom ke metrics card), tambahkan inset box di corner gambar
4. **Consistent styling:** Pastikan semua screenshot menggunakan theme dan color scheme yang sama

### Alternatif Jika Screenshot Tidak Jelas:

Jika beberapa detail tidak terlihat jelas di screenshot (contoh: nilai di tooltip, small text), pertimbangkan untuk:
- Tambahkan **table summary** di caption yang list nilai-nilai penting
- Buat **diagram terpisah** yang menjelaskan arsitektur atau workflow
- Gunakan **figure dengan multiple panels** untuk show different zoom levels

---

**File ini dibuat:** 29 Januari 2026  
**Untuk:** Skripsi BAB IV - Implementasi Dashboard  
**Dashboard:** dashboard_app_advanced.py  
**Total Screenshots Recommended:** 6-7 gambar utama

