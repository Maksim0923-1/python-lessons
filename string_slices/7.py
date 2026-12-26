n = int(input())

for i in range(1, n + 1):
    line = input()
    for j in range(len(line) - 2):
        if line[j:j + 3] == 'кот':
            print(i, j + 1)
            break
