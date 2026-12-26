import sys


def gematria(word):
    total = 0
    for letter in word.upper():
        total += ord(letter) - ord('A') + 1
    return total


words = [line.strip() for line in sys.stdin if line.strip()]
for word in sorted(words, key=lambda word: (gematria(word), word)):
    print(word)
