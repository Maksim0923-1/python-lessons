n = int(input())
dictionary = {}

for i in range(n):
    word, meaning = input().split(' ', 1)
    dictionary[word] = meaning

m = int(input())
for i in range(m):
    word = input()
    print(dictionary.get(word, 'Нет в словаре'))
