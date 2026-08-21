# Rincian Revisi Skripsi BAB IV (Audit 30 April 2026)

Dokumen ini dibuat berdasarkan audit isi skripsi hasil ekstraksi di [docx_tools/SKRIPSI_EXTRACTED.txt](docx_tools/SKRIPSI_EXTRACTED.txt).

## 1) Ringkasan Masalah Utama

Ada ketidakkonsistenan angka pada BAB IV, terutama pada:
- jumlah data awal dan data setelah cleaning,
- tanggal akhir data,
- narasi analisis sampel 5 hari terakhir,
- penjelasan metrik berbasis nominal dolar.

Permintaan acuan Anda:
- data mentah: 16.054 (sampai 14 Januari 2026),
- data bersih: 15.053 (sampai 13 Januari 2026).

## 2) Temuan Wajib Diubah (Lokasi + Alasan)

1. Deskripsi data masih menyebut 15.846 dan sampai 15 Januari 2026
- Lokasi: [docx_tools/SKRIPSI_EXTRACTED.txt](docx_tools/SKRIPSI_EXTRACTED.txt#L753)
- Masalah: tidak sesuai acuan terbaru Anda.

2. Preprocessing masih menyebut 16.056 -> 15.846
- Lokasi: [docx_tools/SKRIPSI_EXTRACTED.txt](docx_tools/SKRIPSI_EXTRACTED.txt#L816)
- Masalah: angka sebelum/sesudah cleaning tidak sesuai acuan 16.054 -> 15.053.

3. Tabel 4.3 masih berisi angka lama
- Lokasi tabel: [docx_tools/SKRIPSI_EXTRACTED.txt](docx_tools/SKRIPSI_EXTRACTED.txt#L1399)
- Masalah: baris Data Mentah, Setelah Feature Engineering, Setelah Cleaning, dan Fitur yang Digunakan harus disesuaikan.

4. Narasi sampel 5 hari masih pakai periode sampai 15 Jan dan all-time high 201.92
- Lokasi: [docx_tools/SKRIPSI_EXTRACTED.txt](docx_tools/SKRIPSI_EXTRACTED.txt#L996)
- Masalah: jika data bersih berhenti di 13 Jan, narasi tidak boleh membahas 14-15 Jan.

5. Penjelasan "Pemulihan Akurasi Cepat (14-15 Januari)"
- Lokasi: [docx_tools/SKRIPSI_EXTRACTED.txt](docx_tools/SKRIPSI_EXTRACTED.txt#L1014)
- Masalah: tidak sinkron dengan cakupan data bersih sampai 13 Jan.

6. Isi tabel sampel 5 hari (Tabel 4.6) masih memuat 14 dan 15 Jan
- Lokasi data tabel: [docx_tools/SKRIPSI_EXTRACTED.txt](docx_tools/SKRIPSI_EXTRACTED.txt#L1429)
- Masalah: tanggal harus konsisten dengan batas data bersih.

## 3) Teks Revisi Siap Tempel (BAB IV)

### A. Revisi paragraf Deskripsi Data
Ganti paragraf di [docx_tools/SKRIPSI_EXTRACTED.txt](docx_tools/SKRIPSI_EXTRACTED.txt#L753) menjadi:

"Penelitian ini menggunakan data historis harga saham RTX Corporation yang diperoleh dari Yahoo Finance API. Data mentah yang berhasil dikumpulkan mencakup periode 2 April 1962 sampai 14 Januari 2026 sebanyak 16.054 observasi harian. Setelah proses preprocessing, pembentukan target, dan pembersihan data, jumlah observasi yang digunakan untuk pemodelan menjadi 15.053 baris, dengan tanggal efektif terakhir 13 Januari 2026." 

### B. Revisi bagian Preprocessing Data
Ganti kalimat di [docx_tools/SKRIPSI_EXTRACTED.txt](docx_tools/SKRIPSI_EXTRACTED.txt#L816) menjadi:

"Handling Missing Values dan Data Alignment: Data yang mengandung nilai hilang akibat rolling window, lag feature, serta baris yang tidak memenuhi syarat pembentukan target dihapus pada tahap cleaning. Jumlah data berkurang dari 16.054 observasi mentah menjadi 15.053 observasi siap model." 

### C. Revisi Tabel 4.3 (angka inti)
Ubah isi Tabel 4.3 (lokasi sekitar [docx_tools/SKRIPSI_EXTRACTED.txt](docx_tools/SKRIPSI_EXTRACTED.txt#L1399)) menjadi struktur berikut:

- Data Mentah | 16.054 | 6 | 0 | Data dari Yahoo Finance (s.d. 14 Jan 2026)
- Setelah Feature Engineering | 16.054 | 49 | Ada nilai kosong awal | Akibat rolling calculation
- Setelah Cleaning | 15.053 | 49 | 0 | Siap pembagian train-test
- Fitur yang Digunakan | 15.053 | 43 | 0 | Exclude target dan variabel dasar

Catatan: jika Anda ingin sangat presisi, isi kolom "Ada nilai kosong awal" dengan jumlah final hasil hitung ulang pipeline.

### D. Revisi pembagian dataset (85:15)
Jika total data model = 15.053, maka:
- Train = 12.795
- Test = 2.258

Saran kalimat revisi:
"Dataset dibagi menggunakan time-series split dengan rasio 85:15, yaitu 12.795 data latih dan 2.258 data uji." 

### E. Revisi narasi Tabel 4.6 (sample prediksi)
Ganti pembuka di [docx_tools/SKRIPSI_EXTRACTED.txt](docx_tools/SKRIPSI_EXTRACTED.txt#L996) menjadi:

"Tabel 4.6 menampilkan sampel prediksi pada 5 hari perdagangan terakhir dalam rentang data uji yang masih berada pada cakupan data bersih hingga 13 Januari 2026. Analisis ini digunakan untuk melihat perilaku error model pada periode akhir pengamatan." 

Ganti subbagian di [docx_tools/SKRIPSI_EXTRACTED.txt](docx_tools/SKRIPSI_EXTRACTED.txt#L1014) dari:
- "Pemulihan Akurasi yang Cepat (14-15 Januari)"

menjadi:
- "Stabilisasi Akurasi Menjelang Akhir Periode Uji"

## 4) Revisi Penjelasan Perhitungan Nominal Uang (Agar Tidak Salah Lagi)

Gunakan rumus baku berikut pada semua tabel/pernyataan di BAB IV:

1. Error dolar per baris:
- Error($) = Predicted Price - Actual Price

2. Persentase error per baris:
- Error(%) = (Error($) / Actual Price) x 100%

3. MAE:
- MAE = rata-rata dari |Error($)|

4. RMSE:
- RMSE = akar( rata-rata( Error($)^2 ) )

5. MAPE:
- MAPE = rata-rata( |(Actual - Predicted) / Actual| ) x 100%

Catatan penting akademik:
- Hindari kalimat spekulatif trading seperti "stop-loss ±3% posisi masih aman" karena itu adalah klaim strategi investasi, bukan interpretasi statistik murni.
- Ganti dengan kalimat netral, misalnya: "error pada periode volatilitas tinggi meningkat dibanding rata-rata keseluruhan, namun tetap berada dalam rentang yang dapat ditoleransi untuk studi prediksi harga harian." 

## 5) Daftar Cek Sebelum Finalisasi Skripsi

- Seluruh angka data konsisten: 16.054 (raw) dan 15.053 (clean).
- Seluruh tanggal konsisten: raw s.d. 14 Jan 2026, clean s.d. 13 Jan 2026.
- Tabel 4.3, narasi 4.1, dan narasi 4.2.1 sinkron.
- Tabel 4.6 tidak lagi memuat 14-15 Jan jika cakupan clean s.d. 13 Jan.
- Semua nominal dolar dan persentase error dihitung ulang dari file hasil terbaru.
- Narasi pembahasan tidak mengandung klaim investasi normatif.

## 6) Catatan Audit Tambahan

Di workspace saat audit, banyak file turunan masih membawa versi lama 15.846/16.056 dan contoh tanggal sampai 15 Jan. Jadi setelah revisi naskah utama, sebaiknya file pendukung lama tidak lagi dijadikan sumber copy-paste.
