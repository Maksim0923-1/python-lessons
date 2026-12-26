n = int(input())
war = 'Евразия'
peace = 'Остазия'

for i in range(n):
    command = input()
    if command == 'Меняем':
        war, peace = peace, war
    elif command == 'С кем война?':
        print(war)
    elif command == 'С кем мир?':
        print(peace)
