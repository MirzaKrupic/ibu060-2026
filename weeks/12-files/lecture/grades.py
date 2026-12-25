total = 0
count = 0
best = 0
best_name = ""
with open("grades.txt") as f:
    for line in f:
        name, score = line.split()
        score = int(score)
        total = total + score
        count = count + 1
        if score > best:
            best = score
            best_name = name

print("Students:", count)
print("Average:", total / count)
print("Best:", best_name, best)
