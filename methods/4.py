numbers = [int(x) for x in input().split()]
m, k = [int(x) for x in input().split()]
squares = [x ** 2 for x in numbers[m:k + 1]]
print(sum(squares))
