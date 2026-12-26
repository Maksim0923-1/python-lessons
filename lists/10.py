n = int(input())
allowed = []

for i in range(n):
    allowed.append(input())

count = int(input())
for i in range(count):
    query = input()
    if query in allowed:
        print(query)
