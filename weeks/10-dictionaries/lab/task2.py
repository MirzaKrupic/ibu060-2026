prices = {"coffee": 3, "tea": 2, "cake": 4, "juice": 3}

item = input("Item: ")
quantity = int(input("Quantity: "))
if item in prices:
    print("Total:", prices[item] * quantity)
else:
    print("Unknown item")
