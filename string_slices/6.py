limit = int(input())
n = int(input())

for i in range(n):
    title = input()
    if len(title) <= limit:
        print(title)
    elif limit <= 3:
        print('.' * limit)
    else:
        print(title[:limit - 3] + '...')
