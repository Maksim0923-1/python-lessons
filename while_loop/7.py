left = 1
right = 1000
answer = ''

while left <= right and answer != '=':
    guess = (left + right) // 2
    print(guess)
    answer = input()

    if answer == '>':
        right = guess - 1
    elif answer == '<':
        left = guess + 1
