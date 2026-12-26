n = int(input())
total = 0

for i in range(n):
    number = int(input())
    if i % 2 == 0:
        total += number
    else:
        total -= number

print(total)
