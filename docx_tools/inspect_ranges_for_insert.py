from docx import Document

DOC_PATH = r"c:\Users\MSI_PKY\OneDrive\Documents\skripsi\Program_Test8\SKRIPSI.docx"
doc = Document(DOC_PATH)

for start,end,title in [(148,170,'BAB II end -> BAB III start'), (184,230,'BAB III middle')]:
    print('\n' + '='*20, title, '='*20)
    for i in range(start,end):
        if i >= len(doc.paragraphs):
            break
        p = doc.paragraphs[i]
        t = p.text.strip().replace('\n',' ')
        if len(t) > 150:
            t = t[:150] + '...'
        print(f"{i:04d} | {p.style.name} | {t}")
