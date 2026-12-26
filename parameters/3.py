numbers = [4, 1, 3, 2]

# sorted() создаёт новый список, исходный порядок сохраняется.
ordered = sorted(numbers)
print('Исходный список:', numbers)
print('Новый список:', ordered)

# sort() меняет порядок элементов в самом списке numbers.
numbers.sort()
print('После sort():', numbers)
