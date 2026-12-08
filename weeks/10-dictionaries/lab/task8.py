prices = {"milk": 2, "bread": 3, "eggs": 4, "apples": 5}

total = 0
item = input("Item: ")
while item != "done":
    if item in prices:
        total = total + prices[item]
    else:
        print("Unknown item:", item)
    item = input("Item: ")
print("Total:", total)
