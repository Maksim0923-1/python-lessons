m = int(input())
n = int(input())
single = set()

for i in range(m + n):
    name = input()
    if name in single:
        single.remove(name)
    else:
        single.add(name)

if single:
    print(len(single))
else:
    print('NO')
