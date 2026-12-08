words = []
for i in range(6):
    words.append(input("Word: "))
unique = []
for w in words:
    if w not in unique:
        unique.append(w)
print(unique)
