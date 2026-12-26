n = int(input())
cities = set()

for i in range(n):
    cities.add(input())

city = input()
if city in cities:
    print('TRY ANOTHER')
else:
    print('OK')
