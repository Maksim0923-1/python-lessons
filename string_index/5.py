previous = input()

while True:
    word = input()
    if previous[-1] != word[0]:
        print(word)
        break
    previous = word
