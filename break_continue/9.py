n = int(input())
found = False

for i in range(n):
    line = input()
    if 'Пёс' in line or 'пёс' in line:
        found = False
    elif 'Кот' in line or 'кот' in line:
        found = True

if found:
    print('МЯУ')
else:
    print('НЕТ')
