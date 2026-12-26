import numpy as np


def super_sort(rows, cols):
    a = np.random.randint(1, 101, (rows, cols))
    b = np.sort(a, axis=0)
    b[:, 1::2] = b[::-1, 1::2]
    return a, b
