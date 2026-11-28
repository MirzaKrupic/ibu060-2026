import math

items = int(input("Items: "))
size = int(input("Box size: "))
print("Boxes:", math.ceil(items / size))
