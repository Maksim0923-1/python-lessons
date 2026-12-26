number = 0
first = -1

while True:
    line = input()
    if line == 'СТОП':
        break
    number += 1
    if 'Кот' in line or 'кот' in line:
        first = number
        break

print(first)
