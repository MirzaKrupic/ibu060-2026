line = "pizza;pasta;salad"
dishes = line.split(";")
print(dishes)
print(len(dishes))
print(" | ".join(dishes))

date = "2026-11-30"
parts = date.split("-")
print(parts)
print(int(parts[1]) + 1)
