def invitation(name, date, email, place='Екатеринбурге'):
    return (f'To: {email}\n'
            f'Здравствуйте, {name}!\n'
            f'Были бы рады видеть вас на встрече начинающих программистов '
            f'в {place}, которая пройдет {date}.')


print(invitation(name='Иван', date='15 января', email='ivan@example.com'))
print(invitation(name='Анна', date='20 января', email='anna@example.com',
                 place='Перми'))
