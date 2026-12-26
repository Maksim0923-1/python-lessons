rounds = int(input())

for i in range(rounds):
    cubes = [int(x) for x in input().split()]
    left = 0
    right = len(cubes) - 1
    pyramid = []

    while left <= right:
        if cubes[left] >= cubes[right]:
            cube = cubes[left]
            left += 1
        else:
            cube = cubes[right]
            right -= 1

        if pyramid and cube > pyramid[-1]:
            print('НЕТ')
            break
        pyramid.append(cube)
    else:
        print(*pyramid)
