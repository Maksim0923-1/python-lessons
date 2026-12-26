n = int(input())
lines = []

for i in range(n):
    lines.append(input())

number = int(input())
result = ''
for line in lines:
    if len(line) >= number:
        result += line[number - 1]

print(result)
