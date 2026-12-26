results = input()
count = 0
longest = 0

for coin in results:
    if coin == 'о':
        count += 1
        longest = max(longest, count)
    else:
        count = 0

print(longest)
