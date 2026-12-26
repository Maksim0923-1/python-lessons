n = int(input())
lines = []

for i in range(n):
    lines.append(input())

count = int(input())
queries = []
for i in range(count):
    queries.append(input())

for line in lines:
    for query in queries:
        if query not in line:
            break
    else:
        print(line)
