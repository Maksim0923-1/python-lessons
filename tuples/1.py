n = int(input())
numbers = []

for i in range(n):
    numbers.append(int(input()))

target = int(input())
found = False

for i in range(n):
    for j in range(i + 1, n):
        if numbers[i] * numbers[j] == target:
            found = True
            break
    if found:
        break

if found:
    print('ДА')
else:
    print('НЕТ')
