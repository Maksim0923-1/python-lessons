text = input().lower()
maximum = 0

for symbol in set(text):
    maximum = max(maximum, text.count(symbol))

print(maximum)
