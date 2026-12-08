sentence = input("Sentence: ")

groups = {}
for word in sentence.split():
    size = len(word)
    if size not in groups:
        groups[size] = []
    groups[size].append(word)

for size in sorted(groups):
    print(size, " ".join(groups[size]))
