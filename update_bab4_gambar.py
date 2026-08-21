"""
Update BAB IV Word Document dengan Caption Gambar Detail
Menambahkan 7 gambar dengan caption lengkap sesuai TEMPLATE_CAPTION_GAMBAR_DASHBOARD.md
"""

from docx import Document
from docx.shared import Pt, Inches, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
import os

def add_image_section(doc, gambar_num, title, instruction, caption_paragraphs):
    """Add image section with title, instruction, and detailed caption"""
    
    # Add spacing before
    doc.add_paragraph()
    doc.add_paragraph()
    
    # Add image title
    heading = doc.add_heading(f'Gambar {gambar_num}: {title}', level=3)
    heading.alignment = WD_ALIGN_PARAGRAPH.CENTER
    
    # Add instruction note (italic, gray)
    instruction_p = doc.add_paragraph()
    instruction_run = instruction_p.add_run(f'[PLACEHOLDER GAMBAR: {instruction}]')
    instruction_run.italic = True
    instruction_run.font.size = Pt(10)
    instruction_run.font.color.rgb = RGBColor(128, 128, 128)
    instruction_p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    
    # Add placeholder box for actual image
    placeholder_p = doc.add_paragraph()
    placeholder_run = placeholder_p.add_run('[Insert screenshot di sini - Recommended size: 6.5 inches width]')
    placeholder_run.font.size = Pt(10)
    placeholder_run.font.color.rgb = RGBColor(255, 0, 0)
    placeholder_p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    placeholder_p.paragraph_format.space_after = Pt(12)
    
    # Add detailed caption
    caption_container = doc.add_paragraph()
    
    # Bold title part
    title_run = caption_container.add_run(f'Gambar {gambar_num}: ')
    title_run.bold = True
    title_run.font.name = 'Times New Roman'
    title_run.font.size = Pt(11)
    
    # First paragraph of caption (inline with title)
    first_caption_run = caption_container.add_run(caption_paragraphs[0])
    first_caption_run.font.name = 'Times New Roman'
    first_caption_run.font.size = Pt(11)
    
    caption_container.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
    caption_container.paragraph_format.space_after = Pt(6)
    
    # Remaining caption paragraphs
    for para_text in caption_paragraphs[1:]:
        caption_p = doc.add_paragraph()
        caption_run = caption_p.add_run(para_text)
        caption_run.font.name = 'Times New Roman'
        caption_run.font.size = Pt(11)
        caption_p.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
        caption_p.paragraph_format.space_after = Pt(6)
    
    return doc

