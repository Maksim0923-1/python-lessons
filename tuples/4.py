n = int(input())
lines = []

for i in range(n):
    line = input()
    lines.append((len(line), line))

lines.sort()
for length, line in lines:
    print(line)
