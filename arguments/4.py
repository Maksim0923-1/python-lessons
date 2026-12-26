def partial_sums(*numbers):
    result = [0]
    total = 0
    for number in numbers:
        total += number
        result.append(total)
    return result
