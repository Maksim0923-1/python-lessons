letter = input()
words = input().split()

for word in words:
    if letter in word.lower():
        print(word)
