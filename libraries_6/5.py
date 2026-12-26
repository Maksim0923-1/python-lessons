def queens(size):
    positions = []

    def place(row):
        if row == size:
            print(*positions, sep='')
            return
        for col in range(1, size + 1):
            if col in positions:
                continue
            for i in range(row):
                if abs(positions[i] - col) == row - i:
                    break
            else:
                positions.append(col)
                place(row + 1)
                positions.pop()

    place(0)
