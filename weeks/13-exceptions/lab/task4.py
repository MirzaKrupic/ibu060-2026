prices = {"coffee": 3, "juice": 4, "sandwich": 6}
item = input("Item: ")
try:
    print("Price:", prices[item])
except KeyError:
    print("No such item")
