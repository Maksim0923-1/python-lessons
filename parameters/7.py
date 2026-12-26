def transpose(matrix):
    if not matrix:
        return

    result = []
    for j in range(len(matrix[0])):
        column = []
        for row in matrix:
            column.append(row[j])
        result.append(column)

    matrix[:] = result
