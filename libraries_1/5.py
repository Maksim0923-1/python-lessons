from datetime import datetime
from math import pi, sin

birth = datetime.strptime(input(), '%d.%m.%Y')
today = datetime.strptime(input(), '%d.%m.%Y')
days = (today - birth).days

for period in (23, 28, 33):
    value = sin(2 * pi * days / period) * 100
    print(round(value, 2))
