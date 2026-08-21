# ⚠️ LAPORAN PERBEDAAN KRITIKAL: HYPERPARAMETER THESIS vs CODE ACTUAL

**Status**: URGENT - Kesalahan Signifikan Ditemukan  
**Tanggal**: 26 April 2026  
**File-file Terkait**: 
- `BAB_IV_TEMPLATE_LENGKAP.md` (Dokumentasi Tesis)
- `dashboard_app_advanced.py` (Baris 479-497)
- `calculate_mape_20260115.py` (Script Perhitungan)

---

## 1. RINGKASAN EKSEKUTIF

**CRITICAL ISSUE**: Hyperparameter yang digunakan dalam kode aktual (`dashboard_app_advanced.py`) **TIDAK SESUAI** dengan dokumentasi di BAB IV thesis. Perbedaan ini berbahaya karena:

1. ✗ **Model kompleksitas meningkat drastis** (max_depth 4→7)
2. ✗ **Regularization penuh dihilangkan** (gamma dan reg_alpha = 0)
3. ✗ **Metrik performa MENURUN** (MAPE 1.10%→1.2473%, turun 13.4%)
4. ✗ **Dokumentasi thesis SALAH** atau **kode tidak mengikuti proposal**

---

## 2. PERBANDINGAN HYPERPARAMETER DETAIL

| Parameter | Dokumentasi BAB IV | Kode Aktual | Status | Implikasi |
|-----------|-------------------|------------|--------|-----------|
| **n_estimators** | 300 | 500 | ❌ Mismatch | +67% increase, overfit risk |
| **max_depth** | **4** | **7** | ❌ CRITICAL | **+75% deeper trees!! Overfit risk tinggi** |
| **learning_rate** | 0.05 | 0.08 | ❌ Mismatch | +60% aggressive learning |
| **min_child_weight** | 15 | 10 | ❌ Mismatch | -33% less restrictive split |
| **gamma** | 0.3 | **0.0** | ❌ CRITICAL | **Regularization HILANG 100%** |
| **reg_alpha** | 0.5 | **0.0** | ❌ CRITICAL | **L1 Regularization HILANG 100%** |
| **reg_lambda** | 1.0 | 1.0 | ✓ Match | Same |
| **subsample** | 0.8 | 0.8 | ✓ Match | Same |
| **colsample_bytree** | 0.8 | 0.8 | ✓ Match | Same |

### Parameter yang BERBEDA Signifikan:
```
1. max_depth: 4 → 7 (75% INCREASE - TREE DEPTH)
   Bahaya: Model bisa overfit, kompleksitas naik drastis
   
2. gamma: 0.3 → 0.0 (REGULARIZATION HILANG)
   Bahaya: Tidak ada minimum loss reduction constraint untuk split
   
3. reg_alpha: 0.5 → 0.0 (L1 REGULARIZATION HILANG)
   Bahaya: Model tidak didorong untuk feature selection
   
4. learning_rate: 0.05 → 0.08 (60% INCREASE)
   Bahaya: Training lebih agresif, kurang stabil
   
5. n_estimators: 300 → 500 (67% INCREASE)
   Bahaya: 200 trees tambahan dengan regularization yang lebih lemah
   
6. min_child_weight: 15 → 10 (33% DECREASE)
   Bahaya: Memungkinkan split pada node yang lebih kecil
```

---

## 3. PERBANDINGAN HASIL METRIK

### A. Metrik DOKUMENTASI (BAB IV Template)
```
Metrik                  Nilai        Source
─────────────────────────────────────────────────
MAPE                    1.10%        BAB_IV_TEMPLATE_LENGKAP.md
R² Score                0.9977       (Tabel 4.5)
MAE                     $0.88
RMSE                    $1.38
Directional Accuracy    52.74%
```

### B. Metrik AKTUAL (2026-01-15)
```
Metrik                  Nilai        Source
─────────────────────────────────────────────────
MAPE                    1.2473%      MAPE_HASIL_20260115.csv
R² Score                0.997210     (Perhitungan aktual)
MAE                     $1.00
RMSE                    $1.50
Directional Accuracy    48.42%
```

