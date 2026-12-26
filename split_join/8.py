url = input()
key = input()
query = url.split('?')[1].split('#')[0]

for pair in query.split('&'):
    name, value = pair.split('=')
    if name == key:
        print(value)
        break
