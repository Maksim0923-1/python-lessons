n = int(input())
birthdays = {}

for i in range(n):
    name, day, month = input().split()
    if month not in birthdays:
        birthdays[month] = []
    birthdays[month].append(name)

m = int(input())
for i in range(m):
    month = input()
    names = birthdays.get(month, [])
    print(' '.join(sorted(names)))
