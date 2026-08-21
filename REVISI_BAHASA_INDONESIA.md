# PANDUAN REVISI BAHASA INDONESIA - BAB IV

## Prinsip Revisi:
1. **Gunakan Bahasa Indonesia formal akademik**
2. **Istilah teknis tanpa padanan**: Italic (*machine learning*, *overfitting*, *feature importance*)
3. **Istilah teknis dengan padanan**: Gunakan Indonesia + italic Inggris dalam kurung pertama kali: "galat (*error*)"
4. **Hindari mixing Inggris-Indonesia**: "model tidak depend on" → "model tidak bergantung pada"

---

## GLOSSARY - Padanan Istilah yang Harus Digunakan:

### Istilah Umum:
- error → galat
- performance → kinerja
- accuracy → akurasi  
- training → pelatihan
- testing → pengujian
- validation → validasi
- prediction → prediksi
- baseline → acuan dasar / model pembanding
- benchmark → pembanding / acuan
- improvement → peningkatan / perbaikan
- approach → pendekatan
- method → metode
- technique → teknik
- strategy → strategi
- framework → kerangka kerja

### Istilah Statistik/ML:
- outlier → pencilan / data ekstrem
- noise → derau
- bias → bias (tetap italic)
- variance → varians / ragam
- overfitting → *overfitting* (italic, no translation)
- underfitting → *underfitting* (italic)
- generalization → generalisasi
- robustness → ketangguhan
- feature → fitur
- dataset → set data
- sample → sampel
- random → acak
- distribution → distribusi / sebaran

### Frasa yang Sering Salah:
❌ "model tidak depend on lucky seed"
✅ "model tidak bergantung pada nilai acak (*random seed*) yang kebetulan beruntung"

❌ "This is trade-off expected"
✅ "Ini merupakan pertukaran (*trade-off*) yang diharap kan"

❌ "hasil excellent"
✅ "hasil yang sangat baik"

❌ "model outperform baseline"
✅ "model mengungguli acuan dasar"

❌ "dapat di-integrate"
✅ "dapat diintegrasikan"

❌ "jika predict uptrend"  
✅ "jika memprediksi tren naik"

---

## CONTOH REVISI:

### BEFORE (Campur Inggris):
> "Model di-run multiple times dengan random_state berbeda → hasil konsisten (MAPE berkisar 1.05%-1.15%). Menunjukkan model tidak depend on lucky random seed."

### AFTER (Indonesia Formal):
> "Model dijalankan berkali-kali dengan nilai `random_state` yang berbeda → hasil konsisten (MAPE berkisar 1.05%-1.15%). Hal ini menunjukkan bahwa model tidak bergantung pada nilai acak (*random seed*) yang kebetulan beruntung."

---

### BEFORE:
> "XGBoost (1.10%) outperform semua baseline → validate superiority"

### AFTER:
> "XGBoost (1.10%) mengungguli semua model pembanding → memvalidasi keunggulannya"

---

### BEFORE:
> "Untuk trading application, kombinasi kedua informasi sangat valuable"

### AFTER:
> "Untuk aplikasi perdagangan (*trading*), kombinasi kedua informasi sangat bernilai"

---

## TEMPLATE KALIMAT AKADEMIK:

### Menyatakan Hasil:
❌ "Model achieved MAPE 1.10%"
✅ "Model mencapai MAPE sebesar 1.10%"
✅ "Penelitian ini menghasilkan MAPE 1.10%"

### Membandingkan:
❌ "Better than Jange 2022"
✅ "Lebih baik dari penelitian Jange (2022)"
✅ "Mengungguli hasil Jange (2022)"

### Menjelaskan:
❌ "This indicates that..."
✅ "Hal ini mengindikasikan bahwa..."
✅ "Temuan ini menunjukkan bahwa..."

### Menyimpulkan:
❌ "Therefore, model is superior"
✅ "Oleh karena itu, model ini unggul"
✅ "Dengan demikian, dapat disimpulkan bahwa model memiliki keunggulan"

---

## CHECKLIST REVISI SECTION 4.4-4.7:

### Section 4.4.1 (Metrik Evaluasi):
- [ ] Ganti "error" → "galat"
- [ ] Ganti "testing set" → "set pengujian"  
- [ ] Ganti "training set" → "set pelatihan"
- [ ] Ganti "overfitting" → "*overfitting*" (italic)
- [ ] Ganti "random guess" → "tebakan acak"
- [ ] Ganti "trade-off expected" → "pertukaran yang diharapkan"
- [ ] Ganti "practical purposes" → "tujuan praktis"
- [ ] Ganti "trading application" → "aplikasi perdagangan"

### Section 4.6 (Perbandingan):
- [ ] Ganti "improvement 72%" → "peningkatan 72%"
- [ ] Ganti "outperform" → "mengungguli"
- [ ] Ganti "baseline" → "model pembanding / acuan dasar"
- [ ] Ganti "superior" → "unggul"
- [ ] Ganti "approach" → "pendekatan"

### Section 4.7 (Pembahasan):
- [ ] Ganti semua kalimat Inggris penuh
- [ ] Ganti "trade-off" → "pertukaran" (italic pertama kali)
- [ ] Ganti "limitation" → "keterbatasan"
- [ ] Ganti "advantage" → "keunggulan"
- [ ] Revisi semua contoh informal

---

## CATATAN PENTING:

**Istilah yang TETAP BAHASA INGGRIS** (karena umum digunakan):
- XGBoost, LSTM, CNN (nama algoritma)
- MAPE, RMSE, MAE, R² (nama metrik - dijelaskan kepanjangan Indonesia sekali)
- Python, Pandas, NumPy (nama software/library)
- Yahoo Finance API (nama layanan)

**Istilah yang HARUS DIITALIC** (tidak ada padanan):
- *machine learning*
- *deep learning*
- *overfitting* / *underfitting*
- *feature engineering*
- *hyperparameter tuning*
- *grid search*
- *cross-validation*
- *ensemble learning*
- *time series*
- *random forest*
- *gradient boosting*

**Format Angka/Persen:**
✅ "1.10%" atau "1,10%" (pilih satu, konsisten)
✅ "$1.38" atau "$1,38"
✅ "0.9977" atau "0,9977"

(Pilihan: Gunakan **titik** untuk desimal sesuai standar internasional, karena nilai dalam formula matematika juga pakai titik)

