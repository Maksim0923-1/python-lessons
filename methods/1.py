n = int(input())

for i in range(1, n + 1):
    line = input()
    position = line.find('кот')
    if position != -1:
        print(i, position + 1)
