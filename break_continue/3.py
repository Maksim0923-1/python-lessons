first = -1
number = 0
line = input()

while line != 'СТОП':
    number += 1
    if first == -1 and ('Кот' in line or 'кот' in line):
        first = number
    line = input()

print(first)
