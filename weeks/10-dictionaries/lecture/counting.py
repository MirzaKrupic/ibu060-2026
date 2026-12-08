tally = {}
for c in ["red", "blue", "red"]:
    tally[c] = tally.get(c, 0) + 1
print(tally)
