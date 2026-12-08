sales = []
for day in range(6):
    sales.append(int(input("Sales: ")))
print("Total:", sum(sales))
print("Best:", max(sales))
