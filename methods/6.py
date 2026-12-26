words = input().upper().split()
result = []

for word in words:
    result.append('-'.join(word))

print(' '.join(result))
