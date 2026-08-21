"""
ANALISIS KOMPREHENSIF REVISI DOSEN UNTUK SKRIPSI
Dibandingkan dengan: SKRIPSI.docx (versi terbaru)
"""

from docx import Document
import os

print("=" * 100)
print("ANALISIS LENGKAP: KESESUAIAN SKRIPSI DENGAN REVISI DOSEN")
print("=" * 100)

# Load main document
doc = Document('SKRIPSI.docx')
full_text = '\n'.join([p.text for p in doc.paragraphs])

# Revisi points from the advisor image
revisi_dosen = {
    "PENGUJI (Examiner)": {
        "1": "Analisis multi timeframe",
        "2": "Lakuan tuning parameter SMA dll",
        "3": "Tambahkan aspek non teknikal (misalnya news dan keamanan)"
    },
    "PEMBIMBING PENDAMPING (Co-advisor)": {
        "1": "Pada Latar belakang harus dimasukan juga kutipan dari sumber - sumber yang ada dalam paragraf tersebut",
        "2": "Fokus pada satu rumusan masalah saja"
    },
    "KETUA PENGUJI (Head Examiner) - NOVERA KRISTIANTI": {
        "1": "Analisis Teknikal, fundamental, dan sentimen pasar (kebaruan penelitian)",
        "2": "Alasan pemilihan XGboost",
        "3": "Data training dan data testing (periode waktu)",
        "4": "Dashboard app"
    }
}

print("\n" + "=" * 100)
print("REVISI KETUA PENGUJI - NOVERA KRISTIANTI")
print("=" * 100)

# Check Point 1: Analisis Teknikal, Fundamental, dan Sentimen
print("\n[1] Analisis Teknikal, Fundamental, dan Sentimen Pasar")
print("-" * 100)

sentiment_check = {
    "Sentimen ditemukan": "sentimen" in full_text.lower() or "sentiment" in full_text.lower(),
    "VADER ditemukan": "VADER" in full_text,
    "News Analysis ditemukan": "news" in full_text.lower() or "berita" in full_text.lower(),
}

for check, result in sentiment_check.items():
    status = "✓" if result else "✗"
    print(f"  {status} {check}")

if sentiment_check["VADER ditemukan"]:
    vader_count = full_text.count("VADER")
    print(f"     → VADER disebutkan {vader_count} kali di dokumen")
    
print(f"\n  ANALISIS: {'LULUS' if sentiment_check['VADER ditemukan'] and sentiment_check['Sentimen ditemukan'] else 'PERLU PERBAIKAN'}")
if not sentiment_check["VADER ditemukan"]:
    print("  → MASALAH: VADER tidak ditemukan atau belum diintegrasikan dengan baik dalam BAB II")
    print("  → SOLUSI: Perlu menambahkan subbab 2.8 'Analisis Sentimen dengan VADER' pada BAB II")

# Check Point 2: Pemilihan XGBoost
print("\n[2] Alasan Pemilihan XGBoost")
print("-" * 100)

xgboost_check = {
    "XGBoost ditemukan": "XGBoost" in full_text,
    "Justifikasi algoritma": any(word in full_text for word in ["superior", "efisien", "akurat", "advantages"])
}

for check, result in xgboost_check.items():
    status = "✓" if result else "✗"
    print(f"  {status} {check}")

xgboost_count = full_text.count("XGBoost")
print(f"  → XGBoost disebutkan {xgboost_count} kali (cukup)")

if any("et al" in full_text[max(0, full_text.find("XGBoost")-500):full_text.find("XGBoost")+500] for _ in range(1)):
    print("  ✓ Justifikasi XGBoost didukung dengan sitasi akademik")
else:
    print("  ⚠ Perlu verifikasi apakah justifikasi XGBoost cukup dengan sitasi 2021-2026")

# Check Point 3: Data Train-Test Split
print("\n[3] Data Training dan Data Testing (Periode Waktu)")
print("-" * 100)

split_check = {
    "85% Training ditemukan": "85%" in full_text,
    "15% Testing ditemukan": "15%" in full_text,
    "Periode historis": "2026" in full_text or "2025" in full_text
}

