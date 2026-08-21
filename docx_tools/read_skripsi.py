"""
Script untuk membaca dan mengekstrak konten dari file SKRIPSI.docx
"""

from docx import Document
import os

def read_docx(file_path):
    """
    Membaca file docx dan mengekstrak seluruh kontennya
    
    Args:
        file_path: Path ke file docx
        
    Returns:
        Dictionary berisi paragraphs, tables, dan metadata
    """
    if not os.path.exists(file_path):
        print(f"File tidak ditemukan: {file_path}")
        return None
    
    doc = Document(file_path)
    
    # Ekstrak paragraphs
    paragraphs = []
    for para in doc.paragraphs:
        if para.text.strip():  # Hanya ambil paragraf yang tidak kosong
            paragraphs.append({
                'text': para.text,
                'style': para.style.name
            })
    
    # Ekstrak tables
    tables_data = []
    for table in doc.tables:
        table_content = []
        for row in table.rows:
            row_data = [cell.text for cell in row.cells]
            table_content.append(row_data)
        tables_data.append(table_content)
    
    # Metadata
    core_properties = doc.core_properties
    metadata = {
        'author': core_properties.author,
        'title': core_properties.title,
        'created': core_properties.created,
        'modified': core_properties.modified
    }
    
    return {
        'paragraphs': paragraphs,
        'tables': tables_data,
        'metadata': metadata,
        'total_paragraphs': len(paragraphs),
        'total_tables': len(tables_data)
    }


def save_to_text(content, output_file):
    """
    Menyimpan konten docx ke file text
    
    Args:
        content: Dictionary hasil dari read_docx()
        output_file: Path file output .txt
    """
    with open(output_file, 'w', encoding='utf-8') as f:
        # Tulis metadata
        f.write("=" * 80 + "\n")
        f.write("METADATA DOKUMEN\n")
        f.write("=" * 80 + "\n")
        for key, value in content['metadata'].items():
            f.write(f"{key}: {value}\n")
        f.write("\n")
        
        # Tulis statistik
        f.write(f"Total Paragraphs: {content['total_paragraphs']}\n")
        f.write(f"Total Tables: {content['total_tables']}\n")
        f.write("\n" + "=" * 80 + "\n")
        f.write("ISI DOKUMEN\n")
        f.write("=" * 80 + "\n\n")
        
        # Tulis paragraphs
        for i, para in enumerate(content['paragraphs'], 1):
            f.write(f"[{para['style']}]\n")
            f.write(f"{para['text']}\n\n")
        
        # Tulis tables
        if content['tables']:
            f.write("\n" + "=" * 80 + "\n")
            f.write("TABLES\n")
            f.write("=" * 80 + "\n\n")
            for i, table in enumerate(content['tables'], 1):
                f.write(f"--- Table {i} ---\n")
                for row in table:
                    f.write(" | ".join(row) + "\n")
                f.write("\n")


if __name__ == "__main__":
    # Path ke file skripsi
    skripsi_path = r"c:\Users\MSI_PKY\OneDrive\Documents\skripsi\Program_Test8\SKRIPSI.docx"
    output_path = r"c:\Users\MSI_PKY\OneDrive\Documents\skripsi\Program_Test8\docx_tools\SKRIPSI_EXTRACTED.txt"
    
    print("Membaca file SKRIPSI.docx...")
    content = read_docx(skripsi_path)
    
    if content:
        print(f"\nBerhasil membaca dokumen!")
        print(f"Total Paragraphs: {content['total_paragraphs']}")
        print(f"Total Tables: {content['total_tables']}")
        
        # Tampilkan beberapa paragraf pertama
        print("\n" + "=" * 80)
        print("PREVIEW ISI DOKUMEN (10 paragraf pertama):")
        print("=" * 80)
        for i, para in enumerate(content['paragraphs'][:10], 1):
            print(f"\n[{i}] {para['style']}:")
            print(para['text'][:200] + "..." if len(para['text']) > 200 else para['text'])
        
        # Simpan ke file text
        print(f"\nMenyimpan konten lengkap ke: {output_path}")
        save_to_text(content, output_path)
        print("Selesai!")
    else:
        print("Gagal membaca file.")
