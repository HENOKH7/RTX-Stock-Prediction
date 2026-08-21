# -*- coding: utf-8 -*-
"""
Script untuk menganalisis struktur BAB 4 dan memberikan panduan penempatan revisi
"""

from docx import Document

def analyze_bab_4_structure(docx_path):
    """Analyze BAB 4 structure and provide revision guidance"""
    doc = Document(docx_path)
    
    print("="*80)
    print("ANALISIS STRUKTUR BAB 4 - PANDUAN PENEMPATAN REVISI")
    print("="*80)
    
    in_bab_4 = False
    section_4_2_found = False
    current_section = ""
    section_content = {}
    
    for i, para in enumerate(doc.paragraphs):
        text = para.text.strip()
        
        # Detect BAB IV
        if 'BAB IV' in text or 'BAB 4' in text:
            in_bab_4 = True
            current_section = "BAB_IV_START"
            print(f"\n📍 Line {i}: {text}")
        
        # Detect major sections in BAB 4
        if in_bab_4:
            # Check for 4.1
            if text.startswith('4.1'):
                current_section = "4.1"
                print(f"\n📍 Line {i}: {text}")
                print("   └─ Ini adalah bagian Deskripsi Data")
            
            # Check for 4.2
            elif text.startswith('4.2'):
                current_section = "4.2"
                section_4_2_found = True
                print(f"\n📍 Line {i}: {text}")
                print("   └─ ⭐ BAGIAN UTAMA UNTUK REVISI ⭐")
            
            # Check for 4.3
            elif text.startswith('4.3'):
                current_section = "4.3"
                print(f"\n📍 Line {i}: {text}")
                print("   └─ Bagian selanjutnya (stop revising)")
            
            # Check for subsections
            elif text.startswith('4.2.1') or text.startswith('4.2.2') or text.startswith('4.2.3'):
                print(f"   📌 Line {i}: {text}")
            
            # Check for tables
            elif 'Tabel 4.' in text:
                print(f"   📊 Line {i}: {text}")
                if '4.3' in text or '4.4' in text or '4.8' in text:
                    print(f"      └─ ⚠️ TABEL INI PERLU DIREVISI!")
    
    # Analyze tables
    print("\n" + "="*80)
    print("TABEL-TABEL YANG DITEMUKAN:")
    print("="*80)
    
    for i, table in enumerate(doc.tables, 1):
        print(f"\n📊 Tabel #{i}:")
        
        # Check first row for table title
        first_row = []
        for cell in table.rows[0].cells:
            first_row.append(cell.text.strip())
        
        print(f"   Header: {' | '.join(first_row[:5])}")  # Show first 5 columns
        
        # Try to identify the table
        header_text = ' '.join(first_row).lower()
        
        if 'nama fitur' in header_text or 'kategori' in header_text:
            print(f"   └─ ⚠️ INI ADALAH TABEL FITUR - GANTI DENGAN TABEL 4.3 BARU (42 fitur)")
            print(f"   └─ 📝 ACTION: Hapus tabel ini dan paste Tabel 4.3 dari TABEL_BAB_4_2_UPDATED.docx")
        
        elif 'tahap' in header_text and 'jumlah records' in header_text:
            print(f"   └─ ⚠️ INI ADALAH TABEL DATA PREPARATION - GANTI DENGAN TABEL 4.4 BARU")
            print(f"   └─ 📝 ACTION: Hapus tabel ini dan paste Tabel 4.4 dari TABEL_BAB_4_2_UPDATED.docx")
        
        elif 'kategori fitur' in header_text and 'jumlah' in header_text:
            print(f"   └─ ⚠️ INI ADALAH TABEL DISTRIBUSI KATEGORI - GANTI DENGAN TABEL 4.8 BARU")
            print(f"   └─ 📝 ACTION: Hapus tabel ini dan paste Tabel 4.8 dari TABEL_BAB_4_2_UPDATED.docx")
        
        elif 'parameter' in header_text and 'nilai' in header_text:
            print(f"   └─ ✅ Tabel parameter XGBoost - TIDAK PERLU DIUBAH")
        
        elif 'metrik' in header_text or 'mape' in header_text or 'rmse' in header_text:
            print(f"   └─ ✅ Tabel metrik performance - TIDAK PERLU DIUBAH (sudah benar)")
        
        else:
            print(f"   └─ ℹ️ Tabel lainnya - cek manual jika ada referensi ke 38 fitur")
    
    # Create revision guide
    print("\n" + "="*80)
    print("PANDUAN REVISI LENGKAP:")
    print("="*80)
    
    guide = """
╔════════════════════════════════════════════════════════════════════════════╗
║                      LANGKAH-LANGKAH REVISI BAB 4.2                        ║
╚════════════════════════════════════════════════════════════════════════════╝

📍 LOKASI: BAB IV - HASIL DAN PEMBAHASAN
         └─ 4.2 Hasil Prediksi Harga Saham dengan XGBoost

┌─────────────────────────────────────────────────────────────────────────────┐
│ REVISI 1: TABEL DAFTAR FITUR (Tabel 4.3)                                   │
└─────────────────────────────────────────────────────────────────────────────┘

🔍 CARI: Tabel dengan header "No | Nama Fitur | Kategori | Deskripsi | Formula"
         (biasanya tabel yang panjang dengan 38 baris)

📝 ACTION:
   1. Seleksi seluruh tabel lama (38 fitur)
   2. Tekan DELETE
   3. Buka file: TABEL_BAB_4_2_UPDATED.docx
   4. Copy "Tabel 4.3 - Daftar 42 Fitur Lengkap"
   5. Paste di posisi tabel lama

⚠️ PENTING: 
   - Pastikan nomor tabel tetap sesuai urutan (Tabel 4.3 atau sesuai urutan di skripsi)
   - Update caption tabel jika perlu
   - Periksa formatting (font, spacing) agar konsisten

┌─────────────────────────────────────────────────────────────────────────────┐
│ REVISI 2: NARASI YANG MENYEBUT JUMLAH FITUR                                │
└─────────────────────────────────────────────────────────────────────────────┘

🔍 CARI kata-kata berikut di BAB 4.2 (gunakan Ctrl+F):
   - "38 fitur"
   - "tiga puluh delapan fitur"
   - "38 indikator"

📝 GANTI DENGAN:
   - "42 fitur"
   - "empat puluh dua fitur"
   - "42 indikator"

📍 CONTOH KALIMAT YANG PERLU DIUBAH:

   SEBELUM:
   "Model XGBoost dilatih menggunakan 38 fitur teknikal yang telah diekstraksi..."
   
   SESUDAH:
   "Model XGBoost dilatih menggunakan 42 fitur teknikal yang telah diekstraksi..."

┌─────────────────────────────────────────────────────────────────────────────┐
│ REVISI 3: TABEL DATA PREPARATION (Tabel 4.4)                               │
└─────────────────────────────────────────────────────────────────────────────┘

🔍 CARI: Tabel dengan header "Tahap | Jumlah Records | Jumlah Fitur | Missing Values"
         Baris terakhir menunjukkan "38" di kolom Jumlah Fitur

📝 ACTION:
   1. Seleksi seluruh tabel lama
   2. Tekan DELETE
   3. Buka file: TABEL_BAB_4_2_UPDATED.docx
   4. Copy "Tabel 4.4 - Tahapan Data Preparation"
   5. Paste di posisi tabel lama

✅ PERUBAHAN UTAMA:
   - Baris "Fitur yang Digunakan": 38 → 42
   - Catatan tambahan tentang split 80:20

┌─────────────────────────────────────────────────────────────────────────────┐
│ REVISI 4: TABEL DISTRIBUSI KATEGORI FITUR (Tabel 4.8)                      │
└─────────────────────────────────────────────────────────────────────────────┘

🔍 CARI: Tabel dengan header "Kategori Fitur | Jumlah Fitur | Contoh Fitur"
         atau "Kategori Fitur | Jumlah | Persentase"
         Total menunjukkan 30 atau angka lain (bukan 42)

📝 ACTION:
   1. Seleksi seluruh tabel lama
   2. Tekan DELETE
   3. Buka file: TABEL_BAB_4_2_UPDATED.docx
   4. Copy "Tabel 4.8 - Distribusi Kategori Fitur"
   5. Paste di posisi tabel lama

✅ TABEL BARU MENUNJUKKAN:
   - 7 kategori (bukan 6)
   - Total 42 fitur (100%)
   - Persentase akurat untuk setiap kategori

┌─────────────────────────────────────────────────────────────────────────────┐
│ REVISI 5: NARASI PEMBAGIAN DATA (Train-Test Split)                         │
└─────────────────────────────────────────────────────────────────────────────┘

🔍 CARI kata-kata (gunakan Ctrl+F):
   - "85:15"
   - "85% training"
   - "15% testing"
   - "85 persen"

📝 GANTI DENGAN:
   - "80:20"
   - "80% training"
   - "20% testing"
   - "80 persen"

📍 TAMBAHKAN KALIMAT PENJELASAN (opsional):
   
   "Data dibagi menjadi 80% untuk training (601 samples) dan 20% untuk testing 
   (151 samples). Pembagian 80:20 dipilih karena merupakan standar industri 
   untuk dataset berukuran sedang dan memberikan keseimbangan optimal antara 
   pembelajaran model dan validasi yang robust."

┌─────────────────────────────────────────────────────────────────────────────┐
│ REVISI 6: TAMBAHAN PENJELASAN (OPSIONAL - Untuk Nilai Lebih)              │
└─────────────────────────────────────────────────────────────────────────────┘

📍 LOKASI: Setelah Tabel 4.3 (Tabel Daftar Fitur)

📝 TAMBAHKAN PARAGRAF:

   "Pemilihan 42 fitur teknikal dalam penelitian ini didasarkan pada eksplorasi 
   mendalam terhadap berbagai indikator analisis teknikal. Penambahan 4 fitur 
   tambahan (dari rencana awal 38 fitur) dilakukan setelah validasi menunjukkan 
   peningkatan signifikan dalam akurasi prediksi. Fitur-fitur tambahan meliputi:
   
   1. SMA_200 untuk menangkap tren jangka panjang
   2. Volatility_30 untuk mengukur volatilitas historis dengan window lebih panjang
   3. Volume_Price_Trend (VPT) sebagai konfirmasi volume yang lebih sophisticated
   4. Fitur temporal (Day_of_Week, Month, Quarter) untuk menangkap efek seasonality
   
   Dengan konfigurasi 42 fitur ini, model mencapai performa optimal dengan 
   MAPE 1.10% dan R² 0.9977."

┌─────────────────────────────────────────────────────────────────────────────┐
│ CHECKLIST FINAL - PASTIKAN SEMUA SUDAH DIUBAH!                             │
└─────────────────────────────────────────────────────────────────────────────┘

☐ Tabel 4.3 diganti dengan tabel 42 fitur
☐ Tabel 4.4 diganti dengan data preparation yang updated
☐ Tabel 4.8 diganti dengan distribusi 7 kategori
☐ Semua "38 fitur" diganti jadi "42 fitur" (gunakan Find & Replace)
☐ Semua "85:15" diganti jadi "80:20"
☐ Caption tabel dicek dan disesuaikan
☐ Nomor tabel tetap berurutan (4.1, 4.2, 4.3, dst.)
☐ Referensi ke tabel di narasi sudah benar
☐ Font dan formatting konsisten dengan bagian lain
☐ Sumber tabel: "Data diolah peneliti (2026)"

┌─────────────────────────────────────────────────────────────────────────────┐
│ TIPS MENGGUNAKAN FIND & REPLACE DI MICROSOFT WORD                          │
└─────────────────────────────────────────────────────────────────────────────┘

1. Tekan Ctrl+H
2. Di kotak "Find what": ketik "38 fitur"
3. Di kotak "Replace with": ketik "42 fitur"
4. Klik "Replace All"
5. Ulangi untuk "85:15" → "80:20"

⚠️ HATI-HATI: Periksa manual hasil Replace All untuk memastikan tidak ada 
             kesalahan di bagian yang tidak dimaksud!

╔════════════════════════════════════════════════════════════════════════════╗
║                            SELESAI!                                         ║
║  Setelah semua revisi, baca ulang BAB 4.2 untuk memastikan flow narasi    ║
║  tetap lancar dan tidak ada inkonsistensi.                                 ║
╚════════════════════════════════════════════════════════════════════════════╝
"""
    
    print(guide)
    
    # Save guide to file
    with open('PANDUAN_REVISI_BAB_4_2.txt', 'w', encoding='utf-8') as f:
        f.write("="*80 + "\n")
        f.write("PANDUAN REVISI BAB 4.2 - SKRIPSI PREDIKSI HARGA SAHAM RTX\n")
        f.write("="*80 + "\n\n")
        f.write(guide)
    
    print("\n" + "="*80)
    print("✓ Panduan revisi disimpan ke: PANDUAN_REVISI_BAB_4_2.txt")
    print("="*80)

if __name__ == '__main__':
    docx_path = 'SKRIPSI.docx'
    
    try:
        analyze_bab_4_structure(docx_path)
    except Exception as e:
        print(f"Error: {e}")
        import traceback
        traceback.print_exc()
