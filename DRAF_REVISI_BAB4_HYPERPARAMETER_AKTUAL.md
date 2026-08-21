# Draf Revisi Bab IV (Tanpa Mengubah SKRIPSI.docx)

Dokumen ini adalah draf siap-tempel untuk memperbarui Bab IV dengan hyperparameter aktual yang digunakan pada implementasi model.

Sumber verifikasi:
- Kode model: dashboard_app_advanced.py (blok XGBRegressor)
- Hasil evaluasi terbaru: MAPE_HASIL_20260115.csv

## A. Naskah Pengganti Subbab 4.3.1 Konfigurasi Hyperparameter

Model XGBoost pada implementasi akhir dilatih menggunakan konfigurasi hyperparameter aktual sebagai berikut.

**Tabel 4.4: Konfigurasi Hyperparameter XGBoost (Implementasi Akhir)**

| Parameter | Nilai | Fungsi |
|---|---:|---|
| n_estimators | 500 | Jumlah pohon keputusan dalam ensemble |
| max_depth | 7 | Kedalaman maksimum setiap pohon untuk menangkap interaksi non-linear yang lebih kompleks |
| learning_rate | 0.08 | Laju pembelajaran pada proses boosting |
| min_child_weight | 10 | Batas minimum bobot instance untuk membentuk child node |
| gamma | 0.0 | Ambang minimum penurunan loss untuk melakukan split |
| subsample | 0.8 | Proporsi sampel data untuk setiap tree |
| colsample_bytree | 0.8 | Proporsi fitur yang digunakan pada setiap tree |
| reg_alpha | 0.0 | Regularisasi L1 |
| reg_lambda | 1.0 | Regularisasi L2 |
| random_state | 42 | Seed untuk reprodusibilitas |
| objective | reg:squarederror | Fungsi objektif regresi |

### Justifikasi Teknis Konfigurasi Aktual

Konfigurasi implementasi akhir dipilih untuk menyeimbangkan kapasitas model dan stabilitas prediksi pada data historis panjang RTX yang memiliki dinamika rezim pasar beragam. Pertimbangan teknisnya adalah sebagai berikut:

1. Kedalaman model yang lebih tinggi (max_depth=7) digunakan untuk menangkap interaksi lintas-fitur yang lebih kompleks antar 43 indikator teknikal pada data multi-dekade.
2. Jumlah tree yang lebih besar (n_estimators=500) dikombinasikan dengan learning_rate=0.08 untuk meningkatkan kemampuan pembelajaran pola residual bertahap pada boosting.
3. Stochastic regularization tetap diterapkan melalui subsample=0.8 dan colsample_bytree=0.8, sehingga setiap tree tidak melihat seluruh data dan seluruh fitur secara bersamaan.
4. reg_lambda=1.0 dipertahankan sebagai regularisasi L2 untuk menjaga kestabilan bobot model.
5. random_state=42 digunakan agar hasil training dapat direproduksi secara konsisten pada konfigurasi yang sama.

Catatan metodologis:
- Konfigurasi ini adalah konfigurasi implementasi akhir pada aplikasi dashboard.
- Oleh karena itu, pelaporan hasil pada Bab IV diselaraskan dengan konfigurasi aktual tersebut agar konsisten antara kode, eksperimen, dan naskah.

## B. Naskah Pengganti Subbab 4.4.1 Hasil Evaluasi

Model dievaluasi pada testing set menggunakan konfigurasi hyperparameter implementasi akhir. Ringkasan metrik evaluasi ditunjukkan pada Tabel 4.5 berikut.

**Tabel 4.5: Hasil Evaluasi Model pada Testing Set (Implementasi Akhir)**

| Metrik | Nilai | Interpretasi |
|---|---:|---|
| MAPE | 1.2473% | Rata-rata galat absolut persentase sebesar 1.2473% |
| R² Score | 0.997210 | Model menjelaskan 99.7210% variasi data harga pada testing set |
| MAE | $1.00 | Rata-rata galat absolut sekitar 1 dolar |
| RMSE | $1.50 | Galat kuadrat rata-rata akar sebesar 1.50 dolar |
| Directional Accuracy | 48.42% | Akurasi prediksi arah naik/turun sebesar 48.42% |

### Interpretasi Ringkas

1. Nilai MAPE 1.2473% menunjukkan model memiliki galat prediksi rata-rata yang rendah dan tetap berada pada tingkat akurasi yang tinggi.
2. Nilai R² sebesar 0.997210 menunjukkan kesesuaian prediksi terhadap data aktual sangat kuat pada testing set.
3. MAE dan RMSE yang relatif kecil terhadap level harga RTX pada periode pengujian menunjukkan besaran kesalahan nominal yang terkontrol.
4. Directional Accuracy yang berada di sekitar 48-49% mengindikasikan bahwa model lebih kuat pada estimasi level harga dibanding klasifikasi arah harian.

## C. Catatan Transparansi Revisi (Tambahkan di akhir 4.4.1)

Untuk menjaga konsistensi antara naskah dan implementasi, nilai metrik pada Bab IV diperbarui berdasarkan eksekusi ulang model dengan konfigurasi hyperparameter aktual pada aplikasi. Dengan pembaruan ini, seluruh pelaporan hasil telah selaras dengan kode operasional.

## D. Lampiran Ringkas Perubahan Angka (Opsional dimasukkan)

| Komponen | Sebelum | Sesudah |
|---|---:|---:|
| n_estimators | 300 | 500 |
| max_depth | 4 | 7 |
| learning_rate | 0.05 | 0.08 |
| min_child_weight | 15 | 10 |
| gamma | 0.3 | 0.0 |
| reg_alpha | 0.5 | 0.0 |
| MAPE | 1.23% / 1.10% (variasi naskah lama) | 1.2473% |
| R² | 0.9972 / 0.9977 (variasi naskah lama) | 0.997210 |
| MAE | 0.99 / 0.88 (variasi naskah lama) | 1.00 |
| RMSE | 1.50 / 1.38 (variasi naskah lama) | 1.50 |
| Directional Accuracy | 48.4% / 52.74% (variasi naskah lama) | 48.42% |

## E. Catatan Teknis Penting untuk Sidang

1. Pelaporan menggunakan konfigurasi implementasi akhir agar tidak terjadi mismatch antara kode dan dokumen.
2. Tanggal freeze evaluasi: 2026-01-15 (data historis terakhir yang terbaca sampai 2026-01-14 karena mekanisme end-date pada data source).
3. Jumlah data evaluasi:
   - Total data: 16,053
   - Train size: 13,645
   - Test size: 2,408
   - Jumlah fitur: 43