### C. PERBEDAAN (Delta)
```
Metrik                  Dokumentasi  Aktual      Delta           Severity
─────────────────────────────────────────────────────────────────────────
MAPE                    1.10%        1.2473%     ↑ +13.4% WORSE   🔴 CRITICAL
R² Score                0.9977       0.997210    ↓ -0.4% decrease  🟡 Minor
MAE                     $0.88        $1.00       ↑ +13.6% HIGHER   🔴 Sig
RMSE                    $1.38        $1.50       ↑ +8.7% HIGHER    🟡 Moderate
Directional Accuracy    52.74%       48.42%      ↓ -5.95% LOWER    🟡 Moderate
```

**INTERPRETASI**: Model aktual lebih buruk dari yang didokumentasikan!
- ❌ Metrik yang dipublikasikan di tesis: 1.10% MAPE
- ❌ Metrik aktual di kode: 1.2473% MAPE  
- ❌ Perbedaan: 0.1473% error tambahan = SIGNIFIKAN

---

## 4. ANALISIS PENYEBAB

### Teori 1: Model Overfit
Dengan max_depth=7 dan gamma=0.0 serta reg_alpha=0.0, model memiliki:
- **Minimal regularization** → bebas membuat node sebanyak mungkin
- **Deeper trees** → bisa mempelajari noise training data sebagai pola
- **Hasil**: Training MAPE rendah, testing MAPE naik

**Bukti**: Directional Accuracy turun dari 52.74%→48.42% (tidak bisa prediksi arah)

### Teori 2: Data Temporal Shift
- Dokumentasi menggunakan data hingga 15 Januari 2026 (atau berbeda)
- Kode perhitungan menggunakan data yang update-an
- Pasar bisa berubah secara temporal (regime change)

### Teori 3: Implementasi Berbeda
- Dokumentasi mungkin hasil dari eksperimen lama
- Kode sudah di-update dengan parameter berbeda (tanpa update dokumentasi)
- Comment "EXACT hyperparameters from thesis" adalah **misleading**

---

## 5. DAMPAK TERHADAP TESIS

### ❌ Kredibilitas Tesis Terancam:
```
1. Jika tesis dipublikasikan dengan MAPE 1.10% tapi kode aktual 1.2473%
   → Pembaca akan menemukan discrepancy saat reproduce experiment
   
2. Reviewer akan bertanya: "Kenapa hasil berbeda?"
   → Susah dijelaskan jika hyperparameter berbeda
   
3. Validasi ulang akan gagal match dokumentasi
   → Akan dianggap scientific misconduct
```

### ⚠️ Kemungkinan Masalah Akademis:
- Revisi major (rewrite seluruh BAB IV)
- Pertanyaan dalam sidang akhir
- Perlu re-submit hasil perhitungan
- Waktu penyelesaian tundur

---

## 6. SOLUSI YANG DISARANKAN

### Option A: UPDATE KODE KE HYPERPARAMETER TESIS (RECOMMENDED)
**Tujuan**: Sesuaikan kode dengan dokumentasi tesis

**Langkah**:
1. Update `dashboard_app_advanced.py` baris 479-497:
   ```python
   model = XGBRegressor(
       n_estimators=300,           # ← Ubah dari 500
       max_depth=4,                # ← Ubah dari 7 ← CRITICAL
       learning_rate=0.05,         # ← Ubah dari 0.08
       min_child_weight=15,        # ← Ubah dari 10
       gamma=0.3,                  # ← Ubah dari 0.0 ← CRITICAL
       subsample=0.8,
       colsample_bytree=0.8,
       reg_alpha=0.5,              # ← Ubah dari 0.0 ← CRITICAL
       reg_lambda=1.0,
       importance_type='gain',
       random_state=42,
       verbosity=0
   )
   ```

2. Jalankan ulang perhitungan MAPE
   - Harus mendapat MAPE ~1.10% ± 0.02%
   - Jika berbeda jauh, ada bug lain

3. Update dokumentasi semua file yang referensikan hasil

### Option B: UPDATE DOKUMENTASI TESIS
**Tujuan**: Update BAB IV dengan hyperparameter aktual

