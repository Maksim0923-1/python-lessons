n = int(input())
savings = []

for i in range(n):
    savings.append(int(input()))

for amount in savings:
    print(amount)

print()
for amount in savings:
    print(amount * 3)
