"""
Script untuk mengonversi BAB_IV_TEMPLATE_LENGKAP.md ke DOCX
"""
import pypandoc
import os

# Path files
md_file = "BAB_IV_TEMPLATE_LENGKAP.md"
docx_file = "BAB_IV_HASIL_DAN_PEMBAHASAN.docx"

# Konversi Markdown ke DOCX
print(f"🔄 Mengonversi {md_file} ke {docx_file}...")

try:
    # Extra args untuk formatting yang lebih baik
    extra_args = [
        '--reference-doc=reference.docx' if os.path.exists('reference.docx') else '',
        '--toc',  # Table of Contents
        '--toc-depth=3',  # Depth TOC
        '--number-sections',  # Numbering sections
        '--highlight-style=tango',  # Code highlighting
    ]
    
    # Filter empty args
    extra_args = [arg for arg in extra_args if arg]
    
    output = pypandoc.convert_file(
        md_file,
        'docx',
        outputfile=docx_file,
        extra_args=extra_args
    )
    
    print(f"✅ Berhasil! File disimpan di: {os.path.abspath(docx_file)}")
    print(f"📄 Ukuran file: {os.path.getsize(docx_file) / 1024:.2f} KB")
    
except Exception as e:
    print(f"❌ Error: {e}")
    print("\nMencoba konversi sederhana tanpa extra args...")
    
    # Fallback: konversi sederhana
    try:
        output = pypandoc.convert_file(
            md_file,
            'docx',
            outputfile=docx_file
        )
        print(f"✅ Berhasil! File disimpan di: {os.path.abspath(docx_file)}")
        print(f"📄 Ukuran file: {os.path.getsize(docx_file) / 1024:.2f} KB")
    except Exception as e2:
        print(f"❌ Error fallback: {e2}")
