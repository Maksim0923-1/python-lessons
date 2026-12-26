n = int(input())
soldiers = []

for i in range(n):
    soldiers.append(input())

k = int(input())
m = int(input())

for i in range(m):
    if len(soldiers) < k:
        break
    del soldiers[k - 1::k]

for name in soldiers:
    print(name)
