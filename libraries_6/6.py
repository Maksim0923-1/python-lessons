import numpy as np


def generation(line):
    cells = np.array(list(line), dtype=int)
    for i in range(9):
        left = np.roll(cells, 1)
        right = np.roll(cells, -1)
        cells = left ^ (cells | right)
    return ''.join(cells.astype(str))
