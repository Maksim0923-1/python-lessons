password = input()
repeat = input()

while len(password) < 8 or '123' in password or password != repeat:
    if len(password) < 8:
        print('Короткий!')
    elif '123' in password:
        print('Простой!')
    else:
        print('Различаются.')

    password = input()
    repeat = input()

print('OK')
