import sys, subprocess
from pathlib import Path

base = Path(r'c:\Users\mdhavala\Downloads\P4')
files = [
    'P4.docx','Snappy GUI Anyone_.docx','P4_tutorial.pptx','P4_tutorial (1).pptx',
    'P4 sample code links.docx','P4_research_madhu.txt','p4-cheat-sheet.pdf','P4-deeper-dive.pptx','P4_Summary_Understanding.md'
]
for pkg in ['python-docx','python-pptx','pypdf']:
    try:
        __import__({'python-docx':'docx','python-pptx':'pptx','pypdf':'pypdf'}[pkg])
    except Exception:
        subprocess.check_call([sys.executable,'-m','pip','install',pkg,'-q'])

from docx import Document
from pptx import Presentation
from pypdf import PdfReader

out = {}
for fn in files:
    p = base / fn
    if not p.exists():
        continue
    text = ''
    low = fn.lower()
    if low.endswith('.txt') or low.endswith('.md'):
        text = p.read_text(encoding='utf-8', errors='ignore')
    elif low.endswith('.docx'):
        d = Document(str(p))
        text = '\n'.join([para.text for para in d.paragraphs if para.text])
    elif low.endswith('.pptx'):
        prs = Presentation(str(p))
        chunks = []
        for i, slide in enumerate(prs.slides, 1):
            ss = []
            for sh in slide.shapes:
                if hasattr(sh, 'text') and sh.text:
                    t = sh.text.strip()
                    if t:
                        ss.append(t)
            if ss:
                chunks.append(f'## Slide {i}\n' + '\n'.join(ss))
        text = '\n\n'.join(chunks)
    elif low.endswith('.pdf'):
        r = PdfReader(str(p))
        pages = []
        for i, pg in enumerate(r.pages, 1):
            t = pg.extract_text() or ''
            if t.strip():
                pages.append(f'## Page {i}\n' + t)
        text = '\n\n'.join(pages)
    out[fn] = text

ext_dir = base / '_extracted_notes'
ext_dir.mkdir(exist_ok=True)
for fn, tx in out.items():
    (ext_dir / (fn + '.txt')).write_text(tx, encoding='utf-8', errors='ignore')

print('EXTRACTED_FILES')
for fn, tx in out.items():
    print(f'{fn}\tchars={len(tx)}')
