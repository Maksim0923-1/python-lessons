items = []
receipt_number = 0


def add_item(item_name, item_cost):
    items.append((item_name, item_cost))


def print_receipt():
    global receipt_number
    if not items:
        return

    receipt_number += 1
    print(f'Чек {receipt_number}. Всего предметов: {len(items)}')
    total = 0
    for name, cost in items:
        print(name, '-', cost)
        total += cost
    print('Итого:', total)
    print('-----')
    items.clear()
