first = set()
second = set()

line = input()
while line != '':
    first.add(int(line))
    line = input()

line = input()
while line != '':
    second.add(int(line))
    line = input()

common = first & second
if common:
    for number in common:
        print(number)
else:
    print('EMPTY')
