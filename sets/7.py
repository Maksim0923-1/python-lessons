lessons = int(input())

for i in range(lessons):
    n = int(input())
    present = set()
    for j in range(n):
        present.add(input())

    if i == 0:
        common = present
    else:
        common &= present

for name in common:
    print(name)
