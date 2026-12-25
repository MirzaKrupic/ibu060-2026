counts = {}
with open("weather.txt") as f:
    for word in f.read().split():
        counts[word] = counts.get(word, 0) + 1

print(counts)
