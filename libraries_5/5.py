import re
from docx import Document


def markdown_to_docx(text):
    lines = text.splitlines()
    document = Document()
    document.add_heading(lines[0], 0)
    for line in lines[1:]:
        line = line.strip()
        if re.match(r'^#{1,6} ', line):
            hashes, title = line.split(' ', 1)
            document.add_heading(title, len(hashes))
        elif line.startswith(('- ', '* ', '+ ')):
            document.add_paragraph(line[2:], 'List Bullet')
        elif re.match(r'^\d+\. ', line):
            document.add_paragraph(line.split(' ', 1)[1], 'List Number')
        else:
            run = document.add_paragraph().add_run()
            for mark in ('***', '___', '**_', '_**', '*__', '__*', '**', '__', '*', '_'):
                if line.startswith(mark) and line.endswith(mark[::-1]) and len(line) > 2 * len(mark):
                    run.bold = len(mark) >= 2
                    run.italic = len(mark) != 2
                    line = line[len(mark):-len(mark)]
                    break
            run.text = line
    document.save('res.docx')
