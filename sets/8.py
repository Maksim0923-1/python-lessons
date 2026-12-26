n = int(input())
names = set()
repeated = set()

for i in range(n):
    name = input()
    if name in names:
        repeated.add(name)
    names.add(name)

print(n - len(names - repeated))