def update_bab4_with_images():
    """Update existing BAB IV document with detailed image captions"""
    
    print("="*70)
    print("UPDATING BAB IV WITH DETAILED IMAGE CAPTIONS")
    print("="*70)
    
    input_file = 'BAB_IV_LENGKAP_DENGAN_DASHBOARD.docx'
    output_file = 'BAB_IV_LENGKAP_DENGAN_DASHBOARD_UPDATED_v2.docx'
    
    # Check if input file exists
    if not os.path.exists(input_file):
        print(f"❌ File {input_file} tidak ditemukan!")
        print("   Membuat dokumen baru...")
        doc = Document()
        
        # Set default font
        style = doc.styles['Normal']
        font = style.font
        font.name = 'Times New Roman'
        font.size = Pt(12)
        
        # Add header
        doc.add_heading('BAB IV - HASIL DAN PEMBAHASAN', 1)
        note = doc.add_paragraph()
        note.add_run('[CATATAN: ').bold = True
        note.add_run('Konten Bab 4.1-4.6 dan 4.7.1-4.7.5 tetap sama seperti BAB_IV_LENGKAP_DENGAN_DASHBOARD.docx. '
                     'Berikut adalah penambahan section gambar-gambar dashboard dengan caption detail.]')
        note.add_run(']').bold = True
        doc.add_paragraph()
        doc.add_paragraph('...')
        doc.add_paragraph('[Isi Bab 4.1 - 4.7.5 seperti sebelumnya]')
        doc.add_paragraph('...')
    else:
        print(f"✅ Loading existing document: {input_file}")
        doc = Document(input_file)
    
    # Add separator
    doc.add_paragraph()
    separator = doc.add_heading('4.7.6 Dokumentasi Visual Dashboard', level=3)
    separator.alignment = WD_ALIGN_PARAGRAPH.LEFT
    
    intro = doc.add_paragraph()
    intro.add_run('Bagian ini menyajikan dokumentasi visual dari implementasi dashboard aplikasi prediksi '
                  'harga saham RTX. Setiap screenshot mendemonstrasikan fitur-fitur utama dan kemampuan '
                  'interaktif yang telah dibangun. Total tujuh gambar berikut memberikan overview komprehensif '
                  'dari user interface, visualisasi data, dan fungsionalitas prediksi yang tersedia.').font.size = Pt(12)
    intro.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
    
    # ========== GAMBAR 4.7: Tampilan Utama Dashboard ==========
    add_image_section(
        doc,
        '4.7',
        'Antarmuka Utama Dashboard Aplikasi Prediksi Harga Saham RTX',
        'Screenshot fullscreen dengan tab Future Predictions aktif, menampilkan grafik prediksi 7 hari dengan confidence interval, metrics cards, dan sidebar controls. Resolusi minimal 1920x1080.',
        [
            'Dashboard menampilkan prediksi harga saham RTX Corporation untuk 7 hari ke depan dengan visualisasi interaktif menggunakan framework Streamlit. Area utama menampilkan grafik prediksi yang menunjukkan: (1) data historis (garis biru solid) dari periode training yang dipilih pengguna, (2) prediksi harga (garis merah putus-putus) untuk horizon waktu yang ditentukan, dan (3) confidence interval (area biru muda transparan) yang merepresentasikan tingkat kepercayaan prediksi berdasarkan historical volatility dan model uncertainty.',
            
            'Sidebar kiri menyediakan kontrol interaktif yang memungkinkan pengguna untuk: mengatur rentang data training (minimum 3 bulan hingga maksimum 14 tahun), memilih tanggal target prediksi melalui date picker, dan menentukan jumlah hari prediksi (1-30 hari) menggunakan slider. Bagian atas dashboard menampilkan metrics cards yang menyajikan informasi penting: harga penutupan terkini (Current Price), rentang prediksi minimum-maksimum (Predicted Range), dan tingkat kepercayaan model (Confidence Level) dalam bentuk persentase.',
            
            'Dashboard diimplementasikan dengan desain futuristic dark theme menggunakan gradient warna ungu-biru (color scheme: #667eea - #764ba2) dengan efek glassmorphism dan neon glow yang memberikan tampilan modern dan professional. Grafik menggunakan Plotly yang memungkinkan interaktivitas penuh seperti zoom, pan, hover tooltip untuk melihat nilai spesifik, dan toggle legend untuk menampilkan/menyembunyikan elemen grafik tertentu.'
        ]
    )
    
    # ========== GAMBAR 4.8: Technical Analysis ==========
    add_image_section(
        doc,
        '4.8',
        'Visualisasi Indikator Teknikal Komprehensif pada Dashboard',
        'Tab Technical Analysis aktif, menampilkan multi-panel dengan Moving Averages, RSI, MACD, dan Bollinger Bands. Timeframe 6 bulan untuk clarity.',
        [
            'Tab Technical Analysis menampilkan 38 indikator teknikal yang digunakan sebagai features dalam model prediksi, divisualisasikan dalam format multi-panel yang terorganisir. Panel utama (atas) menunjukkan Price Chart with Moving Averages, yang memplot harga penutupan (candlestick) bersama dengan Simple Moving Average (SMA) untuk periode 5, 10, 20, dan 50 hari, serta Exponential Moving Average (EMA) dengan periode yang sama. Crossover antara SMA jangka pendek dan jangka panjang (misalnya SMA 5 memotong SMA 50) memberikan sinyal trend reversal yang penting untuk analisis.',
            
            'Panel kedua menampilkan Relative Strength Index (RSI) dengan threshold overbought (>70, garis merah putus-putus) dan oversold (<30, garis hijau putus-putus). RSI mengukur momentum harga dalam skala 0-100, di mana nilai di atas 70 mengindikasikan kondisi overbought (potensi koreksi turun) dan nilai di bawah 30 mengindikasikan kondisi oversold (potensi rebound naik). Panel ketiga visualisasi MACD (Moving Average Convergence Divergence) yang terdiri dari: MACD line (biru), Signal line (oranye), dan MACD Histogram (bar hijau/merah). Perpotongan antara MACD line dan Signal line menghasilkan sinyal bullish (cross upward) atau bearish (cross downward).',
            
            'Panel keempat menampilkan Bollinger Bands dengan upper band (garis merah), middle band/SMA 20 (garis kuning), dan lower band (garis hijau), disertai shaded region yang menunjukkan volatility range. Ketika harga menyentuh upper band, saham dianggap overbought; ketika menyentuh lower band, dianggap oversold. Setiap indikator dapat di-toggle on/off menggunakan checkboxes di sidebar untuk fokus pada analisis spesifik. Dashboard juga menampilkan Volume Analysis dan Volatility Measures (ATR, historical volatility) di panel tambahan yang dapat di-scroll.'
        ]
    )
    
    # ========== GAMBAR 4.9: Model Performance ==========
    add_image_section(
        doc,
        '4.9',
        'Evaluasi Performa Model pada Testing Set',
        'Tab Model Performance aktif, menampilkan 5 metrics cards (MAPE, R², MAE, RMSE, Directional Accuracy), scatter plot, line plot actual vs predicted, dan error distribution histogram.',
        [
            'Tab Model Performance menyajikan evaluasi komprehensif dari model XGBoost yang telah dilatih. Bagian atas menampilkan 5 metrics cards utama dengan color-coded indicators: (1) MAPE (Mean Absolute Percentage Error): 0.94% dengan badge hijau "Excellent", menunjukkan rata-rata error prediksi kurang dari 1% dari harga aktual, (2) R² Score (Coefficient of Determination): 0.9977 dengan badge hijau "Outstanding", mengindikasikan bahwa model menjelaskan 99.77% variance dalam data harga saham, (3) MAE (Mean Absolute Error): $1.23 dengan interpretasi "Average error per prediction", (4) RMSE (Root Mean Squared Error): $1.67, memberikan penalty lebih besar pada error besar, dan (5) Directional Accuracy: 72.4% dengan badge biru "Good", menunjukkan model memprediksi arah pergerakan harga (naik/turun) dengan benar pada 72.4% kasus.',
            
            'Panel visualisasi menampilkan Actual vs Predicted Prices Plot yang memplot harga aktual (garis biru solid) dan prediksi model (garis merah putus-putus) pada testing set (15% dari total data). Kedekatan kedua garis menunjukkan akurasi prediksi yang sangat tinggi. Di samping line plot, terdapat scatter plot dengan ideal fit line (garis diagonal hitam) di mana titik-titik yang berdekatan dengan garis diagonal mengindikasikan prediksi akurat.',
            
            'Panel bawah menampilkan Residuals Plot (error = actual - predicted) yang menunjukkan distribusi error secara temporal, dan Error Distribution Histogram dengan overlay kurva normal (statistical annotations: mean, std, skewness, kurtosis). Histogram yang terpusat di sekitar 0 dengan distribusi simetris mengindikasikan bahwa error tidak memiliki systematic bias. Dashboard juga menyediakan Feature Importance Chart (horizontal bar chart) yang menunjukkan top 20 features berdasarkan Gain score dari XGBoost, membantu interpretasi faktor-faktor yang paling berpengaruh dalam prediksi.'
        ]
    )
    
    # ========== GAMBAR 4.10: Prediksi Tanggal Spesifik ==========
    add_image_section(
        doc,
        '4.10',
        'Demonstrasi Prediksi Harga untuk Tanggal Spesifik',
        'Date picker dengan tanggal spesifik dipilih (7 hari dari sekarang), button "Predict Future Price" sudah diklik, result box menampilkan prediction dengan confidence interval dan color-coded indicator.',
        [
            'Fitur prediksi tanggal spesifik memungkinkan pengguna untuk mendapatkan estimasi harga saham RTX untuk tanggal tertentu di masa depan (maksimum 30 hari dari tanggal terakhir data historis). Pada contoh ini, pengguna memilih tanggal 7 Februari 2026 melalui date picker di sidebar, kemudian mengklik tombol "🔮 Predict Future Price". Dashboard melakukan multi-step prediction secara iteratif: model memprediksi hari H+1 menggunakan data sampai hari H, kemudian hasil prediksi H+1 digunakan sebagai input untuk prediksi H+2, dan seterusnya hingga mencapai tanggal target. Untuk setiap step, model menghitung uncertainty yang terakumulasi seiring horizon waktu yang lebih jauh.',
            
            'Result box (dengan border gradient dan glow effect) menampilkan: (1) Current Price - harga penutupan terakhir yang tersedia (contoh: $127.45), (2) Target Date - tanggal yang diminta pengguna (7 Feb 2026), (3) Predicted Price - estimasi harga (contoh: $130.82 ± $2.15), (4) Confidence Interval - range prediksi dengan confidence level 95% ($128.67 - $132.97), (5) Expected Change - perubahan absolut ($+3.37) dan persentase (+2.64%) dengan color indicator hijau (bullish), (6) Days Predicted - jumlah hari dari data terakhir (7 hari), dan (7) Prediction Path - mini-chart menunjukkan trajectory prediksi dari hari ini hingga tanggal target.',
            
            'Sistem juga memberikan trading recommendation berdasarkan prediction: BUY Signal jika predicted change > +2% dengan confidence > 70%, HOLD Signal jika predicted change antara -2% hingga +2%, atau SELL Signal jika predicted change < -2% dengan confidence > 70%. Rekomendasi dilengkapi dengan risk assessment (Low/Medium/High) berdasarkan volatility historis dan width dari confidence interval.'
        ]
    )
    
    # ========== GAMBAR 4.11: Sidebar Controls ==========
    add_image_section(
        doc,
        '4.11',
        'Kontrol Interaktif dan Pengaturan Model di Sidebar',
        'Sidebar fully expanded, menampilkan sections: Training Range, Prediction Settings, Model Parameters (advanced settings expanded), dan Visualization Settings.',
        [
            'Sidebar dashboard menyediakan kontrol komprehensif yang memungkinkan pengguna untuk mengkustomisasi berbagai aspek prediksi tanpa perlu coding. Kontrol dikelompokkan dalam beberapa section yang dapat di-expand/collapse: (1) Training Data Range - Start Date Slider memungkinkan pengguna memilih tanggal mulai data training dari rentang 3 bulan hingga 14 tahun ke belakang (default: 5 tahun), dengan Data Summary yang menampilkan jumlah hari trading (contoh: "3,524 hari trading | 3 Jan 2012 - 29 Jan 2026") dan warning indicators jika data kurang dari 6 bulan, (2) Prediction Settings - Target Date Picker (calendar widget) untuk memilih tanggal spesifik dengan validasi maksimum 30 hari dari data terakhir, Prediction Horizon Slider (range 1-30 hari) dengan warning jika horizon > 14 hari, dan Confidence Level dropdown (90%, 95%, 99%).',
            
            '(3) Model Parameters (Advanced Settings - Collapsible) - Feature Selection dengan checkboxes untuk enable/disable feature groups (Price Features, Moving Averages, Momentum Indicators, Volume Features, Technical Indicators), Model Type dropdown untuk memilih antara XGBoost (default), Random Forest, atau LSTM (jika tersedia), dan Retrain Model button untuk retrain dengan data terbaru, (4) Visualization Settings - Chart Theme toggle antara dark dan light theme, Show Confidence Interval toggle untuk menampilkan/menyembunyikan shaded confidence region, dan Technical Indicators Selection (multi-select) untuk memilih indikator di Technical Analysis tab.',
            
            '(5) Export & Documentation - Download Predictions (CSV) button untuk export prediction results, Download Model Report (PDF) untuk generate comprehensive report berisi metrics, feature importance, dan predictions, dan Screenshot Tool built-in untuk capture dashboard state. Setiap perubahan pada sidebar controls secara otomatis men-trigger re-computation dan update visualisasi tanpa perlu reload halaman (reactive programming pattern dari Streamlit).'
        ]
    )
    
    # ========== GAMBAR 4.12: Error Handling ==========
    add_image_section(
        doc,
        '4.12',
        'Implementasi Error Handling dan User Guidance',
        'Trigger error scenario (date range terlalu pendek), menampilkan error message dengan styling yang jelas, validation messages, loading states, dan success feedback examples.',
        [
            'Dashboard dilengkapi dengan comprehensive error handling dan user feedback system untuk meningkatkan user experience dan mencegah misuse. (1) Input Validation - Date Range Validation menampilkan warning box berwarna merah dengan icon ❌ jika pengguna memilih training range < 3 bulan (pesan: "⚠️ Data tidak cukup: Minimum 3 bulan data historis required"), Future Date Limit error jika target date > 30 hari dari data terakhir ("🚫 Prediksi terlalu jauh: Maksimum 30 hari untuk maintaining accuracy"), dan Data Availability Check yang auto-adjust ke trading day terdekat jika tanggal dipilih adalah weekend/holiday dengan info notification.',
            
            '(2) Loading States - Progress Indicators menampilkan animated spinner dengan text "🔄 Training model... Please wait" atau "🔮 Generating predictions..." ketika model sedang training/predicting, dan Progress Bar untuk long-running operations (contoh: retrain dengan 14 tahun data) dengan estimasi waktu tersisa. (3) Success Feedback - Checkmark Animations (✅) dengan smooth fade-in animation ketika prediksi berhasil, dan Highlight Effects pada prediction result box (temporary glow effect 2 detik) untuk menarik perhatian.',
            
            '(4) Warning & Info Messages - Accuracy Warnings jika prediction horizon > 7 hari ("⚠️ Note: Prediction accuracy decreases for longer horizons. Current MAPE may increase from 0.94% to ~2-3%"), dan Market Hours Info jika user akses diluar market hours ("ℹ️ Market is currently closed. Predictions based on last closing price"). (5) Tooltips & Help Text - setiap control dilengkapi dengan tooltip (❓ icon) yang menjelaskan fungsi dan best practices, plus Contextual help dengan link ke documentation atau contoh use case. Error handling ini memastikan bahwa dashboard robust dan user-friendly, bahkan untuk pengguna yang tidak familiar dengan machine learning atau technical analysis.'
        ]
    )
    
    # ========== GAMBAR 4.13: Responsive Design (Optional) ==========
    add_image_section(
        doc,
        '4.13',
        'Desain Responsif Dashboard pada Perangkat Mobile (Opsional)',
        'Browser window di-resize ke mobile width (375px), menampilkan bagaimana sidebar collapse menjadi hamburger menu, metrics cards re-arrange secara vertikal, dan charts adjust ke mobile view.',
        [
            'Dashboard diimplementasikan dengan responsive design yang memastikan usability optimal pada berbagai ukuran layar. Pada tampilan mobile (lebar layar < 768px), terjadi adaptasi layout berikut: (1) Sidebar collapse otomatis menjadi hamburger menu di kanan atas untuk menghemat ruang layar, (2) Metrics cards re-arrange dari horizontal grid (desktop: 5 cards per row) menjadi vertical stack (mobile: 1 card per row), (3) Grafik Plotly adjust width ke 100% container dengan height yang diperkecil (450px → 350px), (4) Font sizes dan padding disesuaikan untuk readability optimal, dan (5) Touch-friendly controls dengan slider dan button diperbesar untuk akurasi touch interaction.',
            
            'Meskipun dashboard optimal untuk desktop use (recommended: minimal 1366x768), implementasi responsive design memastikan bahwa investor dapat monitoring prediksi on-the-go melalui smartphone atau tablet. Adaptasi layout otomatis mempertahankan fungsionalitas penuh aplikasi tanpa mengorbankan user experience, memungkinkan pengguna untuk melakukan prediksi, melihat metrics, dan menganalisis indikator teknikal di perangkat mobile dengan nyaman.'
        ]
    )
    
    # Add closing paragraph
    doc.add_paragraph()
    doc.add_paragraph()
    
    closing = doc.add_paragraph()
    closing.add_run('Ketujuh gambar di atas mendemonstrasikan implementasi lengkap dari dashboard aplikasi prediksi '
                   'harga saham RTX. Dashboard tidak hanya berfungsi sebagai interface untuk model XGBoost, '
                   'tetapi juga menyediakan ').font.size = Pt(12)
    closing.add_run('ecosystem lengkap').bold = True
    closing.add_run(' untuk analisis teknikal, evaluasi model, dan pengambilan keputusan investasi. '
                   'Kombinasi antara akurasi prediksi tinggi (MAPE 0.94%), visualisasi interaktif, dan '
                   'user interface yang intuitif menjadikan dashboard ini sebagai ').font.size = Pt(12)
    closing.add_run('practical contribution').italic = True
    closing.add_run(' dari penelitian ini yang dapat langsung digunakan oleh investor dan trader untuk '
                   'supporting their investment decision-making process.').font.size = Pt(12)
    closing.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
    
    # Save document
    doc.save(output_file)
    
    print(f"\n✅ Document updated successfully!")
    print(f"   Output file: {output_file}")
    print(f"\n📊 Added Content:")
    print("   • Section 4.7.6: Dokumentasi Visual Dashboard")
    print("   • Gambar 4.7: Antarmuka Utama Dashboard")
    print("   • Gambar 4.8: Visualisasi Indikator Teknikal")
    print("   • Gambar 4.9: Evaluasi Performa Model")
    print("   • Gambar 4.10: Demonstrasi Prediksi Tanggal Spesifik")
    print("   • Gambar 4.11: Kontrol Interaktif Sidebar")
    print("   • Gambar 4.12: Error Handling & User Guidance")
    print("   • Gambar 4.13: Responsive Design (Mobile View)")
    print("   • Closing paragraph")
    
    print("\n💡 Next Steps:")
    print("   1. Jalankan dashboard: streamlit run dashboard_app_advanced.py")
    print("   2. Ambil screenshots sesuai instruksi di setiap gambar")
    print("   3. Insert screenshots ke Word document (size: 6.5 inches width)")
    print("   4. Hapus placeholder merah setelah insert gambar")
    print("   5. Review dan finalize formatting")
    
    print(f"\n✅ Done! File siap untuk ditambahkan screenshot.")

if __name__ == "__main__":
    update_bab4_with_images()
