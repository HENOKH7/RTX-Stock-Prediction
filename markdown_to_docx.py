"""
Script konversi Markdown ke DOCX tanpa Pandoc
"""
from docx import Document
from docx.shared import Pt, Inches, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.style import WD_STYLE_TYPE
import re

def convert_md_to_docx(md_file, docx_file):
    """Konversi Markdown ke DOCX"""
    doc = Document()
    
    # Set default font
    style = doc.styles['Normal']
    font = style.font
    font.name = 'Times New Roman'
    font.size = Pt(12)
    
    # Baca file markdown
    with open(md_file, 'r', encoding='utf-8') as f:
        lines = f.readlines()
    
    print(f"Membaca {len(lines)} baris dari {md_file}...")
    
    in_code_block = False
    code_lines = []
    table_lines = []
    in_table = False
    
    for i, line in enumerate(lines):
        # Code block
        if line.strip().startswith('```'):
            if in_code_block:
                # End code block
                code_text = '\n'.join(code_lines)
                p = doc.add_paragraph(code_text)
                p.style = 'No Spacing'
                p_format = p.paragraph_format
                p_format.left_indent = Inches(0.5)
                for run in p.runs:
                    run.font.name = 'Courier New'
                    run.font.size = Pt(10)
                code_lines = []
                in_code_block = False
            else:
                in_code_block = True
            continue
        
        if in_code_block:
            code_lines.append(line.rstrip())
            continue
        
        # Table detection
        if '|' in line and not line.strip().startswith('#'):
            if not in_table:
                in_table = True
                table_lines = []
            table_lines.append(line)
            continue
        elif in_table:
            # Process accumulated table
            if len(table_lines) > 2:
                create_table(doc, table_lines)
            table_lines = []
            in_table = False
        
        # Headers
        if line.startswith('# '):
            doc.add_heading(line[2:].strip(), level=1)
        elif line.startswith('## '):
            doc.add_heading(line[3:].strip(), level=2)
        elif line.startswith('### '):
            doc.add_heading(line[4:].strip(), level=3)
        elif line.startswith('#### '):
            doc.add_heading(line[5:].strip(), level=4)
        
        # Bold/Italic
        elif '**' in line or '*' in line or '_' in line:
            p = doc.add_paragraph()
            add_formatted_text(p, line)
        
        # Lists
        elif line.strip().startswith('- ') or line.strip().startswith('* '):
            text = line.strip()[2:]
            p = doc.add_paragraph(text, style='List Bullet')
        
        elif re.match(r'^\d+\.\s', line.strip()):
            text = re.sub(r'^\d+\.\s', '', line.strip())
            p = doc.add_paragraph(text, style='List Number')
        
        # Regular paragraph
        elif line.strip():
            p = doc.add_paragraph(line.strip())
    
    # Process remaining table
    if in_table and len(table_lines) > 2:
        create_table(doc, table_lines)
    
    # Save
    doc.save(docx_file)
    print(f"Berhasil menyimpan {docx_file}")

def add_formatted_text(paragraph, text):
    """Add text with bold/italic formatting"""
    # Simple regex untuk **bold** dan *italic*
    parts = re.split(r'(\*\*.*?\*\*|\*.*?\*|_.*?_)', text)
    
    for part in parts:
        if not part:
            continue
        
        if part.startswith('**') and part.endswith('**'):
            run = paragraph.add_run(part[2:-2])
            run.bold = True
        elif part.startswith('*') and part.endswith('*'):
            run = paragraph.add_run(part[1:-1])
            run.italic = True
        elif part.startswith('_') and part.endswith('_'):
            run = paragraph.add_run(part[1:-1])
            run.italic = True
        else:
            paragraph.add_run(part)

def create_table(doc, lines):
    """Create table from markdown lines"""
    # Parse table
    rows = []
    for line in lines:
        if '---' in line or '===' in line:  # Skip separator
            continue
        cells = [cell.strip() for cell in line.split('|')]
        cells = [c for c in cells if c]  # Remove empty
        if cells:
            rows.append(cells)
    
    if len(rows) < 2:
        return
    
    # Create table
    table = doc.add_table(rows=len(rows), cols=len(rows[0]))
    table.style = 'Light Grid Accent 1'
    
    # Fill cells
    for i, row_data in enumerate(rows):
        for j, cell_text in enumerate(row_data):
            if j < len(table.rows[i].cells):
                table.rows[i].cells[j].text = cell_text
                # Header row bold
                if i == 0:
                    for paragraph in table.rows[i].cells[j].paragraphs:
                        for run in paragraph.runs:
                            run.bold = True

# Run conversion
if __name__ == "__main__":
    convert_md_to_docx(
        "BAB_IV_TEMPLATE_LENGKAP.md",
        "BAB_IV_HASIL_DAN_PEMBAHASAN.docx"
    )
