shift = int(input())
message = input()
result = ''

for letter in message:
    if 'А' <= letter <= 'Я':
        start = ord('А')
    elif 'а' <= letter <= 'я':
        start = ord('а')
    else:
        result += letter
        continue

    position = (ord(letter) - start + shift) % 32
    result += chr(start + position)

print(result)
