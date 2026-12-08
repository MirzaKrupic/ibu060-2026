tally = {}
for c in "aba":
    tally[c] = tally.get(c, 0) + 1
print(tally)

d = {"a": 1}
if "b" in d:
    del d["b"]
print(d)

grades = {"Ana": 90, "Eli": 70}
if 90 in grades.values():
    print("Someone got 90")
