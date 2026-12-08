stock = {"pen": 4, "ink": 2}
stock["pen"] = stock["pen"] + 3
print(stock["pen"])

d = {"a": 1, "b": 2}
d["c"] = 3
d["a"] = 10
print(len(d), d["a"])

ages = {"Ana": 20, "Eli": 22}
for name in ages:
    print(name)

p = {"x": 1, "y": 2}
print(p.get("z", 0))
print("x" in p)

pts = {"a": 3, "b": 5}
total = 0
for v in pts.values():
    total += v
print(total)
