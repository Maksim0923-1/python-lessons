def count_food(days):
    total = 0
    for day in days:
        total += daily_food[day - 1]
    return total
