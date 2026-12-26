from docxtpl import DocxTemplate


def create_training_sheet(class_name, subject_name, tpl_name='tpl.docx', *students):
    document = DocxTemplate(tpl_name)
    marks = []
    for i, (fio, mark) in enumerate(sorted(students), 1):
        marks.append({'num': i, 'fio': fio, 'mark': mark})
    document.render({'class_name': class_name, 'subject_name': subject_name, 'marks': marks})
    document.save('res.docx')
