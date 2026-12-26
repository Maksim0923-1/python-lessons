n = int(input())
numbers = []

for i in range(n):
    numbers.append(int(input()))

p = int(input())
q = int(input())
print(sum(numbers[p - 1:q]))
