import re
import sys
from docx import Document


def add_text(paragraph, line):
    bold = italic = False
    for part in re.split(r'(\*\*\*|___|\*\*|__|\*|_)', line):
        if part in ('***', '___'):
            bold = not bold
            italic = not italic
        elif part in ('**', '__'):
            bold = not bold
        elif part in ('*', '_'):
            italic = not italic
        elif part:
            run = paragraph.add_run(part)
            run.bold = bold
            run.italic = italic


title = input()
document = Document()
document.add_heading(title, 0)
previous = title
for line in sys.stdin:
    line = line.strip()
    if not line:
        if not previous:
            document.add_paragraph()
    elif re.match(r'^#{1,6} ', line):
        hashes, heading = line.split(' ', 1)
        document.add_heading(heading, len(hashes))
    elif line.startswith(('- ', '* ', '+ ')):
        add_text(document.add_paragraph(style='List Bullet'), line[2:])
    elif re.match(r'^\d+\. ', line):
        add_text(document.add_paragraph(style='List Number'), line.split(' ', 1)[1])
    else:
        add_text(document.add_paragraph(), line)
    previous = line
document.save(title + '.docx')
