import sys

days = 0

for line in sys.stdin:
    temperature = float(line)
    if temperature >= 22:
        break
    days += 1

print(days // 7)
