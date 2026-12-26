def ask_password():
    for i in range(3):
        if input() == 'password':
            print('Пароль принят')
            break
    else:
        print('В доступе отказано')
