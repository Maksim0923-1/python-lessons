print(*[n ** 2 for n in [int(x) for x in input().split()]
        if n % 2 == 1 and n ** 2 % 10 != 9])
