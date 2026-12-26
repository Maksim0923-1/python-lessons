n = int(input())

for i in range(n):
    line = input()
    if line[:4] == '####':
        continue
    if line[:2] == '%%':
        line = line[2:]
    print(line)
