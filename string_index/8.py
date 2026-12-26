n = int(input())

while n <= 1000000000:
    digit = int(str(n)[0])
    if digit == 1:
        break
    n *= digit

print(n)
