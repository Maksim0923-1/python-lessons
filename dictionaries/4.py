n = int(input())
areas = {}

for i in range(n):
    x, y = [int(number) for number in input().split()]
    area = (x // 10, y // 10)
    areas[area] = areas.get(area, 0) + 1

print(max(areas.values()))
