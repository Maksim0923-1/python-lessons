import sys
from openpyxl import Workbook
from openpyxl.chart import PieChart, Reference

book = Workbook()
sheet = book.active
for line in sys.stdin:
    name, value = line.rsplit(maxsplit=1)
    sheet.append([name, int(value)])

chart = PieChart()
chart.add_data(Reference(sheet, min_col=2, min_row=1, max_row=sheet.max_row))
chart.set_categories(Reference(sheet, min_col=1, min_row=1, max_row=sheet.max_row))
sheet.add_chart(chart, 'C3')
book.save('res.xlsx')