**Langkah**:
1. Update Tabel 4.4 di `BAB_IV_TEMPLATE_LENGKAP.md` dengan nilai aktual
2. Update Tabel 4.5 dengan metrik baru (1.2473% MAPE)
3. Revisi penjelasan tentang why max_depth=7 dipilih
4. Berikan justifikasi teknis untuk perubahan parameter
5. Update SKRIPSI.docx dengan konten baru

**Tantangan**: Upload ke tesis baru dengan metrik baru

### Option C: INVESTIGATE & RECONCILE
**Tujuan**: Pahami kenapa ada perbedaan, tentukan mana yang benar

**Langkah**:
1. Cari file history/backup
   - Apakah ada parameter tuning history?
   - Hasil eksperimen apa yang optimal?
   
2. Cek apakah dokumentasi berdasarkan eksperimen lama
   - Siapa yang menulis template?
   - Kapan eksperimen dilakukan?
   
3. Validasi: Run kedua konfigurasi sama dengan data IDENTICAL
   - Setup A: max_depth=4, gamma=0.3, reg_alpha=0.5 (template)
   - Setup B: max_depth=7, gamma=0.0, reg_alpha=0.0 (actual)
   - Bandingkan hasil yang sebenarnya

---

## 7. REKOMENDASI PRIORITAS

### 🔴 URGENT (Lakukan hari ini):
```
1. Tentukan: Hyperparameter mana yang SEHARUSNYA digunakan?
2. Jalankan test dengan kedua konfigurasi pada data identical
3. Buat keputusan: Update kode ATAU update tesis?
4. Dokumentasikan keputusan dengan alasan teknis
```

### 🟡 PENTING (Lakukan minggu ini):
```
1. Update semua file (code + tesis) dengan hasil final
2. Jalankan full validation suite
3. Update hasil di semua output files
4. Pastikan reproducibility
```

### 🟢 FOLLOW-UP (Setelahnya):
```
1. Implementasi version control untuk eksperimen
2. Buat testing framework untuk auto-validate metrik
3. Dokumentasi decision history untuk audit trail
```

---

## 8. CHECKLIST UNTUK PERBAIKAN

```
□ [DECIDE] Tentukan hyperparameter mana yang correct
   - Opsi: Ikuti template (max_depth=4) atau aktual (max_depth=7)?
   
□ [UPDATE CODE] Sesuaikan dashboard_app_advanced.py
   - Update baris 479-497 dengan hyperparameter final
   
□ [UPDATE CALC] Update calculate_mape_*.py script
   - Pastikan pakai hyperparameter final
   
□ [RUN TEST] Jalankan perhitungan MAPE ulang
   - Verifikasi metrik sesuai ekspektasi
   
□ [UPDATE DOC] Update BAB_IV_TEMPLATE_LENGKAP.md
   - Tabel 4.4 hyperparameter
   - Tabel 4.5 hasil metrik
   
□ [UPDATE SKRIPSI] Update SKRIPSI.docx
   - Masukkan BAB 4 konten final
   - Pastikan konsisten dengan template
   
□ [VALIDATE] Cek semua file untuk consistency
   - Code vs Documentation
   - Metrik vs Hasil
   
□ [COMMIT] Log perubahan dan dokumentasi
   - Alasan perubahan
   - Tanggal perubahan
   - Verifikasi hasil
```

---

## 9. KESIMPULAN

**Menemukan perbedaan CRITICAL antara:**
- ✗ Hyperparameter yang digunakan kode aktual (max_depth=7)
- ✗ Hyperparameter yang didokumentasikan tesis (max_depth=4)

**Ini menyebabkan:**
- ✗ Metrik lebih buruk (1.10% → 1.2473%)
- ✗ Model lebih kompleks dan riskier overfit
- ✗ Dokumentasi thesis TIDAK AKURAT

**Diperlukan:**
1. Keputusan: Mana hyperparameter yang correct?
2. Perbaikan: Update code OR dokumentasi?
3. Validasi: Jalankan test dengan parameter final
4. Publikasi: Update tesis dengan data konsisten

---

**Status Rekomendasi**: 🔴 URGENT - HARUS DIPERBAIKI SEBELUM SIDANG AKHIR

