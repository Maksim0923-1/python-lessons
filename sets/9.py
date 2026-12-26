m = int(input())
products = set()

for i in range(m):
    products.add(input())

n = int(input())
for i in range(n):
    recipe = input()
    count = int(input())
    ingredients = set()
    for j in range(count):
        ingredients.add(input())

    if ingredients <= products:
        print(recipe)
