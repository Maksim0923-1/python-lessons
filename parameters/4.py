def continue_fibonacci_sequence(sequence, n):
    for i in range(n):
        next_element = sequence[-1] + sequence[-2]
        # Сложение списков создавало новый список внутри функции.
        # append добавляет число в переданный список.
        sequence.append(next_element)
