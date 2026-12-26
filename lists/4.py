n = int(input())
parts = []

for i in range(n):
    parts.append(input())

count = int(input())
for i in range(count):
    number = int(input())
    print(parts[number - 1])
