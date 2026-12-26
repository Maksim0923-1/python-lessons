n = int(input()[1:])

for i in range(n):
    line = input()
    code = line.split('#')[0]
    print(code.rstrip())
