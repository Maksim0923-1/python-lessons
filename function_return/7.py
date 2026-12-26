def find_mountain(heights_map):
    row = 0
    column = 0

    for i in range(len(heights_map)):
        for j in range(len(heights_map[i])):
            if heights_map[i][j] > heights_map[row][column]:
                row = i
                column = j

    return row, column
