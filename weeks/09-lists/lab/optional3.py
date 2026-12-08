line = input("Line: ")
words = line.split()
lengths = []
for w in words:
    lengths.append(len(w))
print(lengths)
