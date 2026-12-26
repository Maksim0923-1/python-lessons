def hello(name):
    print(f'Здравствуйте, {name}! Вашу карту ищут...')


def search_card(name):
    if name in base:
        number = base.index(name) + 1
        print(f'Ваша карта с номером {number} найдена')
    else:
        print('Ваша карта не найдена')
