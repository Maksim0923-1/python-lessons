n = int(input())
recipe = []

for i in range(n):
    step = input()
    if 'лук' not in step:
        recipe.append(step)

print(', '.join(recipe))