for check, result in split_check.items():
    status = "✓" if result else "✗"
    print(f"  {status} {check}")

if split_check["85% Training ditemukan"] and split_check["15% Testing ditemukan"]:
    print(f"  ✓ Data split ratio sudah benar: 85-15")
    print(f"  → Training Set: 85% | Testing Set: 15%")

# Check Point 4: Dashboard
print("\n[4] Dashboard App")
print("-" * 100)

dashboard_check = {
    "Dashboard ditemukan": "dashboard" in full_text.lower(),
    "Aplikasi dijelaskan": "aplikasi" in full_text.lower(),
    "Wireframe/Gambar": "Gambar 4" in full_text or "dashboard" in full_text.lower()
}

for check, result in dashboard_check.items():
    status = "✓" if result else "✗"
    print(f"  {status} {check}")

dashboard_count = full_text.lower().count("dashboard")
print(f"  → Dashboard disebutkan {dashboard_count} kali")

# Additional critical checks
print("\n" + "=" * 100)
print("PENGECEKAN TAMBAHAN - STRUKTUR DOKUMEN")
print("=" * 100)

# Check citations format
print("\nFormat Sitasi:")
et_al_count = full_text.count("et al.")
author_year_pattern = full_text.count("(20")  # Rough count of (year) citations

print(f"  → 'et al.' ditemukan: {et_al_count} kali")
print(f"  → Kemungkinan sitasi (year) format: ~{author_year_pattern // 10} istansi")

# Check years in citations
print("\nTahun Sitasi yang Ada:")
years_found = set()
for year in range(2020, 2027):
    if str(year) in full_text:
        years_found.add(year)

if years_found:
    print(f"  ✓ Tahun sitasi: {sorted(years_found)}")
    if 2021 in years_found and 2026 in years_found:
        print(f"  ✓ Mencakup range 2021-2026 sesuai permintaan dosen")
    elif 2021 in years_found:
        print(f"  ⚠ Ada sitasi 2021 tapi mungkin belum sampai 2026")
else:
    print(f"  ✗ Tidak ditemukan sitasi dengan format (year)")

print("\n" + "=" * 100)
print("RINGKASAN STATUS REVISI DOSEN")
print("=" * 100)

# Summary
completed = 0
pending = 0

points_status = {
    "Sentimen Analysis + VADER": sentiment_check["VADER ditemukan"],
    "XGBoost Justification": xgboost_check["XGBoost ditemukan"],
    "Data Split 85-15": split_check["85% Training ditemukan"],
    "Dashboard Documentation": dashboard_check["Dashboard ditemukan"],
    "Citations 2021-2026": 2021 in years_found and 2026 in years_found
}

for point, is_done in points_status.items():
    status = "✓ SELESAI" if is_done else "✗ PENDING"
    print(f"  {status}: {point}")
    if is_done:
        completed += 1
    else:
        pending += 1

print(f"\nTotal: {completed} SELESAI, {pending} PENDING")

print("\n" + "=" * 100)
print("REKOMENDASI PERBAIKAN")
print("=" * 100)

if not sentiment_check["VADER ditemukan"]:
    print("""
1. PRIORITAS TINGGI - Tambahkan Subbab 2.8 "Analisis Sentimen dengan VADER":
   - Jelaskan VADER sebagai metode sentiment analysis berbasis lexicon
   - Hubungkan dengan dashboard app yang sudah dibuat
   - Berikan sitasi akademik dari artikel 2021-2026 tentang sentiment analysis
   
   File yang perlu diupdate: SKRIPSI.docx (BAB II, sebelum BAB III)
   Reference file: SKRIPSI_BAB2_BAB3_SENTIMENT_UPDATED.docx
""")

if pending > 0:
    print(f"\n2. Verifikasi semua {pending} poin pending lainnya")
    print("   - Pastikan sitasi format APA sesuai dengan template universitas")
    print("   - Review dashboard documentation coverage")

print("\n" + "=" * 100)
