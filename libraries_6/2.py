import numpy as np


def snake(rows, cols):
    field = np.arange(1, rows * cols + 1).reshape(rows, cols)
    field[1::2] = field[1::2, ::-1]
    return field
