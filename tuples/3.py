n = int(input())
lines = []

for i in range(n):
    lines.append(input())

lines.sort()
for line in lines:
    print(line)
