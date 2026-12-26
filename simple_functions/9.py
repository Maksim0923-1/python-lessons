a = int(input())
b = int(input())
c = int(input())

tallest = max(a, b, c)
shortest = min(a, b, c)
middle = a + b + c - tallest - shortest

print(tallest)
print(middle)
print(shortest)
