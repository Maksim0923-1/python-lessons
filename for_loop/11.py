n = int(input())
total = 0

for i in range(n):
    iq = int(input())
    if i == 0:
        print(0)
    else:
        average = total / i
        if iq > average:
            print('>')
        elif iq < average:
            print('<')
        else:
            print(0)
    total += iq
