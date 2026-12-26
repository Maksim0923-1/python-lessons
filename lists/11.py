header = input()
n = int(header[:4])
total = int(header[4:])
actual = 0
errors = []

for i in range(1, n + 1):
    line = input()
    price = int(line[:7])
    quantity = int(line[8:12])
    cost = int(line[13:])
    actual += price * quantity
    if cost != price * quantity:
        errors.append(i)

print(total - actual)
if errors:
    print(*errors)
