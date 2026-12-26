words = input().split()
quoted = ['"' + word + '"' for word in words]
print('[' + ', '.join(quoted) + ']')
