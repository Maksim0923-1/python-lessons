def print_average(arr):
    if arr:
        print(sum(arr) / len(arr))
    else:
        print(0)


def print_median(arr):
    numbers = sorted(arr)
    middle = len(numbers) // 2
    if len(numbers) % 2 == 1:
        print(numbers[middle])
    else:
        print((numbers[middle - 1] + numbers[middle]) / 2)


def print_statistics(arr):
    print(len(arr))
    print_average(arr)
    if not arr:
        print(0)
        print(0)
        print(0)
    elif len(arr) == 1:
        for i in range(3):
            print(float(arr[0]))
    else:
        print(min(arr))
        print(max(arr))
        print_median(arr)
