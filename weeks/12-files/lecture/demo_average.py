total = 0
count = 0
best = 0
with open("scores.txt") as f:
    for line in f:
        score = int(line)
        total = total + score
        count = count + 1
        if score > best:
            best = score

print("Average:", round(total / count, 2))
print("Best:", best)
