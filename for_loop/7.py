n = int(input())
count = 0

for i in range(1, n + 1):
    if n % i == 0:
        if count > 0:
            print(' ', end='')
        print(i, end='')
        count += 1

print()
if count == 2:
    print('ПРОСТОЕ')
else:
    print('НЕТ')
