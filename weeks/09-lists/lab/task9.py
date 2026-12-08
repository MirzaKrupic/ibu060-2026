stock = []
for i in range(4):
    stock.append(input("In stock: "))
for i in range(3):
    item = input("Wanted: ")
    if item in stock:
        print(item, "is available")
    else:
        print(item, "is sold out")
