message = input()

for i in range(len(message)):
    if i > 0:
        print(', ', end='')
    print(ord(message[i]), end='')

print()
