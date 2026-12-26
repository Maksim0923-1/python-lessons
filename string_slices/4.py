n = int(input())
letters = 'ABCDEFGHI'

for row in range(n, 0, -1):
    for letter in letters[:n]:
        print(letter + str(row), end=' ')
    print()
