import sys
from docx import Document

place = input().strip()
time = input().strip()
document = Document()
for i, line in enumerate(sys.stdin):
    if i:
        document.add_page_break()
    document.add_heading('Приглашение', 0)
    document.add_paragraph(f'Дорогая {line.strip()}!')
    document.add_paragraph('Приглашаем тебя на праздник в честь 8 Марта!')
    document.add_paragraph(place)
    document.add_paragraph(time)
document.save('res.docx')
