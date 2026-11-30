items = []
for i in range(4):
    items.append(input("Item: "))
print(sorted(items))

remove = input("Remove: ")
if remove in items:
    items.remove(remove)
print("Items left:", len(items))
