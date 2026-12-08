totals = {}

for i in range(4):
    category = input("Category: ")
    amount = int(input("Amount: "))
    totals[category] = totals.get(category, 0) + amount

for category in totals:
    print(category, totals[category])
