def ask_password(login, password, success, failure):
    vowels = 'aeiouy'
    first = [c for c in login.lower() if c not in vowels]
    second = [c for c in password.lower() if c not in vowels]
    count = len(password) - len(second)

    if count != 3 and first != second:
        failure(login, 'Everything is wrong')
    elif count != 3:
        failure(login, 'Wrong number of vowels')
    elif first != second:
        failure(login, 'Wrong consonants')
    else:
        success(login)


def main(login, password):
    def success(name):
        print(f'Привет, {name}!')

    def failure(name, error):
        print(f'Кто-то пытался притвориться пользователем {name}, '
              f'но в пароле допустил ошибку: {error.upper()}')

    ask_password(login, password, success, failure)
