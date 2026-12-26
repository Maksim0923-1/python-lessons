login = input()
allowed = 'abcdefghijklmnopqrstuvwxyz0123456789_'

for symbol in login:
    if symbol not in allowed:
        print('Неверный символ:', symbol)
        break
else:
    print('OK')
