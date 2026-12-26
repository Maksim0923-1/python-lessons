from openpyxl import Workbook


def export_check(text):
    book = Workbook()
    sheet = book.active
    for i, line in enumerate(text.splitlines(), 1):
        name, price, count = line.split('\t')
        sheet.append([name, float(price), int(count), f'=B{i}*C{i}'])
    total = f'=SUM(D1:D{sheet.max_row})'
    sheet.append(['Итого', None, None, total])
    book.save('res.xlsx')
