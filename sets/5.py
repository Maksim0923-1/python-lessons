m = int(input())
n = int(input())
k = int(input())
seen = set()
twice = set()

for i in range(m + n + k):
    name = input()
    if name in twice:
        twice.remove(name)
    elif name in seen:
        twice.add(name)
    else:
        seen.add(name)

if twice:
    print(len(twice))
else:
    print('NO')
