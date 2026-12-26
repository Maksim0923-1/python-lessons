text = input().lower().replace(' ', '')
best = ''
maximum = 0

for symbol in sorted(set(text)):
    count = text.count(symbol)
    if count > maximum:
        maximum = count
        best = symbol

print(best)
