level = 7
score = 1250

with open("savegame.txt", "w") as f:
    f.write(str(level) + "\n")
    f.write(str(score) + "\n")

with open("savegame.txt") as f:
    level = int(f.readline())
    score = int(f.readline())

print("Welcome back! Level", level, "Score", score)
