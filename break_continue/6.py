total = 0
count = 0

while True:
    number = int(input())
    if number == 0:
        break
    total += number
    count += 1
    if total == 10:
        print(count)
        break
