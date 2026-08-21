# -*- coding: utf-8 -*-
"""
Script untuk membaca dan ekstrak BAB 4.2 dari file SKRIPSI.docx
"""

from docx import Document

def extract_section_4_2(docx_path):
    """Extract section 4.2 from thesis document"""
    doc = Document(docx_path)
    
    in_section_4_2 = False
    section_content = []
    
    for para in doc.paragraphs:
        text = para.text.strip()
        
        # Check if we've reached section 4.2
        if '4.2' in text and ('Hasil' in text or 'hasil' in text):
            in_section_4_2 = True
            section_content.append(f"\n{'='*80}")
            section_content.append(f"SECTION FOUND: {text}")
            section_content.append(f"{'='*80}\n")
        
        # Check if we've reached section 4.3 or next major section
        elif in_section_4_2 and ('4.3' in text or '4.4' in text or 'BAB V' in text or 'BAB 5' in text):
            section_content.append(f"\n{'='*80}")
            section_content.append(f"SECTION ENDED (reached: {text})")
            section_content.append(f"{'='*80}\n")
            break
        
        # Collect content if we're in section 4.2
        if in_section_4_2:
            if text:
                section_content.append(text)
            else:
                section_content.append("")  # Preserve blank lines
    
    # Also extract tables
    print("\n" + "="*80)
    print("TABLES IN DOCUMENT:")
    print("="*80)
    
    for i, table in enumerate(doc.tables, 1):
        print(f"\nTable {i}:")
        print("-" * 80)
        
        for row in table.rows:
            cells = [cell.text.strip() for cell in row.cells]
            print(" | ".join(cells))
        print("-" * 80)
    
    return "\n".join(section_content)

if __name__ == '__main__':
    docx_path = 'SKRIPSI.docx'
    
    try:
        content = extract_section_4_2(docx_path)
        
        # Save to text file
        with open('BAB_4_2_EXTRACTED.txt', 'w', encoding='utf-8') as f:
            f.write(content)
        
        print("\n✓ Section 4.2 extracted to BAB_4_2_EXTRACTED.txt")
        print("\n" + "="*80)
        print("PREVIEW OF SECTION 4.2:")
        print("="*80)
        print(content[:2000] + "..." if len(content) > 2000 else content)
        
    except Exception as e:
        print(f"Error: {e}")
        import traceback
        traceback.print_exc()
