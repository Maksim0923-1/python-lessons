count = 0
first = -1
number = 0

while True:
    line = input()
    if line == 'СТОП':
        break
    number += 1
    if 'Кот' not in line and 'кот' not in line:
        continue
    count += 1
    if first == -1:
        first = number

print(count, first)
