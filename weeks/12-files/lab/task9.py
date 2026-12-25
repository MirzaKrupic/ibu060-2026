counts = {}
with open("speech.txt") as file:
    for word in file.read().split():
        counts[word] = counts.get(word, 0) + 1
with open("counts.txt", "w") as file:
    for word in sorted(counts):
        file.write(word + " " + str(counts[word]) + "\n")
print("Different words:", len(counts))
