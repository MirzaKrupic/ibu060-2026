stock = {"pens": 10, "notebooks": 5, "rulers": 2}

item = input("Item: ")
pieces = int(input("Pieces: "))
if item not in stock:
    print("Not sold here")
elif pieces > stock[item]:
    print("Not enough stock")
else:
    stock[item] = stock[item] - pieces
    print("Left:", stock[item])

for name in stock:
    print(name, stock[name])
