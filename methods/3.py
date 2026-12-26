numbers = [int(x) for x in input().split()]
m, k = [int(x) for x in input().split()]
print(sum(numbers[m:k + 1]))
