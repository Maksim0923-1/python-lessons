m = int(input())
n = int(input())
english = set()
german = set()

for i in range(m):
    english.add(input())
for i in range(n):
    german.add(input())

single = english ^ german
if single:
    print(len(single))
else:
    print('NO')
