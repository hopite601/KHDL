from pathlib import Path
from PyPDF2 import PdfReader

p = Path(r'C:/Users/DELL/Downloads/L1-DS-overview-vi (1).pdf')
reader = PdfReader(str(p))
print('pages', len(reader.pages))
for i in range(min(10, len(reader.pages))):
    text = reader.pages[i].extract_text() or ''
    print('--- PAGE', i + 1, '---')
    print(text[:2000])
    print()
