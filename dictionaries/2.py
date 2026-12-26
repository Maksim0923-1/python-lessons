n = int(input())
phones = {}

for i in range(n):
    phone, name = input().split()
    if name not in phones:
        phones[name] = []
    phones[name].append(phone)

m = int(input())
for i in range(m):
    name = input()
    if name in phones:
        print(' '.join(phones[name]))
    else:
        print('Нет в телефонной книге')
