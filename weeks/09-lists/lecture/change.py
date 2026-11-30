bag = ["tea", "jam", "rye"]
bag[1] = "oat"
bag.append("fig")
bag.insert(0, "yam")
bag.extend(["nut", "pea"])
print(bag)

bag.remove("tea")
last = bag.pop()
del bag[0]
print(bag)
print(last)
