def receipt(lines):
    items = 0
    total = 0
    for name, price, quantity in lines:
        items += quantity
        total += price * quantity
    return items, total


bill = [("tea", 3, 2), ("cake", 4, 1)]
print(receipt(bill))
print(receipt([("pen", 2, 5)]))
print(receipt([]))
