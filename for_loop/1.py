days = 0
temperature = float(input())

while temperature < 22:
    days += 1
    temperature = float(input())

print(days // 7)
