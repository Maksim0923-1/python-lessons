m = int(input())
dishes = set()

for i in range(m):
    dishes.add(input())

days = int(input())
for i in range(days):
    count = int(input())
    for j in range(count):
        dishes.discard(input())

for dish in dishes:
    print(dish)
