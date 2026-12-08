morning = {"pizza": 5, "pasta": 3, "salad": 1}
evening = {"pasta": 4, "salad": 2, "soup": 6}

merged = {}
for food in morning:
    merged[food] = morning[food]
for food in evening:
    merged[food] = merged.get(food, 0) + evening[food]

for food in sorted(merged):
    print(food, merged[food])

only_one = []
for food in merged:
    if food not in morning or food not in evening:
        only_one.append(food)
print("Only once:", " ".join(sorted(only_one)))
