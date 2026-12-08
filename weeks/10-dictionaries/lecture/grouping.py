groups = {}
for w in ["cat", "ox", "dog"]:
    if len(w) not in groups:
        groups[len(w)] = []
    groups[len(w)].append(w)
print(groups)
