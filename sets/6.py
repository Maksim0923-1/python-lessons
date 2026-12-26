m = int(input())
n = int(input())
books = set()

for i in range(m):
    books.add(input())

for i in range(n):
    title = input()
    if title in books:
        print('YES')
    else:
        print('NO')
