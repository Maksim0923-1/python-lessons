import random


def make_bingo():
    numbers = random.sample(range(1, 76), 24)
    numbers.insert(12, 0)
    rows = []
    for i in range(0, 25, 5):
        rows.append(tuple(numbers[i:i + 5]))
    return tuple(rows)
